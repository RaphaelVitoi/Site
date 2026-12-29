"""Guards do caminho de menos demora -- scripts/ops/suite_verde.py.

O risco de um cache de verificacao nao e ser lento: e servir um VERDE VENCIDO.
Cada teste aqui corresponde a uma forma concreta de isso acontecer, e as tres
primeiras foram achadas escrevendo o proprio script em 2026-09-12.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import subprocess  # noqa: S404
import sys
import time

import pytest

RAIZ = Path(__file__).resolve().parents[1]
ORIGEM = RAIZ / "scripts" / "ops" / "suite_verde.py"


def _modulo():
    spec = importlib.util.spec_from_file_location("suite_verde", ORIGEM)
    if spec is None or spec.loader is None:
        raise ImportError(f"Nao foi possivel carregar spec de {ORIGEM}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sv = _modulo()


def test_a_chave_e_a_arvore_de_conteudo_e_nao_o_commit(tmp_path):
    """O ganho inteiro depende disto, e o primeiro desenho errava.

    Chaveando por HEAD, medir antes de commitar nunca ajudaria o push: commitar
    muda o HEAD. Mas o commit apenas REGISTRA a arvore que ja estava no disco, e
    e essa arvore que a suite mediu.

    HERMETICO de proposito. A primeira versao deste teste media o repositorio
    real e reprovou por haver um arquivo nao rastreado no momento -- resultado
    que depende do estado de trabalho de quem roda nao e assercao, e flaky em
    guard de cache e pior que ausencia de guard.
    """

    def g(*args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=str(tmp_path), capture_output=True, text=True, check=False
        ).stdout.strip()

    g("init", "-q")
    g("config", "user.email", "t@t")
    g("config", "user.name", "t")
    (tmp_path / "a.txt").write_text("um", encoding="utf-8")
    g("add", "-A")
    g("commit", "-qm", "base")

    (tmp_path / "a.txt").write_text("dois", encoding="utf-8")
    g("add", "-A")

    stash = g("stash", "create")
    arvore_do_conteudo = g("rev-parse", f"{stash}^{{tree}}")
    arvore_do_indice = g("write-tree")
    assert arvore_do_conteudo
    assert arvore_do_indice
    assert arvore_do_conteudo == arvore_do_indice, (
        "a arvore do conteudo difere da que o commit teria; o cache nao sobreviveria ao commit"
    )

    g("commit", "-qm", "muda")
    assert g("rev-parse", "HEAD^{tree}") == arvore_do_conteudo, (
        "depois do commit a arvore mudou; a chave escolhida nao e estavel"
    )


def test_submodulo_sujo_nao_pode_passar_por_arvore_limpa(monkeypatch):
    """`ignore = dirty` esconde fonte modificada dentro dos oito submodulos.

    A suite LE o estado deles em tests/test_patches_skills.py. Se a checagem
    usasse o `git status` padrao, o cache diria verde sobre uma arvore que mudou
    onde ele nao olhou -- a classe de defeito que esta base passou 2026-09-12
    consertando.
    """
    monkeypatch.setattr(sv, "_git", lambda *a: " M skills/gemini-supermemory/src/x.js\n" if a[0] == "status" else "")
    pode, porque = sv.cacheavel()
    assert pode is False
    assert "submodulo" in porque


def test_submodulo_eigen_sujo_nao_pode_passar_por_arvore_limpa(monkeypatch):
    """Submodulo fora de skills/ (core/vendor/eigen) tambem deve bloquear o cache."""
    for linha in (" M core/vendor/eigen\n", " M core/vendor/eigen/Eigen/Core\n"):
        monkeypatch.setattr(sv, "_git", lambda *a, _l=linha: _l if a[0] == "status" else "")
        pode, porque = sv.cacheavel()
        assert pode is False
        assert "submodulo" in porque


def test_gitlink_staged_limpo_continua_cacheavel(monkeypatch):
    """Bump ou remocao limpa de gitlink (coluna 2 vazia) e representada na arvore staged."""
    monkeypatch.setattr(
        sv,
        "_git",
        lambda *a: "M  skills/gemini-cli-security\nD  skills/exa-mcp-server\n" if a[0] == "status" else "",
    )
    pode, porque = sv.cacheavel()
    assert pode is True
    assert porque == ""


def test_a_checagem_enxerga_dentro_do_submodulo():
    """Nao basta o comportamento certo hoje: a flag tem de estar la.

    Sem `--ignore-submodules=none` o defeito acima volta em silencio, e ele nao
    produz falha -- produz verde.
    """
    fonte = ORIGEM.read_text(encoding="utf-8")
    assert "--ignore-submodules=none" in fonte


def test_nao_rastreado_torna_o_estado_nao_cacheavel(monkeypatch):
    """`git stash create` nao representa arquivo nao rastreado.

    Um `.py` novo em tests/ muda o resultado da suite e nao entra na arvore; usar
    essa arvore como chave seria afirmar sobre um estado que ela nao descreve.
    """
    monkeypatch.setattr(sv, "_git", lambda *a: "tests/test_novo.py\n" if a[0] == "ls-files" else "")
    pode, porque = sv.cacheavel()
    assert pode is False
    assert "nao rastreado" in porque


def test_marcador_de_contrato_antigo_nao_vale(monkeypatch, tmp_path):
    """Mudar o significado do marcador sem mudar a versao serviria verde vencido."""
    marcador = tmp_path / "marca"
    marcador.write_text(json.dumps({"contrato": 0, "arvore": "deadbeef"}), encoding="utf-8")
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "deadbeef")
    vale, porque = sv.cache_valido()
    assert vale is False
    assert "contrato" in porque


def test_conteudo_diferente_invalida(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "aaaa"}), encoding="utf-8")
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "bbbb")
    vale, porque = sv.cache_valido()
    assert vale is False
    assert "conteudo mudou" in porque


def test_conteudo_igual_vale(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "cafe", "em": "2026-09-12T18:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "cafe")
    vale, porque = sv.cache_valido()
    assert vale is True
    assert "ja medido verde" in porque


def test_suite_reprovada_apaga_o_marcador(monkeypatch, tmp_path):
    """Verde vencido e pior que nenhum verde: ele descreve outro estado."""
    marcador = tmp_path / "marca"
    marcador.write_text(json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "cafe"}), encoding="utf-8")
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv.psutil, "virtual_memory", lambda: type("Memoria", (), {"available": 14 * 1024**3})())
    monkeypatch.setattr(sv.subprocess, "run", lambda *a, **k: subprocess.CompletedProcess(a, 1))
    assert sv.rodar_suite([]) == 1
    assert not marcador.exists(), "a reprovacao deixou o marcador anterior no lugar"


def _comando_da_suite(monkeypatch, tmp_path, extra: list[str], tem_xdist: bool) -> list[str]:
    visto: list[list[str]] = []
    monkeypatch.setattr(sv, "MARCADOR", tmp_path / "marca")
    monkeypatch.setattr(sv, "_tem_xdist", lambda: tem_xdist)
    monkeypatch.setattr(sv.psutil, "virtual_memory", lambda: type("Memoria", (), {"available": 14 * 1024**3})())
    monkeypatch.setattr(sv.subprocess, "run", lambda cmd, **k: visto.append(cmd) or subprocess.CompletedProcess(cmd, 1))
    sv.rodar_suite(extra)
    return visto[0]


def test_suite_limita_workers_pela_memoria_quando_ha_xdist(monkeypatch, tmp_path):
    monkeypatch.delenv("SOTA_SUITE_WORKERS", raising=False)
    monkeypatch.setattr(sv.psutil, "virtual_memory", lambda: type("Memoria", (), {"available": 14 * 1024**3})())
    monkeypatch.setattr(sv.os, "cpu_count", lambda: 8)
    cmd = _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=True)
    assert cmd[cmd.index("-n") + 1] == "4", cmd


def test_suite_sem_xdist_roda_em_serie(monkeypatch, tmp_path):
    """Clone sem o extra dev nao pode quebrar por flag desconhecida."""
    assert "-n" not in _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=False)


@pytest.mark.parametrize("extra", [["-n", "0"], ["-n4"], ["-p", "no:xdist"]])
def test_escolha_explicita_de_quem_chama_vence(monkeypatch, tmp_path, extra):
    cmd = _comando_da_suite(monkeypatch, tmp_path, extra, tem_xdist=True)
    assert "auto" not in cmd, cmd


def test_pre_push_nao_imprime_uma_linha_por_teste(monkeypatch, tmp_path):
    """log_cli ligado levou a saida do push a 235 KB, ~70 mil tokens, para dizer que passou."""
    cmd = _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=True)
    assert cmd[cmd.index("-o") + 1] == "log_cli=false", cmd


def test_quem_chama_pode_religar_o_log(monkeypatch, tmp_path):
    cmd = _comando_da_suite(monkeypatch, tmp_path, ["-o", "log_cli=true"], tem_xdist=True)
    assert "log_cli=false" not in cmd, cmd


@pytest.mark.parametrize("acao", ["check", "ensure", "run", "targeted", "invalidate"])
def test_as_quatro_acoes_estao_documentadas_no_cabecalho(acao):
    """Horizontalidade: outro condutor tem de achar o caminho lendo o arquivo."""
    fonte = ORIGEM.read_text(encoding="utf-8")
    assert acao in fonte


def test_rodar_suite_omite_tabela_cov_por_padrao_e_aceita_override(monkeypatch, tmp_path):
    cmd_padrao = _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=True)
    assert "--cov-report=" in cmd_padrao
    cmd_override = _comando_da_suite(monkeypatch, tmp_path, ["--cov-report=term"], tem_xdist=True)
    assert "--cov-report=" not in cmd_override
    assert "--cov-report=term" in cmd_override


def test_artefato_cwv_nao_rastreado_nao_quebra_cache(monkeypatch):
    monkeypatch.setattr(
        sv, "_git", lambda *a: "reports/cwv/cwv_report_20261124_102114.md\n" if a[0] == "ls-files" else ""
    )
    pode, _ = sv.cacheavel()
    assert pode is True


def test_pre_commit_usa_ordem_fail_fast_com_record_gate_antes_da_suite():
    pre_commit = (RAIZ / ".husky" / "pre-commit").read_text(encoding="utf-8")
    idx_anchor = pre_commit.index("record_anchor_gate.ps1")
    idx_record = pre_commit.index("record_gate.py")
    idx_audit = pre_commit.index("npm run sota:audit")
    idx_suite = pre_commit.index("scripts/ops/suite_verde.py")
    assert idx_anchor < idx_record < idx_audit < idx_suite


def test_targeted_roda_apenas_corpus_quando_so_doc_mudou(monkeypatch):
    executado: list[list[str]] = []
    monkeypatch.setattr(sv, "_arquivos_alterados_locais", lambda: ["reports/REGISTRO-teste.md"])
    monkeypatch.setattr(
        sv.subprocess, "run", lambda cmd, **k: executado.append(cmd) or subprocess.CompletedProcess(cmd, 0)
    )
    assert sv.main(["targeted"]) == 0
    assert len(executado) == 1
    assert "test_o_corpus_prescritivo_nao_tem_referencia_morta" in " ".join(executado[0])


def test_o_hook_de_pre_push_usa_o_mesmo_comando():
    """Pre-push essencial: valida apenas o selo gravado pelo pre-commit sem reexecutar pytest."""
    hook = (RAIZ / ".husky" / "pre-push").read_text(encoding="utf-8")
    assert "scripts/ops/suite_verde.py check-head" in hook
    assert "-m pytest" not in hook, "o hook voltou a chamar pytest direto"


def test_check_head_valida_selo_do_pre_commit_mesmo_com_wip_local(monkeypatch, tmp_path):
    """Arquivos locais nao rastreados (WIP) nao podem invalidar o push de um HEAD ja selado verde."""
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "headtree1234", "em": "2026-12-02T05:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "_git", lambda *a: "headtree1234\n" if a == ("rev-parse", "HEAD^{tree}") else "")
    monkeypatch.setattr(sv, "cacheavel", lambda: (False, "wip local nao rastreado"))

    assert sv.main(["check-head"]) == 0


def test_check_head_bloqueia_quando_head_nao_foi_validado(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "antiga1111", "em": "2026-12-02T05:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "_git", lambda *a: "nova2222\n" if a == ("rev-parse", "HEAD^{tree}") else "")
    monkeypatch.setattr(sv, "arquivos_modificados_entre_arvores", lambda a, b: ["scripts/ops/suite_verde.py"])

    assert sv.main(["check-head"]) == 1


def test_o_hook_de_pre_commit_exporta_quatro_workers():
    pre_commit = (RAIZ / ".husky" / "pre-commit").read_text(encoding="utf-8")
    assert 'SOTA_SUITE_WORKERS="${SOTA_SUITE_WORKERS:-4}"' in pre_commit
    assert "scripts/ops/suite_verde.py" in pre_commit


def test_variavel_de_ambiente_sota_suite_workers_define_paralelismo(monkeypatch, tmp_path):
    monkeypatch.setenv("SOTA_SUITE_WORKERS", "6")
    cmd = _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=True)
    assert cmd[cmd.index("-n") + 1] == "6", cmd


def test_main_define_sota_suite_workers_como_quatro_por_padrao(monkeypatch):
    monkeypatch.delenv("SOTA_SUITE_WORKERS", raising=False)
    monkeypatch.setattr(sv, "_executar_garantia_suite", lambda *a, **k: 0)
    sv.main([])
    import os

    assert os.environ.get("SOTA_SUITE_WORKERS") == "4"


def test_apenas_documentacao_modificada_preserva_cache(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "aaaa", "em": "2026-09-23T22:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "bbbb")
    monkeypatch.setattr(
        sv,
        "arquivos_modificados_entre_arvores",
        lambda a, b: ["reports/HANDOFF-teste.md", "docs/manual.md"],
    )
    vale, porque = sv.cache_valido()
    assert vale is True
    assert "preserva codigo verde" in porque


def test_artefato_estatico_fontawesome_preserva_cache(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "aaaa", "em": "2026-12-04T00:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "bbbb")
    monkeypatch.setattr(
        sv,
        "arquivos_modificados_entre_arvores",
        lambda a, b: [
            "frontend/src/styles/fontawesome/fa-solid-900.woff2",
            "frontend/src/styles/fontawesome/fontawesome-subset.css",
            "frontend/src/styles/fontawesome/manifest.json",
            "reports/REGISTRO-teste.md",
        ],
    )
    vale, porque = sv.cache_valido()
    assert vale is True
    assert "preserva codigo verde" in porque


def test_modificacao_de_codigo_invalida_cache(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "aaaa", "em": "2026-09-23T22:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "bbbb")
    monkeypatch.setattr(
        sv,
        "arquivos_modificados_entre_arvores",
        lambda a, b: ["engine/perspectiva.py", "reports/HANDOFF-teste.md"],
    )
    vale, porque = sv.cache_valido()
    assert vale is False
    assert "conteudo mudou" in porque


def test_watchdog_retorna_zero_em_execucao_normal():
    rc = sv._executar_pytest_com_watchdog(
        [sys.executable, "-c", "print('ok')"],
        str(RAIZ),
        stall_seconds=5.0,
        hard_stall_seconds=10.0,
        poll_seconds=0.05,
    )
    assert rc == 0


def test_watchdog_aborta_por_freeze_com_cpu_ociosa():
    t0 = time.monotonic()
    rc = sv._executar_pytest_com_watchdog(
        [sys.executable, "-c", "import time; time.sleep(30)"],
        str(RAIZ),
        stall_seconds=0.4,
        hard_stall_seconds=5.0,
        poll_seconds=0.05,
    )
    assert rc == 124
    assert time.monotonic() - t0 < 5.0


def test_watchdog_aborta_imediatamente_em_node_down():
    t0 = time.monotonic()
    rc = sv._executar_pytest_com_watchdog(
        [
            sys.executable,
            "-c",
            "import time; print('[gw0] node down: Not properly terminated', flush=True); time.sleep(30)",
        ],
        str(RAIZ),
        stall_seconds=10.0,
        hard_stall_seconds=20.0,
        poll_seconds=0.05,
    )
    assert rc == 125
    assert time.monotonic() - t0 < 5.0


def test_stall_seconds_zero_usa_subprocess_run(monkeypatch, tmp_path):
    monkeypatch.setenv("SOTA_SUITE_STALL_SECONDS", "0")
    cmd = _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=True)
    assert "pytest" in cmd


def test_watchdog_reseta_silencio_com_pontos_sem_quebra_de_linha():
    script = "import time, sys\nfor _ in range(6):\n    sys.stdout.write('.')\n    sys.stdout.flush()\n    time.sleep(0.05)\n"
    rc = sv._executar_pytest_com_watchdog(
        [sys.executable, "-u", "-c", script],
        str(RAIZ),
        stall_seconds=1.0,
        hard_stall_seconds=5.0,
        poll_seconds=0.05,
    )
    assert rc == 0


def test_rodar_suite_usa_loadfile_para_preservar_fixtures_e_evitar_crash_nativo(monkeypatch, tmp_path):
    cmd = _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=True)
    assert cmd[cmd.index("--dist") + 1] == "loadfile"


def test_bucket_core_trava_e_reaproveita_cache_na_mesma_arvore(monkeypatch, tmp_path):
    chamadas: list[list[str]] = []
    monkeypatch.setattr(sv, "MARCADOR_BUCKETS", tmp_path / "buckets.json")
    monkeypatch.setattr(sv, "ARQUIVO_TRAVA", tmp_path / "suite.lock")
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "deadbeef1234")
    monkeypatch.setattr(sv, "_git", lambda *a: "headsha\n")
    monkeypatch.setattr(sv.psutil, "virtual_memory", lambda: type("Memoria", (), {"available": 14 * 1024**3})())
    monkeypatch.setattr(
        sv.subprocess,
        "run",
        lambda cmd, **k: chamadas.append(cmd) or subprocess.CompletedProcess(cmd, 0),
    )

    assert sv.main(["lock-core"]) == 0
    assert len(chamadas) == 1
    assert any(a.startswith("--ignore=") for a in chamadas[0])
    assert "--no-cov" in chamadas[0]

    assert sv.main(["lock-core"]) == 0
    assert len(chamadas) == 1, "mesma arvore deveria reaproveitar o bucket travado"


def test_bucket_invalida_quando_codigo_muda(monkeypatch, tmp_path):
    marcador_b = tmp_path / "buckets.json"
    marcador_b.write_text(
        json.dumps(
            {
                "contrato": sv.VERSAO_DO_CONTRATO,
                "buckets": {"core": {"arvore": "aaaa1111", "em": "2026-12-02T04:00:00-03:00"}},
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR_BUCKETS", marcador_b)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "bbbb2222")
    monkeypatch.setattr(sv, "arquivos_modificados_entre_arvores", lambda a, b: ["scripts/ops/record_gate.py"])

    vale, motivo = sv.bucket_cache_valido("core")
    assert vale is False
    assert "conteudo mudou" in motivo


def test_outliers_reporta_core_travado_e_isola_arquivos_pesados(monkeypatch, tmp_path, capsys):
    chamadas: list[list[str]] = []
    marcador_b = tmp_path / "buckets.json"
    marcador_b.write_text(
        json.dumps(
            {
                "contrato": sv.VERSAO_DO_CONTRATO,
                "buckets": {"core": {"arvore": "cafebabe", "em": "2026-12-02T04:00:00-03:00"}},
            }
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR_BUCKETS", marcador_b)
    monkeypatch.setattr(sv, "ARQUIVO_TRAVA", tmp_path / "suite.lock")
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "cafebabe")
    monkeypatch.setattr(sv, "_git", lambda *a: "headsha\n")
    monkeypatch.setattr(sv.psutil, "virtual_memory", lambda: type("Memoria", (), {"available": 14 * 1024**3})())
    monkeypatch.setattr(
        sv.subprocess,
        "run",
        lambda cmd, **k: chamadas.append(cmd) or subprocess.CompletedProcess(cmd, 0),
    )

    assert sv.main(["outliers"]) == 0
    saida = capsys.readouterr().out
    assert "nucleo (~95%) ja travado verde" in saida
    assert len(chamadas) == 1
    assert "--durations=20" in chamadas[0]
    assert "tests/test_record_index.py" in chamadas[0]


def test_invalidate_remove_marcador_e_buckets(monkeypatch, tmp_path):
    m = tmp_path / "marca"
    mb = tmp_path / "buckets.json"
    m.write_text("{}", encoding="utf-8")
    mb.write_text("{}", encoding="utf-8")
    monkeypatch.setattr(sv, "MARCADOR", m)
    monkeypatch.setattr(sv, "MARCADOR_BUCKETS", mb)

    assert sv.main(["invalidate"]) == 0
    assert not m.exists()
    assert not mb.exists()


def _venv_fake(tmp_path):
    cand = tmp_path / ".venv" / "Scripts" / "python.exe"
    cand.parent.mkdir(parents=True)
    cand.touch()
    return cand


def test_guarda_aceita_a_venv_do_site(tmp_path):
    cand = _venv_fake(tmp_path)
    assert sv.erro_interpretador(str(cand), tmp_path) is None


def test_guarda_nomeia_atual_vs_esperado(tmp_path):
    _venv_fake(tmp_path)
    outro = tmp_path / "outra" / "python.exe"
    erro = sv.erro_interpretador(str(outro), tmp_path)
    assert erro is not None
    assert "interpretador errado" in erro
    assert "outra" in erro
    assert ".venv" in erro


def test_guarda_sem_venv_nao_bloqueia(tmp_path):
    # Clone/CI sem ambiente pinado: nada a guardar, nunca bloqueia.
    assert sv.erro_interpretador(str(tmp_path / "python.exe"), tmp_path) is None


def test_main_recusa_interpretador_errado(monkeypatch, tmp_path, capsys):
    _venv_fake(tmp_path)
    monkeypatch.setattr(sv, "RAIZ", tmp_path)
    monkeypatch.setattr(sv.sys, "executable", str(tmp_path / "outra" / "python.exe"))
    assert sv.main(["ensure"]) == 2
    assert "interpretador errado" in capsys.readouterr().err


def test_rodar_suite_exclui_suite_amarela_por_padrao_e_respeita_override(monkeypatch, tmp_path):
    cmd = _comando_da_suite(monkeypatch, tmp_path, [], tem_xdist=True)
    m_vals = [cmd[i + 1] for i, a in enumerate(cmd) if a == "-m"]
    assert "not suite_amarela" in m_vals

    cmd_override = _comando_da_suite(monkeypatch, tmp_path, ["-m", "pmev"], tem_xdist=True)
    assert "not suite_amarela" not in cmd_override


def test_suite_amarela_roda_em_serie_e_preserva_selo_verde_se_falhar(monkeypatch, tmp_path):
    chamadas: list[list[str]] = []
    marcador_verde = tmp_path / "sota-suite-verde"
    marcador_verde.write_text('{"contrato":"1"}', encoding="utf-8")
    marcador_buckets = tmp_path / "buckets.json"

    monkeypatch.setattr(sv, "MARCADOR", marcador_verde)
    monkeypatch.setattr(sv, "MARCADOR_BUCKETS", marcador_buckets)
    monkeypatch.setattr(sv, "ARQUIVO_TRAVA", tmp_path / "suite.lock")
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "cafe1234")
    monkeypatch.setattr(sv, "_git", lambda *a: "headsha\n")
    monkeypatch.setattr(
        sv.subprocess,
        "run",
        lambda cmd, **k: chamadas.append(cmd) or subprocess.CompletedProcess(cmd, 1),
    )

    assert sv.main(["amarela"]) == 1
    assert marcador_verde.exists(), "falha na suite amarela nao pode invalidar o selo verde"
    assert "-p" in chamadas[0]
    assert sv._NO_XDIST in chamadas[0]
    assert "--no-cov" in chamadas[0]
    assert "-m" in chamadas[0]
    m_vals = [chamadas[0][i + 1] for i, a in enumerate(chamadas[0]) if a == "-m"]
    assert "suite_amarela" in m_vals


def test_pre_push_executa_suite_amarela_apos_check_head():
    hook = (RAIZ / ".husky" / "pre-push").read_text(encoding="utf-8")
    assert hook.index("scripts/ops/suite_verde.py check-head") < hook.index("scripts/ops/suite_verde.py amarela")


def test_hooks_pre_commit_e_pre_push_isolam_uv_project_environment():
    guarda = "unset UV_PROJECT_ENVIRONMENT VIRTUAL_ENV"
    for nome in ("pre-commit", "pre-push"):
        hook = (RAIZ / ".husky" / nome).read_text(encoding="utf-8")
        assert guarda in hook, f"{nome} precisa isolar UV_PROJECT_ENVIRONMENT/VIRTUAL_ENV"
        assert hook.index(guarda) < hook.index("uv run"), f"{nome} precisa executar unset antes de uv run"


def test_failover_workers_cascata_4_3_2_1_em_crash(monkeypatch):
    chamadas: list[list[str]] = []
    respostas = iter([125, 125, 125, 0])

    def _fake_exec(cmd: list[str]) -> int:
        chamadas.append(list(cmd))
        return next(respostas)

    monkeypatch.setattr(sv, "_executar_comando_pytest", _fake_exec)
    cmd_inicial = ["python", "-m", "pytest", "-q", "-n", "4", "--dist", "loadfile"]
    assert sv._executar_com_failover_workers(cmd_inicial) == 0
    assert len(chamadas) == 4
    assert chamadas[0][chamadas[0].index("-n") + 1] == "4"
    assert chamadas[1][chamadas[1].index("-n") + 1] == "3"
    assert chamadas[2][chamadas[2].index("-n") + 1] == "2"
    assert "-n" not in chamadas[3]
    assert "--dist" not in chamadas[3]
    assert "no:xdist" in chamadas[3]


@pytest.mark.parametrize("rc", [1, 124])
def test_failover_workers_nao_dispara_sem_crash(monkeypatch, rc):
    chamadas: list[list[str]] = []
    monkeypatch.setattr(sv, "_executar_comando_pytest", lambda cmd: chamadas.append(list(cmd)) or rc)
    cmd_inicial = ["python", "-m", "pytest", "-q", "-n", "4", "--dist", "loadfile"]
    assert sv._executar_com_failover_workers(cmd_inicial) == rc
    assert len(chamadas) == 1


def test_nao_rastreados_isenta_ritual_diario_e_cwv(monkeypatch):
    saida = "\n".join(
        [
            "reports/cwv/cwv_report_20261221.md",
            "reports/agent-calibration/daily/ritual-2330-2026-12-21.jsonl",
            "reports/agent-calibration/daily/ritual-2330-2026-12-21.md",
            "reports/agent-calibration/daily/2026-12-21.json",
            "reports/agent-calibration/daily/2026-12-21.md",
            "tests/test_novo.py",
        ]
    )
    monkeypatch.setattr(sv, "_git", lambda *a: saida if a[0] == "ls-files" else "")
    assert sv.nao_rastreados() == ["tests/test_novo.py"]


def test_acao_check_head_sugere_venv_do_site(monkeypatch, capsys):
    monkeypatch.setattr(sv, "cache_valido_para_head", lambda: (False, "sem marcador"))
    assert sv._acao_check_head() == 1
    err = capsys.readouterr().err
    assert ".venv/Scripts/python.exe scripts/ops/suite_verde.py ensure" in err
    assert "uv run --no-sync python scripts/ops/suite_verde.py ensure" not in err


def test_calibracao_diaria_json_e_ritual_preservam_cache(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "aaaa", "em": "2026-12-29T15:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "bbbb")
    monkeypatch.setattr(
        sv,
        "arquivos_modificados_entre_arvores",
        lambda a, b: [
            "reports/agent-calibration/daily/2026-12-28.json",
            "reports/agent-calibration/daily/2026-12-28.md",
            "reports/agent-calibration/daily/ritual-2330-2026-12-28.jsonl",
            "reports/cwv/cwv_report_20261229.json",
        ],
    )
    vale, porque = sv.cache_valido()
    assert vale is True
    assert "preserva codigo verde" in porque

    monkeypatch.setattr(
        sv,
        "arquivos_modificados_entre_arvores",
        lambda a, b: ["reports/agent-calibration/daily/2026-12-28.json", "data/agent_identities.json"],
    )
    vale_data, _ = sv.cache_valido()
    assert vale_data is False


def test_pre_commit_isenta_relatorios_diarios_json_do_sota_audit():
    pre_commit = (RAIZ / ".husky" / "pre-commit").read_text(encoding="utf-8")
    assert "reports/agent-calibration/daily/*.json" in pre_commit
    assert "reports/agent-calibration/daily/*.jsonl" in pre_commit
    assert "reports/cwv/*.json" in pre_commit
    assert "Test-AgentCalibrationLedger.ps1" in pre_commit


def test_feedback_ledger_append_only_preserva_cache_fail_closed(monkeypatch, tmp_path):
    marcador = tmp_path / "marca"
    marcador.write_text(
        json.dumps({"contrato": sv.VERSAO_DO_CONTRATO, "arvore": "aaaa", "em": "2026-12-29T16:00:00-03:00"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(sv, "MARCADOR", marcador)
    monkeypatch.setattr(sv, "cacheavel", lambda: (True, ""))
    monkeypatch.setattr(sv, "arvore_de_conteudo", lambda: "bbbb")
    monkeypatch.setattr(
        sv,
        "arquivos_modificados_entre_arvores",
        lambda a, b: ["reports/agent-calibration/feedback-ledger.jsonl"],
    )

    # 1. Append-only + cadeia valida -> preserva cache
    blobs = {
        "aaaa:reports/agent-calibration/feedback-ledger.jsonl": b'{"seq":1}\n',
        "bbbb:reports/agent-calibration/feedback-ledger.jsonl": b'{"seq":1}\n{"seq":2}\n',
    }
    monkeypatch.setattr(sv, "_git_blob_bytes", lambda rp: blobs.get(rp))
    monkeypatch.setattr(sv, "_verificar_cadeia_ledger", lambda: True)
    vale, porque = sv.cache_valido()
    assert vale is True
    assert "preserva codigo verde" in porque

    # 2. Linha alterada (nao append-only) -> invalida cache (fail-closed)
    blobs_editado = {
        "aaaa:reports/agent-calibration/feedback-ledger.jsonl": b'{"seq":1}\n',
        "bbbb:reports/agent-calibration/feedback-ledger.jsonl": b'{"seq":9}\n{"seq":2}\n',
    }
    monkeypatch.setattr(sv, "_git_blob_bytes", lambda rp: blobs_editado.get(rp))
    vale_editado, _ = sv.cache_valido()
    assert vale_editado is False

    # 3. Append-only porem cadeia SHA-256 invalida -> invalida cache (fail-closed)
    monkeypatch.setattr(sv, "_git_blob_bytes", lambda rp: blobs.get(rp))
    monkeypatch.setattr(sv, "_verificar_cadeia_ledger", lambda: False)
    vale_quebrado, _ = sv.cache_valido()
    assert vale_quebrado is False
