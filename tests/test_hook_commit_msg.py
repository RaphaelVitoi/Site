"""Os DOIS estados do portao de mensagem de commit.

Este portao existia, rodava, e a regra dele nao implementava a propria intencao
declarada. Descoberto em 2026-08-28 do jeito mais direto: ele rejeitou
`feat(frente-4): ...`, um escopo que a classe de caracteres explicitamente
tentava admitir.

A causa e de expressao regular POSIX: **dentro de colchetes a contrabarra e
literal**. `[a-zA-Z0-9_\\-\\.\\/]` nao diz "sublinhado, hifen, ponto, barra" --
diz "sublinhado, a faixa de contrabarra ate contrabarra, ponto, contrabarra,
barra". O hifen vira operador de faixa e **sai** do conjunto; a contrabarra
**entra**. Escopo com hifen reprovava, escopo com contrabarra passava.

Sobreviveu porque nenhum teste exercitava o portao -- so o commit exercitava, e
so no estado que passa. Portao cujo verde e o unico estado observado nao e
portao verificado: e portao com metade da evidencia. Este arquivo cobre a outra
metade.

Nao ha copia da regra aqui: o teste **executa o hook** com `sh`. Duas fontes
para uma regra divergem por construcao, e uma regra de portao duplicada num
teste e a forma mais silenciosa disso -- o lado esquecido continua aprovando.
"""

from __future__ import annotations

import functools
import json
import os
from pathlib import Path
import shutil
import subprocess  # noqa: S404  # Record-Id: registro-2026-10-20-saneamento-quality-gate-ascii-e-reconciliacao-de-ancoras

import pytest

RAIZ = Path(__file__).resolve().parent.parent
HOOK = RAIZ / ".husky" / "commit-msg"


def _localizar_sh() -> str | None:
    candidatos = [
        r"C:\Program Files\Git\bin\sh.exe",
        r"C:\Program Files\Git\bin\bash.exe",
        r"C:\Program Files\Git\usr\bin\sh.exe",
        r"C:\Program Files\Git\usr\bin\bash.exe",
        r"C:\Program Files (x86)\Git\bin\sh.exe",
    ]
    for c in candidatos:
        if Path(c).is_file():
            return c
    for cmd in ("sh", "bash"):
        encontrado = shutil.which(cmd)
        if encontrado and "WindowsApps" not in encontrado:
            return encontrado
    return None


SH = _localizar_sh()

pytestmark = pytest.mark.skipif(
    SH is None or not HOOK.exists(),
    reason="o hook e um script sh; sem interpretador POSIX nao ha o que exercitar",
)


@functools.lru_cache(maxsize=1)
def _git_index_origem() -> Path | None:
    """Caminho do indice git real para copia isolada por teste (lock-free no xdist)."""
    r = subprocess.run(
        ["git", "rev-parse", "--git-path", "index"], cwd=RAIZ, capture_output=True, text=True, check=False
    )
    if r.returncode != 0 or not r.stdout.strip():
        return None
    p = Path(r.stdout.strip())
    if not p.is_absolute():
        p = (RAIZ / p).resolve()
    return p if p.is_file() else None


def _tree_sha(env: dict[str, str] | None = None) -> str:
    """tree SHA do indice informado (ou do indice de RAIZ) -- igual ao `git write-tree` do hook."""
    r = subprocess.run(["git", "write-tree"], cwd=RAIZ, capture_output=True, text=True, check=False, env=env)
    return r.stdout.strip() if r.returncode == 0 else ""


def _assinatura(nome: str, tier: str = "[Tier 1]", *, sem_ts: bool = False, extras: str = "") -> str:
    """Linha Assinatura com a anatomia completa dos seis campos.

    `sha={SHA}` e placeholder: `_rodar_com_autor` o resolve com o tree SHA real
    do indice, para que a assinatura case com o `git write-tree` do hook.
    """
    ts = "" if sem_ts else "ts=2026-11-12T10:00:00-03:00 "
    return f"Assinatura: {nome} {tier} -- modelo=m condutor=c {ts}sha={{SHA}} supervisao=assistida sessao=t{extras}"


def _rodar(mensagem: str, tmp_path) -> subprocess.CompletedProcess:
    """Exercita a REGRA DE ASSUNTO, e so ela.

    Desde 2026-09-12 o hook tambem exige a linha `Assinatura:` e confere que o
    campo de autor concorda com ela. Estes casos foram escritos para medir o
    padrao Conventional Commits; sem a assinatura eles passariam a reprovar por
    OUTRO motivo, e um teste que reprova pelo motivo errado nao mede nada -- e a
    mesma armadilha que o cabecalho deste arquivo descreve.

    A assinatura entra aqui, e o autor vai por AMBIENTE: depender da config da
    maquina faria o resultado mudar conforme quem roda.
    """
    return _rodar_com_autor(
        f"{mensagem}\n\n{_assinatura('Claude Opus 5', '[Tier 1.B]')}\n",
        "Claude Opus 5",
        tmp_path,
    )


ACEITAS = [
    "feat(frente-4): escopo com hifen -- o caso que estava reprovando",
    "feat(engine): escopo simples",
    "fix(core/config): escopo com barra",
    "docs(a.b): escopo com ponto",
    "chore(scripts_ops): escopo com sublinhado",
    "refactor: sem escopo",
    "feat(api)!: mudanca incompativel",
    "ops(ci-cd): hifen no meio de um escopo composto",
    "data(vegaml): integrar Onda 1 Colab (4330 pseudo-rotulos)",
]

REJEITADAS = [
    "mede a autoridade de roteamento",
    "feat mede sem os dois pontos",
    "feito(frente-4): tipo que nao existe",
    "feat(escopo com espaco): espaco nao e caractere de escopo",
    "feat(frente-4):",
    "",
]

DE_OPERACAO_DO_GIT = [
    "Merge branch 'master'",
    'Revert "feat(x): y"',
    "fixup! feat(x): y",
    "squash! feat(x): y",
    "WIP: rascunho",
]


@pytest.mark.parametrize("mensagem", ACEITAS)
def test_o_portao_aceita_o_que_a_regra_declara_aceitar(mensagem, tmp_path):
    r = _rodar(mensagem, tmp_path)
    assert r.returncode == 0, f"rejeitou indevidamente {mensagem!r}:\n{r.stdout}{r.stderr}"


@pytest.mark.parametrize("mensagem", REJEITADAS)
def test_o_portao_reprova_e_diz_por_que(mensagem, tmp_path):
    """Metade que faltava. E confere a MENSAGEM, nao so o codigo de saida:
    `returncode != 0` prova que ALGO reprovou, nunca que o alvo reprovou."""
    r = _rodar(mensagem, tmp_path)
    assert r.returncode != 0, f"aprovou indevidamente {mensagem!r}"
    assert "COMMIT-MSG REJEITADO" in r.stdout + r.stderr, (
        f"reprovou {mensagem!r} por outro motivo:\n{r.stdout}{r.stderr}"
    )


@pytest.mark.parametrize("mensagem", DE_OPERACAO_DO_GIT)
def test_mensagens_geradas_pelo_proprio_git_passam(mensagem, tmp_path):
    assert _rodar(mensagem, tmp_path).returncode == 0, mensagem


def test_a_contrabarra_nao_e_caractere_de_escopo(tmp_path):
    """O efeito colateral do defeito, fixado para nao voltar: a classe antiga
    admitia contrabarra em escopo, que ninguem pediu e ninguem quer."""
    mensagem = "feat(a" + chr(92) + "b): escopo com contrabarra"
    assert _rodar(mensagem, tmp_path).returncode != 0, (
        "a contrabarra voltou a ser aceita em escopo -- a classe de caracteres "
        "provavelmente voltou a escapar o hifen com contrabarra"
    )


def test_so_a_primeira_linha_decide(tmp_path):
    """Corpo de commit e prosa livre; a regra vale para o assunto. Sem isto,
    qualquer linha do corpo poderia salvar um assunto invalido."""
    r = _rodar("assunto invalido\n\nfeat(x): esta linha nao pode salvar o assunto\n", tmp_path)
    assert r.returncode != 0
    r_ok = _rodar("feat(x): assunto valido\n\n- item: com dois pontos\n- outro item\n", tmp_path)
    assert r_ok.returncode == 0, f"{r_ok.stdout}{r_ok.stderr}"


def test_comentarios_do_editor_sao_ignorados(tmp_path):
    """`git commit` sem -m entrega o arquivo com as linhas `#` do template."""
    r = _rodar("# comentario do git\nfeat(x): assunto depois do comentario\n", tmp_path)
    assert r.returncode == 0, f"{r.stdout}{r.stderr}"


# ---------------------------------------------------------------------------
# IDENTIDADE DE AUTORIA -- a metade da SS7 que nao era executavel.
#
# Medido em 2026-09-12: dos seis commits daquele dia rotulados `Codex GPT-5`,
# CINCO eram do Gemini 3.8 Flash via Antigravity CLI, e havia uma unica entrada
# GPT. O rotulo estava errado em cinco de seis, e nada acusava -- a identidade
# do git e residual, sobrevive a sessao que a escreveu, e o veiculo que herdou
# nao a sobrescreve no comando.
#
# O autor entra por AMBIENTE, nao pela configuracao da maquina: `git var` honra
# GIT_AUTHOR_NAME, e sem isso o teste mediria a config de quem esta rodando --
# passaria ou falharia conforme o dia, que e o oposto de guard.


def _rodar_com_autor(mensagem: str, autor: str, tmp_path) -> subprocess.CompletedProcess:
    assert SH is not None
    ambiente = {
        **os.environ,
        "GIT_AUTHOR_NAME": autor,
        "GIT_AUTHOR_EMAIL": "noreply@exemplo.invalid",
    }
    if (origem := _git_index_origem()) is not None:
        idx_copia = tmp_path / "git_index"
        shutil.copy2(origem, idx_copia)
        ambiente["GIT_INDEX_FILE"] = str(idx_copia)
    arquivo = tmp_path / "COMMIT_EDITMSG"
    mensagem = mensagem.replace("{SHA}", _tree_sha(env=ambiente))
    arquivo.write_text(mensagem, encoding="utf-8")
    return subprocess.run(
        [SH, HOOK.as_posix(), arquivo.as_posix()],
        cwd=RAIZ,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        env=ambiente,
    )


COERENTES = [
    ("Claude Opus 5", _assinatura("Claude Opus 5", "[Tier 1.B]")),
    # A forma composta veiculo@modelo da SS7 e o nome do campo de autor sao a
    # MESMA identidade em duas convencoes. Comparacao literal reprovaria as duas.
    ("Gemini 3.8 Flash", _assinatura("antigravity@gemini-3.8-flash")),
    ("ChatGPT 5.6", _assinatura("ChatGPT 5.6", "[Tier 1.B]")),
    # Autor e committer distintos: o campo de autor e de quem PRODUZIU.
    ("Gemini 3.8 Flash", _assinatura("Gemini 3.8 Flash via Claude Opus 5 como committer")),
]


@pytest.mark.parametrize(("autor", "linha"), COERENTES)
def test_autor_que_concorda_com_a_assinatura_passa(autor, linha, tmp_path):
    r = _rodar_com_autor(f"feat(x): assunto\n\n{linha}\n", autor, tmp_path)
    assert r.returncode == 0, f"reprovou identidade coerente:\n{r.stdout}{r.stderr}"


def test_o_caso_medido_em_12_09_seria_barrado(tmp_path):
    """O commit do Gemini que saiu assinado `Codex GPT-5`, cinco vezes num dia."""
    r = _rodar_com_autor(
        f"feat(theory): assunto\n\n{_assinatura('antigravity@gemini-3.8-flash')}\n",
        "Codex GPT-5",
        tmp_path,
    )
    assert r.returncode != 0, "identidade residual voltou a passar"
    saida = r.stdout + r.stderr
    assert "nao concorda" in saida, saida
    # A mensagem tem de entregar a correcao pronta. Regra que so acusa empurra o
    # operador para o `git config` global, que a SS7 proibe justamente por
    # empurrar a heranca para o proximo condutor.
    assert "git -c user.name=" in saida, saida
    assert "global" in saida, saida


def test_ausencia_de_assinatura_bloqueia(tmp_path):
    """Nasceu aviso e virou bloqueio por autorizacao do Tier 0 em 2026-09-12.

    Bloquear atinge tambem o Tier 0 commitando a mao, e isso foi pesado antes: o
    hook nao separa agente de humano sem confiar num campo que o proprio agente
    escolhe, e confiar nele daria ao agente o botao de se isentar. A regra vale
    para todos, e esse e o preco de nao ter excecao invocavel.
    """
    r = _rodar_com_autor("feat(x): sem assinatura nenhuma\n", "Codex GPT-5", tmp_path)
    assert r.returncode != 0, "a ausencia de Assinatura voltou a passar"
    saida = r.stdout + r.stderr
    assert "COMMIT-MSG REJEITADO" in saida, saida
    # A recusa tem de entregar o formato; regra que so acusa vira regra contornada.
    assert "Assinatura: <agente>" in saida, saida
    assert "agent_identities.json" in saida, saida


def test_merge_nao_precisa_declarar_identidade(tmp_path):
    """Mensagem gerada pelo git nao tem corpo de agente, e nao deve ganhar um."""
    r = _rodar_com_autor("Merge branch 'master'\n", "Codex GPT-5", tmp_path)
    assert r.returncode == 0, f"{r.stdout}{r.stderr}"


# ---------------------------------------------------------------------------
# CATALOGO CANONICO DE IDENTIDADE -- data/agent_identities.json.
#
# Medido em 2026-09-12: VINTE grafias de autor para cerca de cinco agentes. A
# checagem de coerencia nao alcanca isso, porque autor e assinatura erram juntos
# quando o condutor escreve a mesma variante nos dois. A fonte tem de ser externa
# a mensagem, e e por isso que existe catalogo.

CATALOGO = RAIZ / "data" / "agent_identities.json"


def _nomes_canonicos() -> set[str]:
    """Lido da fonte, nunca copiado -- catalogo copiado em teste diverge por padrao."""
    dados = json.loads(CATALOGO.read_text(encoding="utf-8"))
    return {i["nome"] for i in dados["canonicas"]}


def test_a_identidade_do_antigravity_esta_no_catalogo():
    """Determinada pelo Tier 0 em 2026-09-12: o CLI conduz o Gemini 3.8 Flash."""
    dados = json.loads(CATALOGO.read_text(encoding="utf-8"))
    gemini = [i for i in dados["canonicas"] if i["nome"] == "Gemini 3.8 Flash"]
    assert gemini, "a identidade determinada pelo Tier 0 saiu do catalogo"
    assert gemini[0]["veiculo"] == "antigravity"
    assert gemini[0]["email"] == "noreply@google.com"


def test_nenhuma_identidade_canonica_usa_e_mail_de_humano():
    """O incidente de 2026-08-30 em forma de guard."""
    dados = json.loads(CATALOGO.read_text(encoding="utf-8"))
    for item in dados["canonicas"]:
        email = item["email"]
        assert email.startswith("noreply@") or email.endswith(
            (
                "@users.noreply.github.com",
                ".users.noreply.github.com",
            )
        ), f"{item['nome']} usa um e-mail que pode resolver para perfil humano: {email}"


@pytest.mark.parametrize("nome", sorted(_nomes_canonicos()))
def test_todo_nome_do_catalogo_passa_sem_aviso(nome, tmp_path):
    r = _rodar_com_autor(f"feat(x): assunto\n\n{_assinatura(nome)}\n", nome, tmp_path)
    assert r.returncode == 0, f"{r.stdout}{r.stderr}"
    assert "nao esta em" not in r.stdout + r.stderr, f"canonico avisado: {r.stdout}{r.stderr}"


@pytest.mark.parametrize(
    "nome",
    [
        # As duas grafias abaixo EXISTEM no historico deste repositorio.
        "Chico SOTA v8.0 GOLD",  # o grupo no campo do autor individual
        "Gemini 3.8 Flash High",  # variante que divide o historico do agente em dois
    ],
)
def test_variante_fora_do_catalogo_avisa_sem_bloquear(nome, tmp_path):
    r = _rodar_com_autor(f"feat(x): assunto\n\n{_assinatura(nome)}\n", nome, tmp_path)
    assert r.returncode == 0, "o aviso de catalogo nunca bloqueia"
    assert "nao esta em" in r.stdout + r.stderr, f"variante passou calada:\n{r.stdout}{r.stderr}"


def test_toda_identidade_do_catalogo_declara_tier():
    """Sem `tier` o aviso de divergencia de Tier fica mudo para aquele autor."""
    dados = json.loads(CATALOGO.read_text(encoding="utf-8"))
    for item in dados["canonicas"]:
        assert str(item.get("tier", "")).isdigit(), f"{item['nome']} sem tier numerico"


def test_o_tier_errado_medido_em_14_09_avisa_sem_bloquear(tmp_path):
    """Dois commits do Gemini 3.8 Flash assinaram [Tier 2], reservado a Jules/Exa/Stitch/Devin."""
    r = _rodar_com_autor(
        f"chore(config): assunto\n\n{_assinatura('Gemini 3.8 Flash', '[Tier 2]')}\n",
        "Gemini 3.8 Flash",
        tmp_path,
    )
    saida = r.stdout + r.stderr
    assert r.returncode == 0, f"o aviso de Tier nunca bloqueia:\n{saida}"
    assert "declara Tier 2" in saida, saida
    assert "no Tier 1" in saida, saida


@pytest.mark.parametrize(
    ("autor", "linha"),
    [
        ("Gemini 3.8 Flash", _assinatura("Gemini 3.8 Flash", "[Tier 1.A]")),
        ("Claude Opus 5", _assinatura("Claude Opus 5", "[Tier 1.B]")),
        # Sem [Tier]: nada a conferir, nada a avisar.
        ("Gemini 3.8 Flash", _assinatura("antigravity@gemini-3.8-flash")),
        ("google-labs-jules[bot]", _assinatura("google-labs-jules[bot]", "[Tier 2] via Jules")),
    ],
)
def test_tier_coerente_nao_avisa(autor, linha, tmp_path):
    r = _rodar_com_autor(f"feat(x): assunto\n\n{linha}\n", autor, tmp_path)
    saida = r.stdout + r.stderr
    assert r.returncode == 0, saida
    assert "declara Tier" not in saida, saida


def test_o_aviso_casa_por_nome_exato_e_nao_por_substring(tmp_path):
    """'Claude' esta dentro de 'Claude Opus 5'. Casar por substring aceitaria a
    variante curta e derrotaria o proposito, que e justamente distinguir as duas."""
    assert "Claude" not in _nomes_canonicos(), "o catalogo nao deve trazer a forma curta"
    r = _rodar_com_autor(f"feat(x): assunto\n\n{_assinatura('Claude')}\n", "Claude", tmp_path)
    assert "nao esta em" in r.stdout + r.stderr, f"substring aceita:\n{r.stdout}{r.stderr}"


# ---------------------------------------------------------------------------
# ANATOMIA DE 5 CAMPOS -- ts= e carimbo do harness (CLAUDE.md SS0, 2026-11-12).
#
# O relogio nao pode ser declarado pelo condutor: seria um campo que ele
# escolheria, e a escolha e sempre a favor dele. Quem carimba e o hook, no ato
# do commit, com a hora do sistema.


def test_ts_ausente_e_injetado_pelo_harness(tmp_path):
    arquivo = tmp_path / "COMMIT_EDITMSG"
    r = _rodar_com_autor(
        f"feat(x): assunto\n\n{_assinatura('Devin (SWE-2 Flash)', '[Tier 1]', sem_ts=True)}\n",
        "Devin (SWE-2 Flash)",
        tmp_path,
    )
    assert r.returncode == 0, f"{r.stdout}{r.stderr}"
    assert "carimbo do harness" in r.stdout, f"injecao nao anunciada:\n{r.stdout}"
    corpo = arquivo.read_text(encoding="utf-8")
    import re

    assert re.search(r"ts=\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", corpo), corpo


def test_ts_presente_nao_e_reescrito(tmp_path):
    ts_fixo = "ts=2026-11-12T10:00:00-03:00"
    r = _rodar_com_autor(
        f"feat(x): assunto\n\n"
        f"Assinatura: Devin (SWE-2 Flash) [Tier 1] -- modelo=m condutor=c "
        f"{ts_fixo} sha={{SHA}} supervisao=assistida sessao=s1\n",
        "Devin (SWE-2 Flash)",
        tmp_path,
    )
    assert r.returncode == 0, f"{r.stdout}{r.stderr}"
    assert "carimbo do harness" not in r.stdout, "ts declarado foi reescrito"
    corpo = (tmp_path / "COMMIT_EDITMSG").read_text(encoding="utf-8")
    assert ts_fixo in corpo


def test_campo_ausente_rejeita_em_vez_de_avisar(tmp_path):
    """A anatomia virou exigencia: campos obrigatorios ausentes bloqueiam.

    A secao '--' existe para que o ts= seja injetado pelo harness -- assim a
    lista de ausentes cobre os outros cinco campos e NAO lista ts=.
    """
    r = _rodar_com_autor(
        "feat(x): assunto\n\nAssinatura: Claude Opus 5 [Tier 1.B] -- anotacao\n",
        "Claude Opus 5",
        tmp_path,
    )
    saida = r.stdout + r.stderr
    assert r.returncode != 0, saida
    assert "campos ausentes" in saida, saida
    linha_faltantes = next(linha for linha in saida.splitlines() if "campos ausentes" in linha)
    for campo in ("modelo=", "condutor=", "sha=", "supervisao=", "sessao="):
        assert campo in linha_faltantes, linha_faltantes
    assert "ts=" not in linha_faltantes, linha_faltantes


def test_campo_vazio_ou_nome_parecido_nao_conta(tmp_path):
    """'modelo=' sem valor e 'outro_modelo=' nao satisfazem o campo modelo=.

    Os demais campos estao validos: a lista de ausentes deve conter SOMENTE
    modelo= -- provando que nem vazio nem substring sao aceitos.
    """
    r = _rodar_com_autor(
        "feat(x): assunto\n\n"
        "Assinatura: Claude Opus 5 [Tier 1] -- modelo= condutor=c "
        "outro_modelo=n ts=2026-11-12T10:00:00-03:00 sha=abcd "
        "supervisao=assistida sessao=s\n",
        "Claude Opus 5",
        tmp_path,
    )
    saida = r.stdout + r.stderr
    assert r.returncode != 0, saida
    linha = next(linha for linha in saida.splitlines() if "campos ausentes" in linha)
    assert linha.endswith(" modelo="), linha
    for campo in ("condutor=", "ts=", "sha=", "supervisao=", "sessao="):
        assert campo not in linha, linha


def test_assinatura_apenas_agente_rejeita(tmp_path):
    """'Assinatura: <agente>' sem a anatomia nao e mais aceita."""
    r = _rodar_com_autor(
        "feat(x): assunto\n\nAssinatura: Claude Opus 5\n",
        "Claude Opus 5",
        tmp_path,
    )
    saida = r.stdout + r.stderr
    assert r.returncode != 0, saida
    assert "campos ausentes" in saida, saida


def test_sha_da_assinatura_contra_write_tree_em_repo_descartavel(tmp_path):
    """O sha= e conferido contra `git write-tree` no repo do commit.

    Formato hex valido NAO basta: valor divergente do tree do indice rejeita;
    SHA completo e prefixo >=4 sao aceitos, e o repo descartavel isola o teste
    do indice real de RAIZ.
    """
    git = shutil.which("git")
    if git is None:
        pytest.skip("git indisponivel para o repo descartavel")
    repo = tmp_path / "repo"
    repo.mkdir()

    def _git(*args: str) -> str:
        return subprocess.run(
            [git, *args],
            cwd=repo,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=True,
        ).stdout.strip()

    _git("init", "-q")
    _git("config", "user.email", "noreply@exemplo.invalid")
    _git("config", "user.name", "Claude Opus 5")
    (repo / "f.txt").write_text("x\n", encoding="utf-8")
    _git("add", ".")
    tree = _git("write-tree")
    assert len(tree) == 40

    def _rodar_repo(sha: str) -> subprocess.CompletedProcess:
        assert SH is not None
        msg = repo / "COMMIT_EDITMSG"
        msg.write_text(
            "feat(x): assunto\n\n"
            "Assinatura: Claude Opus 5 [Tier 1] -- modelo=m condutor=c "
            "ts=2026-11-12T10:00:00-03:00 "
            f"sha={sha} supervisao=assistida sessao=s\n",
            encoding="utf-8",
        )
        return subprocess.run(
            [SH, HOOK.as_posix(), msg.as_posix()],
            cwd=repo,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
            env={
                **os.environ,
                "GIT_AUTHOR_NAME": "Claude Opus 5",
                "GIT_AUTHOR_EMAIL": "noreply@exemplo.invalid",
            },
        )

    ok = _rodar_repo(tree)
    assert ok.returncode == 0, f"{ok.stdout}{ok.stderr}"
    prefixo = _rodar_repo(tree[:8])
    assert prefixo.returncode == 0, f"{prefixo.stdout}{prefixo.stderr}"
    errado = _rodar_repo("0" * 40)
    assert errado.returncode != 0, "sha divergente com formato valido passou"
    assert "tree SHA do indice" in errado.stdout + errado.stderr
    sujo = _rodar_repo(f"{tree[:8]}ZZZ")
    assert sujo.returncode != 0, "prefixo hex seguido de caracteres invalidos passou"


def test_gemini_4_carbon_solo_e_duo_orquestrador_passam_sem_avisos(tmp_path):
    """Garante assinatura canonica de Gemini 4 Carbon solo e em duo como orquestrador."""
    git = shutil.which("git")
    if git is None:
        pytest.skip("git indisponivel para o repo descartavel")
    repo = tmp_path / "repo_carbon"
    repo.mkdir()

    def _git(*args: str) -> str:
        return subprocess.run(
            [git, *args],
            cwd=repo,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=True,
        ).stdout.strip()

    _git("init", "-q")
    _git("config", "user.email", "noreply@google.com")
    _git("config", "user.name", "Gemini 4 Carbon")
    data_dir = repo / "data"
    data_dir.mkdir()
    (data_dir / "agent_identities.json").write_text(CATALOGO.read_text(encoding="utf-8"), encoding="utf-8")
    _git("add", ".")
    tree = _git("write-tree")

    assert SH is not None
    # 1) Modo Solo: Gemini 4 Carbon assina diretamente com seu proprio autor e Assinatura:
    msg_solo = repo / "COMMIT_SOLO"
    msg_solo.write_text(
        "feat(llm): operacao solo critica\n\n"
        "Assinatura: Gemini 4 Carbon [Tier 1] -- modelo=gemini-4-carbon condutor=antigravity "
        f"ts=2026-11-26T05:30:00-03:00 sha={tree} supervisao=assistida sessao=sess-solo-1\n",
        encoding="utf-8",
    )
    res_solo = subprocess.run(
        [SH, HOOK.as_posix(), msg_solo.as_posix()],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        env={**os.environ, "GIT_AUTHOR_NAME": "Gemini 4 Carbon", "GIT_AUTHOR_EMAIL": "noreply@google.com"},
    )
    saida_solo = res_solo.stdout + res_solo.stderr
    assert res_solo.returncode == 0, saida_solo
    assert "AVISO" not in saida_solo, saida_solo

    # 2) Modo Duo como Orquestrador: Executor Hydrogen assina e Carbon recebe Co-authored-by:
    msg_duo = repo / "COMMIT_DUO"
    msg_duo.write_text(
        "feat(llm): duo orchestrator carbon + hydrogen\n\n"
        "Assinatura: Gemini 4 Hydrogen [Tier 1] -- modelo=gemini-4-hydrogen condutor=antigravity "
        f"ts=2026-11-26T05:30:00-03:00 sha={tree} supervisao=assistida sessao=sess-duo-1\n\n"
        "Co-authored-by: Gemini 4 Carbon <noreply@google.com>\n",
        encoding="utf-8",
    )
    res_duo = subprocess.run(
        [SH, HOOK.as_posix(), msg_duo.as_posix()],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        env={**os.environ, "GIT_AUTHOR_NAME": "Gemini 4 Hydrogen", "GIT_AUTHOR_EMAIL": "noreply@google.com"},
    )
    saida_duo = res_duo.stdout + res_duo.stderr
    assert res_duo.returncode == 0, saida_duo
    assert "AVISO" not in saida_duo, saida_duo
    assert "Co-authored-by: Gemini 4 Carbon <noreply@google.com>" in msg_duo.read_text(encoding="utf-8")


def test_gemini_4_helium_solo_e_duo_orquestrador_passam_sem_avisos(tmp_path: Path) -> None:
    git = shutil.which("git")
    assert git is not None
    assert SH is not None
    repo = tmp_path / "repo_helium"
    repo.mkdir()

    def _git(*args: str) -> str:
        return subprocess.run(
            [git, *args],
            cwd=repo,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=True,
        ).stdout.strip()

    _git("init", "-q")
    _git("config", "user.name", "Gemini 4 Helium")
    _git("config", "user.email", "noreply@google.com")
    data_dir = repo / "data"
    data_dir.mkdir()
    (data_dir / "agent_identities.json").write_text(CATALOGO.read_text(encoding="utf-8"), encoding="utf-8")
    _git("add", ".")
    tree = _git("write-tree")

    # 1) Modo solo permitido
    msg_solo = repo / "COMMIT_SOLO"
    msg_solo.write_text(
        "feat(ops): fastopps helium solo\n\n"
        "Assinatura: Gemini 4 Helium [Tier 1] -- modelo=gemini-4-helium condutor=antigravity "
        f"ts=2026-12-20T09:40:00-03:00 sha={tree} supervisao=assistida sessao=sess-he-solo\n",
        encoding="utf-8",
    )
    res_solo = subprocess.run(
        [SH, HOOK.as_posix(), msg_solo.as_posix()],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        env={**os.environ, "GIT_AUTHOR_NAME": "Gemini 4 Helium", "GIT_AUTHOR_EMAIL": "noreply@google.com"},
    )
    saida_solo = res_solo.stdout + res_solo.stderr
    assert res_solo.returncode == 0, saida_solo
    assert "AVISO" not in saida_solo, saida_solo

    # 2) Modo duo como Executor sob Neon
    msg_duo = repo / "COMMIT_DUO"
    msg_duo.write_text(
        "feat(ops): duo orchestrator neon + helium\n\n"
        "Assinatura: Gemini 4 Helium [Tier 1] -- modelo=gemini-4-helium condutor=antigravity "
        f"ts=2026-12-20T09:41:00-03:00 sha={tree} supervisao=assistida sessao=sess-he-duo\n\n"
        "Co-authored-by: Gemini 4 Neon <noreply@google.com>\n",
        encoding="utf-8",
    )
    res_duo = subprocess.run(
        [SH, HOOK.as_posix(), msg_duo.as_posix()],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
        env={**os.environ, "GIT_AUTHOR_NAME": "Gemini 4 Helium", "GIT_AUTHOR_EMAIL": "noreply@google.com"},
    )
    saida_duo = res_duo.stdout + res_duo.stderr
    assert res_duo.returncode == 0, saida_duo
    assert "AVISO" not in saida_duo, saida_duo
