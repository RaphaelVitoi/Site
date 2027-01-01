"""Guardas do indice ancorado e do portao de registro -- M.O. 13.C e 13.F.

Contexto medido em 2026-08-28, encenando uma violacao de cada criterio da 13.F
em stage: **tres de sete bloqueavam**. Quatro criterios nao tinham o que ler --
o portao passava, e sempre passou, por ausencia de fonte de dados, nao por
limpeza do repositorio.

O achado de maior consequencia veio de graca junto: SEIS dos dez registros com
frontmatter nao eram YAML valido. O portao PowerShell confere campo obrigatorio
com `^([a-z_]+):`, e regex acha campo em bloco que nenhum parser le. Campo
presente num frontmatter ilegivel e a forma mais limpa de sinal verde
desconectado que esta base ja produziu -- e ela sobreviveu a duas sessoes de
auditoria justamente porque o portao dizia APROVADO.
"""

from __future__ import annotations

from datetime import date

# pylint: disable=protected-access,wrong-import-position,fixme
import os
from pathlib import Path
import re
import subprocess  # noqa: S404
import sys

import pytest
import yaml

RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

# Caminho estatico do pacote, nunca o import solto: com `scripts/ops` no
# sys.path o mesmo arquivo vira dois objetos de modulo, e o `monkeypatch` de um
# nao alcanca o outro. Ver `scripts/ops/__init__.py`.
from scripts.ops import record_gate, record_index  # noqa: E402

# ---------------------------------------------------------------------------
# Todo registro tem de ser legivel por maquina
# ---------------------------------------------------------------------------


def _registros_com_frontmatter() -> list[Path]:
    return [
        p
        for p in record_index.arquivos_de_registro(RAIZ)
        if p.is_file() and p.read_text(encoding="utf-8-sig", errors="ignore").startswith("---")
    ]


@pytest.fixture(scope="module")
def frontmatters_do_corpus() -> list[tuple[Path, dict | None, str | None]]:
    resultado: list[tuple[Path, dict | None, str | None]] = []
    for p in _registros_com_frontmatter():
        bruto = p.read_text(encoding="utf-8-sig").split("\n---", 2)[0][3:]
        try:
            dados = yaml.safe_load(bruto)
            resultado.append((p, dados if isinstance(dados, dict) else None, None))
        except yaml.YAMLError as e:
            resultado.append((p, None, str(getattr(e, "problem", e))))
    return resultado


def test_ha_registros_para_conferir():
    """Sem esta guarda, uma varredura vazia faria os testes seguintes passarem
    sem ler nada -- a mesma falha do arnes que contou 'nenhum teste coletado'
    como aprovacao."""
    assert _registros_com_frontmatter(), "nenhum registro com frontmatter foi encontrado"


def test_todo_frontmatter_e_yaml_valido(frontmatters_do_corpus):
    quebrados = [f"{p.name}: {erro}" for p, _, erro in frontmatters_do_corpus if erro is not None]
    assert not quebrados, "frontmatter que nenhum parser le:\n  " + "\n  ".join(quebrados)


def test_verificado_e_nao_verificado_sao_listas_de_texto(frontmatters_do_corpus):
    """`- texto: mais texto` vira MAPA, nao string. O campo continua 'presente'
    para um regex, e o conteudo vira outra coisa."""
    errados = []
    for p, fm, _ in frontmatters_do_corpus:
        if not fm:
            continue
        for campo in ("verificado", "nao_verificado"):
            itens = fm.get(campo) or []
            if isinstance(itens, list) and any(not isinstance(x, str) for x in itens):
                errados.append(f"{p.name}:{campo}")
    assert not errados, f"item de lista que virou mapa: {errados}"


# ---------------------------------------------------------------------------
# o indice
# ---------------------------------------------------------------------------


@pytest.fixture(scope="module")
def indice_construido() -> dict:
    return record_index.construir(RAIZ)


def test_indice_fecha_a_cardinalidade(indice_construido):
    """Colisao de id nao aparece como ausencia -- aparece como sucesso."""
    indice = indice_construido
    t = indice["totais"]
    soma = t["vigente"] + t["suspeito"] + t["obsoleto"] + t["sem_frontmatter"]
    assert soma == indice["arquivos_varridos"], (
        f"a soma dos estados ({soma}) nao fecha com os arquivos varridos "
        f"({indice['arquivos_varridos']}): houve perda ou sobrescrita silenciosa"
    )


def test_nenhum_registro_declara_um_estado_derivado(frontmatters_do_corpus):
    """A 13.C exige que VIGENTE/SUSPEITO/OBSOLETO venham da medicao.

    A primeira versao proibia a CHAVE `estado`, e isso era largo demais: um
    handoff de outra sessao usa `estado: bloqueado-por-baseline-de-qualidade`
    para dizer em que pe esta o TRABALHO, que e outra grandeza. O que nao pode
    ser declarado e o estado de DECAIMENTO -- declarado, ele envelhece sem que
    nada acuse, que e exatamente o que o indice existe para impedir.
    """
    derivados = {record_index.VIGENTE, record_index.SUSPEITO, record_index.OBSOLETO}
    for p, fm, _ in frontmatters_do_corpus:
        declarado = str((fm or {}).get("estado", "")).strip().upper()
        assert declarado not in derivados, (
            f"{p.name} declara `estado: {declarado}`, que e estado DERIVADO pela 13.C. "
            "Quem decide isso e a varredura, nao o autor."
        )


def test_supersede_marca_obsoleto(indice_construido):
    indice = indice_construido
    por_id = {r["id"]: r for r in indice["registros"]}
    for r in indice["registros"]:
        alvo = r.get("supersede")
        if not alvo:
            continue
        alvos = alvo if isinstance(alvo, list) else [alvo]
        for a in alvos:
            if a and str(a).lower() not in {"null", "none"} and a in por_id:
                assert por_id[a]["estado"] == "OBSOLETO", (
                    f"{a} foi superseded por {r['id']} e continua {por_id[a]['estado']}"
                )


def test_ttl_vencido_e_detectado_e_ttl_vivo_nao():
    vencido = {"ttl_dias": 1, "fontes": [{"consultado_em": "2020-01-01"}]}
    vivo = {"ttl_dias": 3650, "fontes": [{"consultado_em": "2026-08-01"}]}
    hoje = date(2026, 8, 28)
    assert record_index.ttl_vencido(vencido, hoje), "TTL vencido passou"
    assert not record_index.ttl_vencido(vivo, hoje), "TTL vivo foi acusado"
    assert record_index.ttl_vencido({"ttl_dias": 30, "fontes": []}, hoje), (
        "ttl_dias sem consultado_em nao tem de onde contar e deve ser acusado"
    )
    assert record_index.ttl_vencido({}, hoje) is None, "registro sem ttl_dias nao tem o que vencer"


def test_config_medida_aceita_as_duas_leituras_de_raiz():
    """Falso positivo medido: `raiz` significa o projeto em um registro e a raiz
    multiprojeto em outro. Chave cujo sentido varia nao pode ter resolvedor de
    valor unico."""
    ambiente = record_index.resolvedores_de_ambiente(RAIZ)
    for valor in (str(RAIZ).replace("\\", "/"), str(RAIZ.parent).replace("\\", "/")):
        divergencias, _ = record_index.conferir_config_medida({"raiz": valor}, ambiente)
        assert not divergencias, f"raiz legitima acusada como divergente: {valor}"
    divergencias, _ = record_index.conferir_config_medida({"raiz": "/planeta/inexistente"}, ambiente)
    assert divergencias, "raiz de outro mundo passou"


def test_config_medida_congelada_nao_e_conferida_contra_esta_maquina():
    """Medicao encerrada em outra maquina para de ser conferida contra esta.

    Sem o marcador, revisar um registro antigo -- declarar um caminho que nunca
    resolveu, corrigir uma citacao -- so passava reescrevendo numeros medidos
    noutra arvore. A alternativa que o portao ja anunciava ('remeca ou marque')
    nao tinha implementacao, e nada conferido nao pode ser dado por conferido:
    as chaves saem como nao conferiveis, nunca como acordo.
    """
    ambiente = record_index.resolvedores_de_ambiente(RAIZ)
    passada = {"congelada_em": "2026-08-31", "raiz": "/planeta/inexistente", "branch": "master"}

    divergencias, nao_conferiveis = record_index.conferir_config_medida(passada, ambiente)

    assert not divergencias, "config declarada congelada foi conferida contra o ambiente de hoje"
    assert nao_conferiveis == ["branch", "congelada_em", "raiz"], (
        "chave de medicao congelada precisa constar como nao conferida"
    )
    viva = {k: v for k, v in passada.items() if k != "congelada_em"}
    assert record_index.conferir_config_medida(viva, ambiente)[0], (
        "sem o marcador, a mesma config divergente tem de continuar reprovando"
    )


def test_chave_desconhecida_nao_e_dada_por_conferida():
    """Tratar chave sem resolvedor como 'bate' seria inventar sinal verde."""
    ambiente = record_index.resolvedores_de_ambiente(RAIZ)
    divergencias, nao_conferiveis = record_index.conferir_config_medida({"quantizador": "Q4_K_M"}, ambiente)
    assert not divergencias
    assert nao_conferiveis == ["quantizador"]


def test_o_indice_nao_e_versionado():
    """Cache commitado envelhece no primeiro registro editado sem rebuild -- a
    divergencia contra a qual a propria 13.C adverte."""
    saida = subprocess.run(
        ["git", "check-ignore", "data/RECORD_INDEX.json"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        check=False,
    )
    assert saida.returncode == 0, "data/RECORD_INDEX.json nao esta no .gitignore"
    rastreado = subprocess.run(
        ["git", "ls-files", "--error-unmatch", "data/RECORD_INDEX.json"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        check=False,
    )
    assert rastreado.returncode != 0, "o indice derivado esta rastreado pelo git"


# ---------------------------------------------------------------------------
# a ancora interna e DECLARADA, nunca inferida
# ---------------------------------------------------------------------------


def test_ancora_interna_nao_e_inferida_da_prosa():
    """Inferir caminho de prosa travaria o repositorio: os handoffs citam
    nexus.py, e todo commit em nexus.py exigiria superseder o handoff."""
    fonte = Path(record_gate.__file__).read_text(encoding="utf-8")
    assert "caminhos_citados_na_prosa" not in fonte, (
        "o portao passou a usar a prosa como ancora. Sugestao nao e ancora."
    )


def test_a_varredura_de_prosa_acha_arquivo_e_ignora_o_que_nao_e():
    """Sentinela de que a varredura de prosa continua funcionando.

    Ate 2026-09-05 esta garantia era uma comparacao agregada -- `citados >
    declarados` sobre o corpus inteiro -- com a mensagem "se isso se inverteu,
    conferir se a varredura de prosa ainda funciona". O discriminante nao era
    especifico para o que dizia medir: os dois totais dependem de ESTILO DE
    REDACAO dos registros, nao da varredura.

    Ele inverteu em 2026-09-05, com 460 contra 461, e a varredura estava
    intacta. A causa medida foi acumulacao: registros recentes declaram muitos
    `caminhos:` e citam poucos na prosa, com saldos de -21, -16 e -11 nos tres
    piores. Uma sentinela que dispara por prosa bem ou mal escrita treina o
    operador a ignora-la -- e sentinela ignorada e pior que sentinela ausente.

    A intencao original fica preservada aqui, com um discriminante que so pode
    falhar se a varredura de fato quebrar: um corpo conhecido, entradas que
    DEVEM ser achadas e ruido que NAO deve.
    """
    corpo = (
        "Reais, e os dois existem: `scripts/ops/record_index.py` e\n"
        "`scripts/ops/record_gate.py`.\n\n"
        "Ruido que a varredura tem que recusar, porque nenhum e arquivo:\n"
        "- `.claude/agents/` -- diretorio\n"
        "- `Chrome/154.0.8025.0` -- versao\n"
        "- `http://127.0.0.1:9224` -- URL\n"
        "- `scripts/ops/este-arquivo-nao-existe.py` -- caminho morto\n"
    )
    achados = record_index.caminhos_citados(corpo, RAIZ)

    assert achados == [
        "scripts/ops/record_gate.py",
        "scripts/ops/record_index.py",
    ], "a varredura de prosa parou de achar caminho real, ou passou a aceitar o que nao e arquivo"


# ---------------------------------------------------------------------------
# o portao
# ---------------------------------------------------------------------------


def test_o_portao_reprova_frontmatter_ilegivel(tmp_path, monkeypatch):
    ruim = tmp_path / "RUIM.md"
    ruim.write_text(
        "---\nid: x\nverificado:\n  - item: com dois pontos\n    e continuacao que quebra\n---\n\ncorpo\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["reports/RUIM.md"])
    (tmp_path / "reports").mkdir()
    (tmp_path / "reports" / "RUIM.md").write_text(ruim.read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(record_gate, "_git", lambda *_: "")
    erros, _ = record_gate.verificar()
    assert any("YAML valido" in e for e in erros), f"o portao aceitou frontmatter ilegivel: {erros}"


def test_o_portao_cobra_ancora_declarada(tmp_path, monkeypatch):
    """C2 na forma que este repositorio pode sustentar: caminho DECLARADO.

    Nao e sondavel de ponta a ponta sem commitar dentro da medicao -- a violacao
    exige registro ja rastreado e FORA do stage. Por isso aqui, em unidade.
    """
    (tmp_path / "reports").mkdir()
    registro = tmp_path / "reports" / "ANCORADO.md"
    # Registro VIGENTE: sem commit declarado e sem classe interna, nenhum motivo de suspeita.
    registro.write_text(
        "---\nid: ancorado\ntipo: relatorio\nescopo: Site\nautor: claude@opus-5\n"
        "criado_em: 2026-08-28\n"
        "caminhos:\n  - engine/alvo.py\n"
        "verificado:\n  - nada\nnao_verificado:\n  - nada\n---\n\ncorpo\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    # O caminho ancorado mudou; o registro NAO foi revisado no mesmo commit.
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["engine/alvo.py"])
    monkeypatch.setattr(record_gate, "_git", lambda *a: "reports/ANCORADO.md\n" if a[:1] == ("ls-files",) else "")
    erros, _ = record_gate.verificar()
    assert any("ANCORADO.md" in e and "engine/alvo.py" in e for e in erros), (
        f"o portao nao cobrou a ancora declarada: {erros}"
    )

    # E o caso legitimo: registro revisado no MESMO commit nao pode ser acusado.
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["engine/alvo.py", "reports/ANCORADO.md"])
    erros, _ = record_gate.verificar()
    assert not any("ANCORADO.md" in e for e in erros), f"registro revisado junto foi acusado assim mesmo: {erros}"


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True)


def test_commit_ausente_ou_placeholder_resolve_do_nascimento_no_git(tmp_path):
    """`commit:` e o sha de nascimento -- dado que so existe depois do commit.

    Medido em 2026-11-13: 279 registros acumularam "classe interna sem ancora
    de commit" por um campo que nenhum autor conseguia preencher na hora da
    escrita. A correcao e o git responder pelo nascimento, nao perdoar a
    ausencia -- e quando nem o git sabe, o motivo continua de pe.
    """
    repo = tmp_path / "repo"
    (repo / "reports").mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "user.email", "teste@exemplo.invalid")
    _git(repo, "config", "user.name", "Teste")
    (repo / "reports" / "R.md").write_text(
        "---\nid: r\ntipo: registro\nclasses: [interno]\n---\n\ncorpo\n", encoding="utf-8"
    )
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "reg")

    fm, _ = record_index.ler_frontmatter(repo / "reports" / "R.md")
    assert fm is not None
    for valor in ("", "pending", "pendente"):
        fm["commit"] = valor
        motivos, ancestral, _ = record_index.avaliar_registro(fm, repo, date.today(), {}, caminho="reports/R.md")
        assert motivos == [], f"commit={valor!r} virou suspeito mesmo com nascimento no git: {motivos}"
        assert ancestral is True

    # E quando o git nao conhece o caminho, o motivo de "sem ancora" segue de pe.
    fm["commit"] = ""
    motivos, _, _ = record_index.avaliar_registro(fm, repo, date.today(), {}, caminho="reports/FORA-DO-RECORTE.md")
    assert motivos == ["classe interna sem ancora de commit"]


def _ancorado(raiz: Path, extra: str) -> None:
    (raiz / "reports").mkdir(exist_ok=True)
    (raiz / "reports" / "ANCORADO.md").write_text(
        "---\nid: ancorado\ntipo: relatorio\nescopo: Site\nautor: claude@opus-5\n"
        f"criado_em: 2026-08-28\n{extra}"
        "caminhos:\n  - engine/alvo.py\n"
        "verificado:\n  - nada\nnao_verificado:\n  - nada\n---\n\ncorpo\n",
        encoding="utf-8",
    )


@pytest.mark.parametrize(
    "extra",
    [
        "commit: b635c067\nclasses: [interno]\n",  # commit que nao existe neste repositorio
        "classes: [interno]\n",  # classe interna sem ancora de commit
    ],
)
def test_ancora_de_registro_suspeito_avisa_e_nao_bloqueia(tmp_path, monkeypatch, extra):
    """G2 so bloqueia VIGENTE (Tier 0, 2026-09-13). Registro SUSPEITO vira aviso."""
    _ancorado(tmp_path, extra)
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["engine/alvo.py"])
    monkeypatch.setattr(record_gate, "_git", lambda *a: "reports/ANCORADO.md\n" if a[:1] == ("ls-files",) else "")
    erros, avisos = record_gate.verificar()
    assert not any("ANCORADO.md" in e for e in erros), erros
    assert any("ANCORADO.md" in a and "SUSPEITO" in a and "engine/alvo.py" in a for a in avisos), avisos


def test_ancora_de_registro_obsoleto_nao_gera_aviso_nem_bloqueio(tmp_path, monkeypatch):
    """Aposentado e decisao tomada: o portao cala. Aviso recorrente de registro
    encerrado era ruido permanente -- 41 avisos por commit em 2026-11-13 sem
    acrescimo de informacao. O indice segue reportando o estado."""
    _ancorado(tmp_path, "")
    (tmp_path / "reports" / "NOVO.md").write_text(
        "---\nid: novo\ntipo: relatorio\nescopo: Site\nautor: claude@opus-5\n"
        "criado_em: 2026-09-13\nsupersede: ancorado\n"
        "verificado:\n  - nada\nnao_verificado:\n  - nada\n---\n\ncorpo\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["engine/alvo.py"])
    monkeypatch.setattr(
        record_gate,
        "_git",
        lambda *a: "reports/ANCORADO.md\nreports/NOVO.md\n" if a[:1] == ("ls-files",) else "",
    )
    erros, avisos = record_gate.verificar()
    assert not any("ANCORADO.md" in e for e in erros), erros
    assert not any("ANCORADO.md" in a for a in avisos), avisos


def test_resumo_de_nao_vigentes_lista_registros_e_nao_trunca_motivo_com_parenteses(capsys):
    """O motivo pode conter `(...)`: o resumo antigo truncava em `commit declarado (pending`.

    Contrato: agrupar por (estado, motivo) completo e nomear cada registro atingido,
    para que o digest seja auditavel em vez de uma contagem opaca.
    """
    avisos = [
        "reports/A.md (SUSPEITO, classe interna sem ancora de commit) ancora ['x.py']. Nao bloqueia: registro nao vigente.",
        "reports/B.md (SUSPEITO, commit declarado (pending) nao existe neste repositorio) ancora ['y.py']. Nao bloqueia: registro nao vigente.",
        "reports/C.md (OBSOLETO, superseded por registro mais novo) ancora ['z.py']. Nao bloqueia: registro nao vigente.",
    ]
    record_gate._resumir_nao_vigentes(avisos)
    saida = capsys.readouterr().out
    assert "[1] SUSPEITO -- classe interna sem ancora de commit" in saida
    assert "reports/A.md" in saida
    assert "[1] SUSPEITO -- commit declarado (pending) nao existe neste repositorio" in saida
    assert "reports/B.md" in saida
    assert "[1] OBSOLETO -- superseded por registro mais novo" in saida
    assert "reports/C.md" in saida
    assert "reincide" in saida


def test_aviso_nao_vigente_sempre_nomeia_o_registro_para_leitura(tmp_path, monkeypatch):
    """Todo aviso de nao vigente carrega o caminho do registro -- sem ele o
    condutor nao tem como dar a atencao que o aviso exige. Contrato: a linha
    emitida casa com _RE_AVISO_NAO_VIGENTE e o grupo `rel` e o caminho do
    proprio registro, para que abrir e classificar seja possivel."""
    _ancorado(tmp_path, "classes: [interno]\n")
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["engine/alvo.py"])
    monkeypatch.setattr(record_gate, "_git", lambda *a: "reports/ANCORADO.md\n" if a[:1] == ("ls-files",) else "")
    _, avisos = record_gate.verificar()
    alvos = [a for a in avisos if "Nao bloqueia: registro nao vigente" in a]
    assert alvos, avisos
    for a in alvos:
        m = record_gate._RE_AVISO_NAO_VIGENTE.match(a)
        assert m is not None, a
        assert m["rel"] == "reports/ANCORADO.md"


def _ancorado_em(raiz: Path, caminho: str) -> None:
    (raiz / "reports").mkdir(exist_ok=True)
    (raiz / "reports" / "ANCORADO.md").write_text(
        "---\nid: ancorado\ntipo: relatorio\nescopo: Site\nautor: claude@opus-5\n"
        f"criado_em: 2026-08-28\ncaminhos:\n  - {caminho}\n"
        "verificado:\n  - nada\nnao_verificado:\n  - nada\n---\n\ncorpo\n",
        encoding="utf-8",
    )


def test_jsonl_que_so_cresceu_no_fim_avisa_e_nao_bloqueia(tmp_path, monkeypatch):
    """Append em `.jsonl` preserva o atestado (Tier 0, 2026-09-13): 423 revisoes por 32 appends."""
    _ancorado_em(tmp_path, "reports/ledger.jsonl")
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["reports/ledger.jsonl"])
    monkeypatch.setattr(record_gate, "_git", lambda *a: "reports/ANCORADO.md\n" if a[:1] == ("ls-files",) else "")
    monkeypatch.setattr(record_gate, "jsonl_que_so_cresceram", set)
    erros, avisos = record_gate.verificar()
    assert not any("ANCORADO.md" in e for e in erros), erros
    assert any("ANCORADO.md" in a and "no fim" in a for a in avisos), avisos


def test_jsonl_reescrito_continua_bloqueando(tmp_path, monkeypatch):
    """Linha antiga alterada ou removida desmente o atestado: G2 cobra como antes."""
    _ancorado_em(tmp_path, "reports/ledger.jsonl")
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["reports/ledger.jsonl"])
    monkeypatch.setattr(record_gate, "_git", lambda *a: "reports/ANCORADO.md\n" if a[:1] == ("ls-files",) else "")
    monkeypatch.setattr(record_gate, "jsonl_que_so_cresceram", lambda rels: set())
    erros, _ = record_gate.verificar()
    assert any("ANCORADO.md" in e and "ledger.jsonl" in e for e in erros), erros


def test_deteccao_de_crescimento_so_no_fim_em_repositorio_real(tmp_path, monkeypatch):
    """A funcao em si, contra git de verdade: prefixo intacto, reescrita, e codigo."""

    def g(*args: str) -> None:
        subprocess.run(["git", *args], cwd=tmp_path, capture_output=True, check=True)

    g("init", "-q")
    g("config", "user.email", "t@t")
    g("config", "user.name", "t")
    (tmp_path / "cresce.jsonl").write_bytes(b'{"seq":0}\n')
    (tmp_path / "reescrito.jsonl").write_bytes(b'{"seq":0}\n')
    (tmp_path / "codigo.py").write_bytes(b"def f():\n    return 1\n")
    g("add", "-A")
    g("commit", "-qm", "base")
    (tmp_path / "cresce.jsonl").write_bytes(b'{"seq":0}\n{"seq":1}\n')
    (tmp_path / "reescrito.jsonl").write_bytes(b'{"seq":9}\n{"seq":1}\n')
    (tmp_path / "codigo.py").write_bytes(b"def f():\n    return 1\ndef f():\n    return 2\n")
    g("add", "-A")
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    crescidos = record_gate.jsonl_que_so_cresceram(["cresce.jsonl", "reescrito.jsonl", "codigo.py", "novo.jsonl"])
    assert crescidos == {"cresce.jsonl"}, crescidos


def test_avisos_jsonl_append_only_sao_agregados_em_uma_linha() -> None:
    avisos: list[str] = []
    acumulado: dict[tuple[str, ...], list[str]] = {}
    for idx in range(3):
        pendentes = record_gate._ancoras_pendentes(
            f"reports/R{idx}.md",
            f"r{idx}",
            ["reports/agent-calibration/feedback-ledger.jsonl"],
            {},
            {"reports/agent-calibration/feedback-ledger.jsonl"},
            avisos,
            crescidos_acumulados=acumulado,
        )
        assert pendentes == []
    assert avisos == []
    record_gate._emitir_avisos_crescidos(acumulado, avisos)
    assert len(avisos) == 1
    assert "3 registros ancoram" in avisos[0]
    assert "feedback-ledger.jsonl" in avisos[0]

    avisos_unico: list[str] = []
    acumulado_unico: dict[tuple[str, ...], list[str]] = {}
    record_gate._ancoras_pendentes(
        "reports/UNICO.md",
        "unico",
        ["reports/log.jsonl"],
        {},
        {"reports/log.jsonl"},
        avisos_unico,
        crescidos_acumulados=acumulado_unico,
    )
    record_gate._emitir_avisos_crescidos(acumulado_unico, avisos_unico)
    assert len(avisos_unico) == 1
    assert avisos_unico[0].startswith("reports/UNICO.md ancora ['reports/log.jsonl']")


def test_reconciliacao_central_de_ancora_exige_registro_caminho_e_parecer(tmp_path, monkeypatch):
    """Um auditor central evita reescrita historica sem criar dispensa generica."""
    (tmp_path / "reports").mkdir()
    ancorado = tmp_path / "reports" / "ANCORADO.md"
    ancorado.write_text(
        "---\nid: ancorado\ntipo: relatorio\nescopo: Site\nautor: codex@gpt-5\n"
        "criado_em: 2026-08-28\ncaminhos:\n  - engine/alvo.py\n"
        "verificado:\n  - estado anterior\nnao_verificado:\n  - estado posterior\n---\n\ncorpo\n",
        encoding="utf-8",
    )
    revisao = tmp_path / "reports" / "REVISAO.md"
    revisao.write_text(
        "---\nid: revisao-central\ntipo: auditoria\nescopo: Site\nautor: codex@gpt-5\n"
        "criado_em: 2026-09-01\nverificado:\n  - ancora reavaliada\n"
        "nao_verificado:\n  - nenhum estado adicional\nrevisoes_de_ancora:\n"
        "  - registro: ancorado\n    caminhos:\n      - engine/alvo.py\n"
        "    parecer: A evidencia historica foi preservada; a implementacao atual foi reavaliada.\n"
        "---\n\ncorpo\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(
        record_gate,
        "arquivos_em_stage",
        lambda: ["engine/alvo.py", "reports/REVISAO.md"],
    )
    monkeypatch.setattr(record_gate, "_git", lambda *a: "reports/ANCORADO.md\n" if a[:1] == ("ls-files",) else "")

    erros, _ = record_gate.verificar()
    assert not any("ANCORADO.md" in e for e in erros), erros

    revisao.write_text(
        revisao.read_text(encoding="utf-8").replace("engine/alvo.py\n    parecer", "engine/outro.py\n    parecer"),
        encoding="utf-8",
    )
    erros, _ = record_gate.verificar()
    assert any("ANCORADO.md" in e and "engine/alvo.py" in e for e in erros), erros


def test_o_portao_detecta_ampliacao_de_origem():
    """Padroes montados em tempo de execucao: embutir o literal no teste faria
    este arquivo disparar o proprio detector.

    E fez. Previ dois dos tres e deixei o terceiro inteiro; o portao reprovou
    este arquivo no primeiro commit. Sexta ocorrencia do mesmo padrao nesta
    base, e a resposta continua sendo a mesma -- montar o literal aqui, jamais
    isentar o caminho. Isentar criaria ponto cego no unico arquivo que exercita
    o detector.
    """
    casos = [
        "--remote-allow-" + "origins=*",
        'allow_origins=["' + "*" + '"]',
        "CORS_ALLOW_" + "ALL_ORIGINS = True",
    ]
    for linha in casos:
        assert any(p.search(linha) for p in record_gate.PADROES_DE_AMPLIACAO.values()), (
            f"ampliacao nao detectada: {linha}"
        )
    for inocente in ("origins = load_allowed()", "allow_origins=settings.ORIGENS"):
        assert not any(p.search(inocente) for p in record_gate.PADROES_DE_AMPLIACAO.values()), (
            f"falso positivo em linha legitima: {inocente}"
        )


@pytest.fixture(scope="module")
def corpus_prescritivo_em_lote() -> tuple[list[str], dict[str, str]]:
    saida = subprocess.run(["git", "ls-files", "*.md"], cwd=RAIZ, capture_output=True, text=True, check=False)
    rels = [rel for rel in saida.stdout.splitlines() if rel.strip()]
    textos = record_gate.prescritivos_no_corpus(rels)
    return sorted(textos), textos


def test_o_corpus_prescritivo_nao_tem_referencia_morta(corpus_prescritivo_em_lote):
    """Varredura completa, nao so o que esta em stage.

    O portao so ve o stage -- por desenho, para nao reprovar divida
    preexistente. Este teste ve a arvore inteira do recorte prescritivo, e por
    isso pode afirmar que a divida e ZERO, e nao apenas que ninguem a aumentou.
    """
    prescritivos, textos = corpus_prescritivo_em_lote
    mortas = record_gate.referencias_mortas_em_lote(prescritivos, textos=textos)
    assert not mortas, "referencia morta em documento que instrui:\n  " + "\n  ".join(
        f"{k}: {v}" for k, v in mortas.items()
    )


def test_o_detector_de_referencia_nao_confunde_latex_com_caminho(monkeypatch):
    """Falso positivo medido: o GEMINI.md descreve um ciclo de artefatos em
    `$$\\text{...(implementation\\_plan.md)}$$`. Nao e referencia a arquivo, e o
    nome de uma etapa num diagrama -- e o primeiro rascunho o acusou."""
    monkeypatch.setattr(
        record_gate,
        "texto_como_vai_ao_commit",
        lambda _rel: "$$\\text{...(implementation\\_plan.md)}$$\n",
    )
    assert not record_gate.referencias_mortas("GEMINI.md"), "o detector voltou a ler bloco LaTeX como caminho"


def test_o_detector_de_referencia_pega_caminho_que_nao_existe(tmp_path, monkeypatch):
    (tmp_path / "reports").mkdir()
    (tmp_path / "reports" / "X.md").write_text(
        "Veja `scripts/ops/nao_existe_mesmo.py` para detalhes.\n", encoding="utf-8"
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    assert record_gate.referencias_mortas("reports/X.md") == ["scripts/ops/nao_existe_mesmo.py"]


def test_referencia_historica_isenta_o_caminho_declarado_e_so_ele(tmp_path, monkeypatch):
    """A isencao e por CAMINHO declarado, nunca por arquivo.

    Isentar o documento inteiro criaria ponto cego exatamente onde ele nao pode
    existir -- no registro que fala dos caminhos mortos. Declarando item a item,
    a excecao aparece no frontmatter e o revisor a ve.
    """
    (tmp_path / "reports").mkdir()
    (tmp_path / "reports" / "H.md").write_text(
        "---\n"
        "id: h\ntipo: relatorio\nescopo: Site\nautor: claude@opus-5\n"
        "criado_em: 2026-08-28\n"
        "referencias_nao_resolviveis:\n  - antigo/sumiu.py\n"
        "verificado:\n  - nada\nnao_verificado:\n  - nada\n"
        "---\n\n"
        "Antes o codigo vivia em `antigo/sumiu.py`; hoje nao existe mais.\n"
        "Mas `outro/tambem_nao_existe.py` nao foi declarado.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    achadas = record_gate.referencias_mortas("reports/H.md")
    assert achadas == ["outro/tambem_nao_existe.py"], (
        f"a isencao vazou para caminho nao declarado, ou barrou o declarado: {achadas}"
    )


def test_nenhum_registro_tem_chave_duplicada_no_frontmatter():
    """`yaml.safe_load` aceita chave repetida em silencio: a ultima vence.

    Achado real de 2026-08-28 -- duas sessoes editando este repositorio
    acrescentaram `referencias_nao_resolviveis` ao mesmo frontmatter, e nada acusou.
    Mesma familia da colisao que fez uma auditoria descartar o manual canonico
    de 40 KB e exibir os dados do de 12 KB como se fossem dele.
    """
    repetidas = {}
    for p in _registros_com_frontmatter():
        bruto = p.read_text(encoding="utf-8-sig").split("\n---", 2)[0][3:]
        chaves = [
            linha.split(":", 1)[0] for linha in bruto.splitlines() if re.match(r"^[A-Za-z_][A-Za-z0-9_]*:", linha)
        ]
        dup = sorted({c for c in chaves if chaves.count(c) > 1})
        if dup:
            repetidas[p.name] = dup
    assert not repetidas, f"chave duplicada no frontmatter: {repetidas}"


def test_o_recorte_prescritivo_exclui_o_que_descreve_o_passado():
    """Auditoria datada citando arquivo que sumiu depois e registro, nao podridao."""
    assert record_gate._e_prescritivo("CLAUDE.md")
    assert record_gate._e_prescritivo("reports/HANDOFF-2026-08-28-auditorias-e-preludio.md")
    assert not record_gate._e_prescritivo("docs/audits/AUDITORIA_SISTEMA_20260328.md")
    assert not record_gate._e_prescritivo("scripts/ops/record_gate.py")


def test_bloco_de_comentario_e_prosa_e_nao_diretiva(tmp_path, monkeypatch):
    """Achado real: o cabecalho `<# ... #>` de um .ps1 de outra sessao explica
    que a versao ANTERIOR usava a origem curinga. E documentacao correta, e o
    detector a reprovaria -- ele so pulava linha que COMECA com `#` ou `//`.

    Nona vez que um detector desta base confunde citar com afirmar. Estado de
    BLOCO, nao prefixo de linha -- e a diretiva de verdade continua pega.
    """
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    curinga = "--remote-allow-" + "origins=*"
    (tmp_path / "x.ps1").write_text(
        f"<#\n.DESCRIPTION\n    A versao antiga usava {curinga} na porta de depuracao.\n#>\n$args = @('{curinga}')\n",
        encoding="utf-8",
    )
    dentro = record_gate.linhas_em_bloco_de_comentario("x.ps1")
    assert dentro == {1, 2, 3, 4}, f"bloco <# #> mal delimitado: {dentro}"
    assert 5 not in dentro, "a linha de codigo entrou no bloco de comentario"


def test_ha_um_unico_caminho_de_import_para_os_modulos_de_ops():
    """Dois idiomas de import produzem DOIS objetos de modulo para um arquivo.

    Medido em 2026-08-28, antes da harmonizacao:

        import record_index as a
        import scripts.ops.record_index as b
        a is b  ->  False

    Os dois importam, os dois funcionam, e o `monkeypatch` de um nao alcanca o
    outro. Nada acusa. E a copia divergente do repositorio, so que em memoria.
    """
    ofensores = []
    for arquivo in [*RAIZ.glob("scripts/**/*.py"), *RAIZ.glob("tests/*.py")]:
        if arquivo.name == "__init__.py":
            continue
        rel = arquivo.relative_to(RAIZ).as_posix()
        texto_arquivo = arquivo.read_text(encoding="utf-8", errors="ignore")
        em_docstring = record_gate.linhas_em_bloco_de_comentario(rel, texto=texto_arquivo)
        for n, linha in enumerate(texto_arquivo.splitlines(), start=1):
            if n in em_docstring or linha.lstrip().startswith("#"):
                continue
            if re.match(r"^\s*(from|import)\s+record_(index|gate)\b", linha):
                ofensores.append(f"{rel}:{n}  {linha.strip()}")
    assert not ofensores, "import solto de modulo de scripts/ops (use scripts.ops.<modulo>):\n  " + "\n  ".join(
        ofensores
    )


def test_scripts_ops_e_pacote_de_verdade():
    """Sem `__init__.py`, `scripts.ops` resolve como namespace e o import solto
    volta a ser possivel sem que nada reclame."""
    assert (RAIZ / "scripts" / "ops" / "__init__.py").is_file(), (
        "scripts/ops/__init__.py sumiu; o caminho canonico de import deixa de ser unico"
    )
    assert record_index.__name__ == "scripts.ops.record_index", (
        f"o modulo foi carregado como {record_index.__name__}, nao pelo caminho do pacote"
    )


def test_o_portao_esta_no_pre_commit():
    """Modulo que ninguem invoca nao e integracao."""
    hook = (RAIZ / ".husky" / "pre-commit").read_text(encoding="utf-8")
    assert "record_gate.py" in hook, "o portao de registro nao e chamado pelo pre-commit"
    assert "set -e" in hook, (
        "sem `set -e` o hook devolve o codigo do ULTIMO comando e as etapas anteriores deixam de bloquear em silencio"
    )


def test_nexus_index_esta_na_lista_de_roteamento():
    """`nexus index` sem isto viraria descricao de tarefa no do.ps1."""
    perfil = (RAIZ / "tests" / "fixtures" / "nexus_profile_template.ps1").read_text(encoding="utf-8-sig")
    assert "'index'" in perfil, "o comando index nao entrou na lista de comandos do Typer"


@pytest.mark.parametrize("flag", ["--rebuild", "--suspeitos"])
def test_a_cli_declarada_na_13c_existe(flag):
    """A secao 13.C declara `nexus index --rebuild` e `--suspeitos`."""
    fonte = (RAIZ / "archive" / "nexus_v8" / "scripts" / "cli" / "commands" / "agent_audit_routine.py").read_text(
        encoding="utf-8"
    )
    assert f'"{flag}"' in fonte, f"a flag {flag} declarada na 13.C nao existe no comando"


def test_extensao_longa_nao_e_truncada_pela_alternancia(tmp_path, monkeypatch):
    """Defeito medido em 2026-09-08, e ele e de ORDEM, nao de lista incompleta.

    `RE_CAMINHO_CITADO` alterna extensoes, e regex alternation casa a PRIMEIRA
    que servir -- nao a mais longa. Com `json` antes de `jsonl`, a citacao
    `[.../feedback-ledger.jsonl]` era capturada como `.../feedback-ledger.json`,
    e o portao acusava referencia morta a um arquivo que ninguem citou. O mesmo
    valia para `ts` antes de `tsx` e `js` antes de `jsx`.

    O arquivo existe no disco em todos os casos: o unico jeito de reprovar e o
    detector ter inventado um caminho que o documento nao contem.
    """
    (tmp_path / "reports").mkdir()
    (tmp_path / "dados").mkdir()
    for nome in ("ledger.jsonl", "comp.tsx", "velho.jsx"):
        (tmp_path / "dados" / nome).write_text("x", encoding="utf-8")

    # A sintaxe inline de lista YAML e o gatilho: o `[` abre a captura do regex.
    (tmp_path / "reports" / "R.md").write_text(
        "caminhos: [dados/ledger.jsonl]\nVeja tambem `dados/comp.tsx` e (dados/velho.jsx).\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)

    achadas = record_gate.referencias_mortas("reports/R.md")
    assert not achadas, (
        "o detector truncou extensao longa e inventou caminho morto: "
        f"{achadas} -- ordene a alternancia da mais longa para a mais curta"
    )


def test_alternancia_de_extensoes_esta_ordenada_por_comprimento():
    """Guard estrutural: impede a regressao de voltar por uma extensao NOVA.

    O teste acima cobre os tres casos conhecidos. Este cobre os que ainda nao
    existem -- quem acrescentar `yamlx` depois de `yaml` reprova aqui, e nao numa
    sessao futura que perde uma hora atras de um caminho morto inexistente.
    """
    bloco = re.search(r"\(\?:([a-z0-9|]+)\)", record_gate.RE_CAMINHO_CITADO.pattern)
    assert bloco, "a forma do regex mudou; reavaliar este guard"
    exts = bloco.group(1).split("|")

    for i, curta in enumerate(exts):
        for longa in exts[i + 1 :]:
            assert not longa.startswith(curta), (
                f"`{curta}` vem antes de `{longa}` e a alternancia casa a primeira que serve: "
                f"toda citacao de .{longa} sera truncada em .{curta}"
            )


class _RaizSemIrmao(os.PathLike):
    """A mesma raiz, sem repositorio irmao ao lado -- e o que um clone ve."""

    def __init__(self, raiz: Path) -> None:
        self._raiz = raiz
        # Caminho que nunca existe: substitui `RAIZ.parent` na resolucao.
        self._sem_irmao = raiz / ".venv" / "__sem_irmao__"

    def __fspath__(self) -> str:
        return os.fspath(self._raiz)

    def __truediv__(self, outro):
        return self._raiz / outro

    def __str__(self) -> str:
        return str(self._raiz)

    @property
    def parent(self):
        return self._sem_irmao

    @property
    def name(self) -> str:
        return self._raiz.name


def test_o_corpus_resolve_tambem_sem_o_repositorio_irmao(monkeypatch, corpus_prescritivo_em_lote):
    """O teste acima aprova por VIZINHANCA, e este fecha essa porta.

    `referencias_mortas` resolve cada citacao contra tres raizes, e a terceira e
    `RAIZ.parent` -- a raiz multiprojeto. Nesta maquina o `Site` mora dentro
    dela, entao um caminho do repositorio IRMAO resolve: nao porque este
    repositorio o tenha, mas porque o irmao esta no disco ao lado. Num clone de
    CI nao ha irmao, e o mesmo endereco morre.

    A busca no pai existe de proposito, para registro multiprojeto que enderaca
    de cima -- nao e defeito. O efeito colateral e que o veredito depende da
    topologia do disco de quem roda, e na direcao pior: local aprova, publicacao
    reprova.

    MEDIDO EM 2026-09-12, e foi o que custou nove commits vermelhos entre 09-11
    09:56 e 09-12 15:15. O corpus tinha zero referencias mortas nesta maquina e
    duas no CI, no mesmo commit. Pior: o workflow declara `paths-ignore` para
    `reports/**` e `**/*.md`, entao o commit que INTRODUZ a referencia morta num
    relatorio nao dispara corrida nenhuma -- o vermelho aparece no proximo
    commit que toca codigo, atribuido a quem nao o causou.

    A saida correta ja existia e e independente de maquina: declarar o caminho
    em `referencias_nao_resolviveis`, que e o campo que separa citar-para-apontar
    de citar-para-dizer-que-sumiu.
    """
    prescritivos, textos = corpus_prescritivo_em_lote
    monkeypatch.setattr(record_gate, "RAIZ", _RaizSemIrmao(RAIZ))
    mortas = record_gate.referencias_mortas_em_lote(prescritivos, textos=textos)
    assert not mortas, (
        "referencia que so resolve porque a raiz multiprojeto esta no disco ao lado -- "
        "no clone isto reprova:\n  " + "\n  ".join(f"{k}: {v}" for k, v in mortas.items())
    )


def test_referencia_existe_nao_resolve_no_repositorio_irmao(tmp_path, monkeypatch):
    """Fail-closed local: arquivo apenas em RAIZ.parent nao satisfaz o portao."""
    site = tmp_path / "Site"
    doc = site / "reports" / "REG.md"
    doc.parent.mkdir(parents=True)
    doc.write_text("# reg\n", encoding="utf-8")
    (tmp_path / "memoria").mkdir()
    (tmp_path / "memoria" / "HERMES.md").write_text("# irmao\n", encoding="utf-8")
    monkeypatch.setattr(record_gate, "RAIZ", site)
    assert record_gate._referencia_existe("memoria/HERMES.md", doc) is False


def _registro_com_pendencia(raiz: Path, nome: str, corpo_fm: str) -> str:
    """Escreve um registro minimo valido com o bloco de pendencia dado."""
    (raiz / "reports").mkdir(exist_ok=True)
    rel = f"reports/{nome}"
    (raiz / rel).write_text(
        "---\n"
        f"id: {nome.lower().removesuffix('.md')}\n"
        "tipo: relatorio\nescopo: Site\nautor: claude@opus-5\n"
        "criado_em: 2026-09-12\ncommit: 134013b0\nclasses: [interno]\n"
        "caminhos:\n  - engine/alvo.py\n"
        "verificado:\n  - nada\nnao_verificado:\n  - nada\n"
        f"{corpo_fm}---\n\ncorpo\n",
        encoding="utf-8",
    )
    return rel


def test_pendencia_aberta_aparece_e_nao_bloqueia(tmp_path, monkeypatch):
    """O ponto inteiro do mecanismo: visibilidade sem chantagem.

    Pendencia que impede commit vira pendencia que alguem apaga. O valor esta em
    ela aparecer na tela que todo condutor ve, nao em segurar o trabalho refem.
    """
    rel = _registro_com_pendencia(
        tmp_path,
        "COM-PENDENCIA.md",
        "pendencias:\n  - id: pend-teste-abrir-pr\n    o_que: Abrir o PR upstream\n    dono: Tier 0\n    prazo: 2099-01-01\n",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: [rel])
    monkeypatch.setattr(record_gate, "_git", lambda *a: f"{rel}\n" if a[:1] == ("ls-files",) else "")

    erros, _ = record_gate.verificar()
    assert not erros, f"pendencia aberta nao pode bloquear: {erros}"

    abertas, orfas = record_gate.coletar_pendencias()
    assert [i["id"] for i in abertas] == ["pend-teste-abrir-pr"]
    assert abertas[0]["origem"] == rel
    assert abertas[0]["vencida"] is False
    assert orfas == []


def test_pendencia_aparece_mesmo_sem_nada_em_stage(tmp_path, monkeypatch, capsys):
    """O comando que a SS9.2 manda rodar ao COMECAR o trabalho -- e ai nada esta em stage.

    Medido em 2026-09-12: a impressao morava depois do retorno antecipado de
    `main()`, entao o condutor que seguia o CLAUDE.md a risca via "Nada em stage"
    e nenhuma tarefa. A pendencia so aparecia para quem ja estava commitando algo,
    que e justamente quem nao precisa da lista.
    """
    rel = _registro_com_pendencia(
        tmp_path,
        "COM-PENDENCIA.md",
        "pendencias:\n  - id: pend-teste-sem-stage\n    o_que: Aparecer com stage vazio\n    dono: Tier 0\n    prazo: 2099-01-01\n",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", list)
    monkeypatch.setattr(record_gate, "_git", lambda *a: f"{rel}\n" if a[:1] == ("ls-files",) else "")

    assert record_gate.main() == 0, "stage vazio nunca bloqueia"
    saida = capsys.readouterr().out
    assert "pend-teste-sem-stage" in saida, f"a lista de trabalho tem de aparecer:\n{saida}"


def test_pendencia_encerra_por_append_e_nunca_por_remocao(tmp_path, monkeypatch):
    """Registro publicado nao se reescreve -- a mesma regra do ledger.

    A pendencia continua no registro que a criou; quem resolve declara o id num
    registro NOVO. Assim a trilha guarda quando nasceu e quando fechou, em vez
    de perder as duas pontas junto com a linha apagada.
    """
    origem = _registro_com_pendencia(
        tmp_path,
        "ORIGEM.md",
        "pendencias:\n  - id: pend-teste-fechar\n    o_que: Trocar o regex pela fonte canonica\n    dono: agente\n",
    )
    fecho = _registro_com_pendencia(tmp_path, "FECHO.md", "pendencias_resolvidas:\n  - pend-teste-fechar\n")
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: [fecho])
    monkeypatch.setattr(record_gate, "_git", lambda *a: f"{origem}\n{fecho}\n" if a[:1] == ("ls-files",) else "")

    erros, _ = record_gate.verificar()
    assert not erros, erros
    abertas, orfas = record_gate.coletar_pendencias()
    assert not abertas, "o append de encerramento nao retirou a pendencia da lista de abertas"
    assert not orfas
    assert "pend-teste-fechar" in (tmp_path / origem).read_text(encoding="utf-8"), (
        "o registro de origem foi reescrito; encerramento e append, nao remocao"
    )


def test_pendencia_vencida_e_marcada_pela_data(tmp_path, monkeypatch):
    """Sem prazo nao se distingue guardado de esquecido -- SS2.1 da raiz."""
    rel = _registro_com_pendencia(
        tmp_path,
        "VENCIDA.md",
        "pendencias:\n  - id: pend-teste-vencida\n    o_que: Decidir o destino dos patches\n    dono: Tier 0\n    prazo: 2026-09-01\n",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: [rel])
    monkeypatch.setattr(record_gate, "_git", lambda *a: f"{rel}\n" if a[:1] == ("ls-files",) else "")

    abertas, _ = record_gate.coletar_pendencias(hoje=date(2026, 9, 12))
    assert abertas[0]["vencida"] is True
    abertas_antes, _ = record_gate.coletar_pendencias(hoje=date(2026, 8, 1))
    assert abertas_antes[0]["vencida"] is False


@pytest.mark.parametrize(
    ("bloco", "fragmento"),
    [
        ("pendencias:\n  - id: X\n    o_que: a\n    dono: b\n", "id invalido"),
        ("pendencias:\n  - id: pend-sem-o-que\n    dono: b\n", "o_que"),
        ("pendencias:\n  - id: pend-sem-dono\n    o_que: a\n", "dono"),
        ("pendencias:\n  - id: pend-prazo-ruim\n    o_que: a\n    dono: b\n    prazo: ontem\n", "ISO"),
        ("pendencias: nao-e-lista\n", "tem de ser uma lista"),
        ("pendencias_resolvidas:\n  - pend-que-nunca-existiu\n", "nunca foi declarado"),
    ],
)
def test_declaracao_malformada_bloqueia(tmp_path, monkeypatch, bloco, fragmento):
    """Pendencia aberta nunca bloqueia; declaracao ILEGIVEL bloqueia sempre.

    A distincao e o contrato: o portao nao julga o trabalho pendente, mas se
    recusa a aceitar uma declaracao que ele nao consegue exibir -- pendencia
    invisivel e exatamente o defeito que o campo existe para corrigir.
    """
    rel = _registro_com_pendencia(tmp_path, "MALFORMADA.md", bloco)
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: [rel])
    monkeypatch.setattr(record_gate, "_git", lambda *a: f"{rel}\n" if a[:1] == ("ls-files",) else "")

    erros, _ = record_gate.verificar()
    assert any(fragmento in e for e in erros), f"esperava erro contendo '{fragmento}', veio: {erros}"


def test_referencias_mortas_em_lote_e_isomorfo_ao_unitario(tmp_path, monkeypatch):
    """A varredura em lote devolve exatamente o mesmo veredito da chamada por arquivo."""
    (tmp_path / "engine").mkdir()
    (tmp_path / "engine" / "vivo.py").write_text("x = 1\n", encoding="utf-8")
    (tmp_path / "reports").mkdir()
    (tmp_path / "reports" / "A.md").write_text(
        "---\nid: a\nreferencias_nao_resolviveis:\n  - antigo/sumiu.py\n---\n"
        "Vivo `engine/vivo.py`, historico `antigo/sumiu.py`, morto `faltando/um.py` e `faltando/dois.py`.\n",
        encoding="utf-8",
    )
    (tmp_path / "reports" / "B.md").write_text(
        "---\nid: b\n---\nRepete `faltando/um.py` e `engine/vivo.py`.\n",
        encoding="utf-8",
    )
    (tmp_path / "reports" / "C.md").write_text(
        "---\nid: c\n---\nSo aponta `engine/vivo.py`.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "_e_derivado", lambda _rel: False)

    docs = ["reports/A.md", "reports/B.md", "reports/C.md"]
    esperado = {d: m for d in docs if (m := record_gate.referencias_mortas(d))}
    obtido = record_gate.referencias_mortas_em_lote(docs)
    assert obtido == esperado
    assert obtido == {
        "reports/A.md": ["faltando/um.py", "faltando/dois.py"],
        "reports/B.md": ["faltando/um.py"],
    }


def test_ancestral_cache_equivale_ao_git_direto(tmp_path):
    """Cache em lote de `git rev-list HEAD` concorda exatamente com cat-file + merge-base."""

    def _g(*args: str) -> str:
        r = subprocess.run(["git", *args], cwd=tmp_path, capture_output=True, text=True, check=True)
        return r.stdout.strip()

    _g("init", "-q", "-b", "main")
    _g("config", "user.email", "t@t.invalid")
    _g("config", "user.name", "T")
    (tmp_path / "f.txt").write_text("1\n", encoding="utf-8")
    _g("add", "f.txt")
    _g("commit", "-qm", "c1")
    c1 = _g("rev-parse", "HEAD")

    _g("checkout", "-qb", "side")
    (tmp_path / "s.txt").write_text("side\n", encoding="utf-8")
    _g("add", "s.txt")
    _g("commit", "-qm", "c_side")
    c_side = _g("rev-parse", "HEAD")

    _g("checkout", "-q", "main")
    (tmp_path / "f.txt").write_text("2\n", encoding="utf-8")
    _g("add", "f.txt")
    _g("commit", "-qm", "c2")

    ancestrais = record_index._carregar_ancestrais_head(tmp_path)
    assert ancestrais is not None
    for candidato, esperado in (
        (c1, True),
        (c1[:7], True),
        (c_side, False),
        ("deadbeef1234", None),
    ):
        com_cache = record_index._ancestral(candidato, tmp_path, ancestrais=ancestrais)
        sem_cache = record_index._ancestral(candidato, tmp_path, ancestrais=None)
        assert com_cache is esperado
        assert com_cache is sem_cache


def _setup_lote(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, rev_yaml: str) -> tuple[list[str], list[str]]:
    reports = tmp_path / "reports"
    reports.mkdir(exist_ok=True)
    (reports / "R1.md").write_text(
        "---\nid: r1\ntipo: registro\nescopo: Site\nautor: gemini\n"
        "criado_em: 2026-12-01\ncaminhos:\n  - a.py\n  - b.py\n"
        "verificado:\n  - ok\nnao_verificado:\n  - nada\n---\n",
        encoding="utf-8",
    )
    (reports / "R2.md").write_text(
        "---\nid: r2\ntipo: registro\nescopo: Site\nautor: gemini\n"
        "criado_em: 2026-12-02\ncaminhos:\n  - a.py\n  - c.py\n"
        "verificado:\n  - ok\nnao_verificado:\n  - nada\n---\n",
        encoding="utf-8",
    )
    (reports / "REV.md").write_text(
        "---\nid: rev\ntipo: registro\nescopo: Site\nautor: gemini\n"
        "criado_em: 2026-12-20\nverificado:\n  - ok\nnao_verificado:\n  - nada\n"
        f"{rev_yaml}---\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["a.py", "reports/REV.md"])
    monkeypatch.setattr(
        record_gate,
        "_git",
        lambda *a: "reports/R1.md\nreports/R2.md\n" if a[:1] == ("ls-files",) else "",
    )
    return record_gate.verificar()


def test_revisoes_de_ancora_em_lote_aceita_grupo_valido(tmp_path, monkeypatch):
    rev_yaml = (
        "revisoes_de_ancora:\n"
        "  - registros: [r1, r2]\n"
        "    caminhos: [a.py]\n"
        "    parecer: mudanca compativel preservando ancoras\n"
    )
    erros, _ = _setup_lote(tmp_path, monkeypatch, rev_yaml)
    assert not erros, erros


def test_revisoes_de_ancora_em_lote_rejeita_id_inexistente_ou_fantasma_ou_caminho_nao_declarado(tmp_path, monkeypatch):
    # ID inexistente
    erros, _ = _setup_lote(
        tmp_path,
        monkeypatch,
        "revisoes_de_ancora:\n  - registros: [r1, nao-existe]\n    caminhos: [a.py]\n    parecer: ok\n",
    )
    assert any("inexistente: nao-existe" in e for e in erros), erros

    # ID fantasma (sem caminho em comum com `caminhos`)
    erros, _ = _setup_lote(
        tmp_path,
        monkeypatch,
        "revisoes_de_ancora:\n  - registros: [r1, r2]\n    caminhos: [b.py]\n    parecer: ok\n",
    )
    assert any("r2" in e and "nenhum caminho revisado" in e for e in erros), erros

    # Caminho nao declarado por nenhum registro listado
    erros, _ = _setup_lote(
        tmp_path,
        monkeypatch,
        "revisoes_de_ancora:\n  - registros: [r1, r2]\n    caminhos: [a.py, z.py]\n    parecer: ok\n",
    )
    assert any("z.py" in e for e in erros), erros

    # Ambos `registro` e `registros`
    erros, _ = _setup_lote(
        tmp_path,
        monkeypatch,
        "revisoes_de_ancora:\n  - registro: r1\n    registros: [r2]\n    caminhos: [a.py]\n    parecer: ok\n",
    )
    assert any("nao ambos" in e for e in erros), erros


def test_coletar_pendencias_com_cache_equivale_ao_direto(tmp_path, monkeypatch):
    reports = tmp_path / "reports"
    reports.mkdir()
    (reports / "P1.md").write_text(
        "---\nid: p1\ntipo: registro\nescopo: Site\nautor: gemini\n"
        "criado_em: 2026-12-01\nverificado:\n  - ok\nnao_verificado:\n  - nada\n"
        "pendencias:\n  - id: pend-teste-cache\n    o_que: checar cache\n    dono: gemini\n---\n",
        encoding="utf-8",
    )
    (reports / "P2.md").write_text(
        "---\nid: p2\ntipo: registro\nescopo: Site\nautor: gemini\n"
        "criado_em: 2026-12-02\nverificado:\n  - ok\nnao_verificado:\n  - nada\n---\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(
        record_gate, "_git", lambda *a: "reports/P1.md\nreports/P2.md\n" if a[:1] == ("ls-files",) else ""
    )
    _, registros_lidos = record_gate._ler_registros_ancorados()
    direto = record_gate.coletar_pendencias(date(2026, 12, 20))
    com_cache = record_gate.coletar_pendencias(date(2026, 12, 20), registros_lidos=registros_lidos)
    assert com_cache == direto
    assert len(com_cache[0]) == 1
    assert com_cache[0][0]["id"] == "pend-teste-cache"


def test_imprimir_avisos_agrupa_dois_ou_mais_nao_vigentes(capsys):
    avisos = [
        "reports/A.md (SUSPEITO, config_medida divergente -- python: '3.14.9') ancora ['x.py']. Nao bloqueia: registro nao vigente.",
        "reports/B.md (SUSPEITO, config_medida divergente -- python: '3.14.9') ancora ['x.py']. Nao bloqueia: registro nao vigente.",
    ]
    record_gate._imprimir_avisos(avisos)
    saida = capsys.readouterr().out
    assert "[2] SUSPEITO -- config_medida divergente -- python: '3.14.9'" in saida
    assert "reports/A.md" in saida
    assert "reports/B.md" in saida
    assert "--plano-reconciliacao" in saida


def test_gerar_plano_reconciliacao_produz_yaml_agrupado_e_supersede(tmp_path, monkeypatch):
    reports = tmp_path / "reports"
    reports.mkdir()
    for nome, extra in (
        ("V1.md", ""),
        ("V2.md", ""),
        ("S1.md", "config_medida:\n  python: '3.14.9'\n"),
    ):
        (reports / nome).write_text(
            f"---\nid: {nome[:-3].lower()}\ntipo: registro\nescopo: Site\nautor: gemini\n"
            f"criado_em: 2026-12-01\ncaminhos:\n  - a.py\n{extra}"
            "verificado:\n  - ok\nnao_verificado:\n  - nada\n---\n",
            encoding="utf-8",
        )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: ["a.py"])
    monkeypatch.setattr(
        record_gate,
        "_git",
        lambda *a: "reports/V1.md\nreports/V2.md\nreports/S1.md\n" if a[:1] == ("ls-files",) else "",
    )
    plano = record_gate.gerar_plano_reconciliacao(date(2026, 12, 20))
    parsed = yaml.safe_load(plano)
    assert parsed["revisoes_de_ancora"][0]["registros"] == ["v1", "v2"]
    assert parsed["revisoes_de_ancora"][0]["caminhos"] == ["a.py"]
    assert parsed["supersede"] == ["s1"]


def test_pendencia_re_prazada_move_prazo_e_preserva_a_declaracao_original(tmp_path, monkeypatch):
    """Re-prazo e append: muda prazo/dono vigentes, nunca reescreve o registro que declarou."""
    origem = _registro_com_pendencia(
        tmp_path,
        "ORIGEM-REPRAZO.md",
        "pendencias:\n  - id: pend-teste-reprazar\n    o_que: Depende de dado externo\n    dono: Tier 0\n    prazo: 2026-09-01\n",
    )
    reprazo = _registro_com_pendencia(
        tmp_path,
        "REPRAZO.md",
        "pendencias_reprazadas:\n  - id: pend-teste-reprazar\n    dono: Tier 0\n    prazo: 2099-01-01\n    motivo: Decisao do Tier 0 em 2026-09-12\n",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: [reprazo])
    monkeypatch.setattr(record_gate, "_git", lambda *a: f"{origem}\n{reprazo}\n" if a[:1] == ("ls-files",) else "")

    erros, _ = record_gate.verificar()
    assert not erros, erros
    abertas, orfas = record_gate.coletar_pendencias(hoje=date(2026, 9, 12))
    assert not orfas
    assert len(abertas) == 1
    item = abertas[0]
    assert item["vencida"] is False, "re-prazo vigente tem de valer no calculo de vencimento"
    assert item["prazo"] == "2099-01-01"
    assert item["origem"] == origem, "a declaracao original permanece como origem"
    assert item["reprazada"]["origem"] == reprazo
    assert "2026-09-01" in (tmp_path / origem).read_text(encoding="utf-8"), "registro original reescrito"


@pytest.mark.parametrize(
    ("bloco", "fragmento"),
    [
        (
            "pendencias_reprazadas:\n  - id: pend-teste-sem-motivo\n    prazo: 2099-01-01\n",
            "motivo e obrigatorio",
        ),
        (
            "pendencias_reprazadas:\n  - id: pend-teste-data-ruim\n    prazo: amanha\n    motivo: x\n",
            "data ISO",
        ),
        (
            "pendencias_reprazadas:\n  - id: pend-nunca-declarado\n    prazo: 2099-01-01\n    motivo: x\n",
            "nunca foi declarado",
        ),
    ],
)
def test_re_prazo_malformado_ou_orfao_reprova(tmp_path, monkeypatch, bloco, fragmento):
    rel = _registro_com_pendencia(tmp_path, "REPRAZO-RUIM.md", bloco)
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: [rel])
    monkeypatch.setattr(record_gate, "_git", lambda *a: f"{rel}\n" if a[:1] == ("ls-files",) else "")

    erros, _ = record_gate.verificar()
    assert any(fragmento in e for e in erros), f"esperava {fragmento!r} em {erros}"


def test_re_prazo_de_pendencia_ja_encerrada_reprova(tmp_path, monkeypatch):
    origem = _registro_com_pendencia(
        tmp_path,
        "ORIGEM-FECHADA.md",
        "pendencias:\n  - id: pend-teste-fechada\n    o_que: Ja resolvida\n    dono: Tier 0\n",
    )
    fecho = _registro_com_pendencia(tmp_path, "FECHO-R.md", "pendencias_resolvidas:\n  - pend-teste-fechada\n")
    reprazo = _registro_com_pendencia(
        tmp_path,
        "REPRAZO-FECHADA.md",
        "pendencias_reprazadas:\n  - id: pend-teste-fechada\n    prazo: 2099-01-01\n    motivo: x\n",
    )
    monkeypatch.setattr(record_gate, "RAIZ", tmp_path)
    monkeypatch.setattr(record_gate, "arquivos_em_stage", lambda: [reprazo])
    monkeypatch.setattr(
        record_gate,
        "_git",
        lambda *a: f"{origem}\n{fecho}\n{reprazo}\n" if a[:1] == ("ls-files",) else "",
    )

    erros, _ = record_gate.verificar()
    assert any("ja encerrado" in e for e in erros), erros
