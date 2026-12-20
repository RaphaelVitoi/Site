"""Provenance enforcement uses temporary chains, never production evidence."""

import json
from pathlib import Path
import shutil
import subprocess  # noqa: S404

import pytest

from llm.model_registry import MODEL_REGISTRY, MODELOS_RETIRADOS
from tests.test_calibracao_fechamento_do_ciclo import _avaliar, _calibrar, _ledger, _tres_sessoes

ROOT = Path(__file__).resolve().parents[1]
OPS = ROOT / "scripts" / "ops"
pytestmark = pytest.mark.skipif(shutil.which("pwsh") is None, reason="pwsh required")


def write_feedback(path, **overrides):
    fields = {
        "Score": "8.5",
        "Feedback": "fixture",
        "SessionId": "fixture-session",
        "ConductorModel": "gpt-5.6-terra",
        "ConductorVehicle": "codex",
        "SupervisionMode": "assistida",
        "Scope": "handoff",
        "LedgerPath": str(path),
    }
    fields.update(overrides)
    args = ["pwsh", "-NoProfile", "-NonInteractive", "-File", str(OPS / "Register-AgentCalibrationFeedback.ps1")]
    for key, value in fields.items():
        if value is not None:
            args.extend([f"-{key}", value])
    # `encoding` e `errors` explicitos, pelo mesmo motivo ja documentado em
    # tests/test_cwv_gate_truthfulness.py e no registro de 2026-09-10 sobre o
    # encoding que matava a thread leitora. Sem eles, `text=True` decodifica a
    # saida do pwsh com a codificacao do console -- e a mensagem de erro em
    # portugues traz bytes que nao sao UTF-8 validos. A thread `_readerthread`
    # do subprocess levanta UnicodeDecodeError, o pytest converte isso em
    # PytestUnhandledThreadExceptionWarning, e a suite passa a carregar um
    # warning que nao tem nada a ver com o que ela afere. Medido em 2026-09-12.
    return subprocess.run(args, capture_output=True, text=True, check=False, encoding="utf-8", errors="replace")


@pytest.mark.parametrize("field", ["ConductorModel", "ConductorVehicle", "SupervisionMode", "SessionId"])
@pytest.mark.parametrize("value", [None, " "])
def test_missing_provenance_rejected_before_writing(tmp_path, field, value):
    ledger = tmp_path / "feedback-ledger.jsonl"
    result = write_feedback(ledger, **{field: value})
    assert result.returncode != 0
    assert not ledger.exists()


@pytest.mark.parametrize(
    ("model", "vehicle"),
    [
        ("gpt-5.6-terra", "codex"),
        ("gpt-6-luna", "codex"),
        ("gpt-6-sol", "codex"),
        ("claude-opus-5", "claude-code"),
        ("gemini-3.8-flash", "antigravity"),
    ],
)
def test_known_connectors_are_recorded_independently(tmp_path, model, vehicle):
    ledger = tmp_path / "feedback-ledger.jsonl"
    result = write_feedback(ledger, ConductorModel=model, ConductorVehicle=vehicle)
    assert result.returncode == 0, result.stderr
    row = json.loads(ledger.read_text(encoding="utf-8").splitlines()[-1])
    assert (row["conductor_model"], row["conductor_vehicle"], row["supervision_mode"]) == (model, vehicle, "assistida")


@pytest.mark.parametrize(
    "overrides",
    [
        {"ConductorVehicle": "Antigravity IDE"},
        {"ConductorVehicle": "antigravity"},
        {"ConductorModel": "GPT"},
        {"ConductorModel": "unknown-1"},
        {"Scope": "preludio"},
        {"Scope": "interludio"},
        {"Scope": "intrasessao-outlier"},
    ],
)
def test_unknown_mismatch_or_nonhandoff_rejected(tmp_path, overrides):
    assert write_feedback(tmp_path / "feedback-ledger.jsonl", **overrides).returncode != 0


@pytest.mark.parametrize("field", ["conductor_model", "conductor_vehicle", "supervision_mode"])
def test_incomplete_history_retained_but_not_gate_or_corroboration(tmp_path, field):
    ledger, outliers = tmp_path / "feedback-ledger.jsonl", tmp_path / "outlier-evidence-ledger.jsonl"
    feedback = _tres_sessoes("2026-09-12")
    feedback[0][field] = ""
    _ledger(ledger, feedback)
    _ledger(outliers, [])
    before = ledger.read_bytes()
    evidence = _avaliar(ledger, outliers, "2026-09-12")
    assert evidence["feedback_count_acumulado"] == 3
    assert evidence["sessoes_com_feedback_count"] == 2
    assert evidence["calibration_planning_permitted"] is False
    assert evidence["excluded_feedback_count"] == 1
    assert f"missing:{field}" in evidence["excluded_feedback"][0]["reasons"]
    result = _calibrar(ledger, ["evt-A", "evt-B"], extra=["-GateOverrideReason", "fixture override"])
    assert result.returncode != 0
    assert "inelegivel" in result.stderr
    assert ledger.read_bytes() == before


def test_append_only_correction_restores_effective_eligibility(tmp_path):
    ledger, outliers = tmp_path / "feedback-ledger.jsonl", tmp_path / "outlier-evidence-ledger.jsonl"
    feedback = _tres_sessoes("2026-09-12")
    feedback[0]["conductor_vehicle"] = ""
    _ledger(ledger, feedback)
    _ledger(outliers, [])
    original = ledger.read_bytes()
    result = subprocess.run(
        [
            "pwsh",
            "-NoProfile",
            "-File",
            str(OPS / "Record-AgentCalibrationCorrection.ps1"),
            "-LedgerPath",
            str(ledger),
            "-TargetEventId",
            "evt-A",
            "-Field",
            "conductor_vehicle",
            "-CorrectedValueJson",
            '"codex"',
            "-Reason",
            "Primary fixture authority",
            "-Authority",
            "fixture",
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert ledger.read_bytes().startswith(original)
    evidence = _avaliar(ledger, outliers, "2026-09-12")
    assert evidence["eligible_feedback_count"] == 3
    assert evidence["calibration_planning_permitted"] is True
    assert _calibrar(ledger, ["evt-A", "evt-B"]).returncode == 0


def _canonicos() -> list[str]:
    """Combina fonte de modelos de produto com a fonte canonica de condutores."""
    identities = json.loads((ROOT / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    vehicles = {
        "codex",
        "claude-code",
        "antigravity",
        "hermes-agent",
        "ollama",
        "llama-cpp",
        "devin-desktop",
        "devin-cloud",
    }
    conductors = {
        entry["modelo"]
        for entry in identities["canonicas"]
        # 'indeterminado' e ambiguo por natureza (Jules tier 2, Devin Cloud tier 1):
        # o veiculo declarado e que desempata, entao o modelo sozinho nao resolve
        # um veiculo unico — cobertura dedicada no teste de elegiveis abaixo.
        if entry.get("modelo") and entry.get("modelo") != "indeterminado" and entry.get("veiculo") in vehicles
    }
    return sorted(set(MODEL_REGISTRY) | set(MODELOS_RETIRADOS) | conductors)


# FAMILIA -> VEICULO. Antes esta tabela listava uma familia por condutor
# (`solar` -> hermes-agent) e o proprio teste reprovava quando um condutor
# novo entrava no catalogo sem linha nova aqui: `KeyError` em
# `stealth/space-bunny-alpha`, 2026-09-29. E a classe de defeito que este
# modulo existe para detectar -- duas fontes que dizem o mesmo e divergem.
#
# Agora a familia vem do proprio `modelo` canonico: e o prefixo do primeiro
# hifen, que e o mesmo criterio que `write_feedback` usa. A tabela guarda so
# as familias cujo prefixo nao identifica o veiculo, e o fallback consulta o
# catalogo antes de recusar.
_VEICULO_POR_FAMILIA = {
    "gpt": "codex",
    "chatgpt": "codex",
    "claude": "claude-code",
    "gemini": "antigravity",
    "solar": "hermes-agent",
    "swe": "devin-desktop",
}


def _veiculo_de(model: str) -> str:
    """Veiculo de um modelo canonico, sem lista paralela para manter."""
    familia = model.split("-")[0]
    if familia in _VEICULO_POR_FAMILIA:
        return _VEICULO_POR_FAMILIA[familia]
    # `space-bunny-alpha` nao casa com nenhuma familia da tabela: o veiculo
    # esta no proprio catalogo, e e de la que tem de vir.
    identities = json.loads((ROOT / "data" / "agent_identities.json").read_text(encoding="utf-8"))
    for entry in identities["canonicas"]:
        if entry.get("modelo") == model and entry.get("veiculo"):
            return entry["veiculo"]
    raise KeyError(model)


@pytest.mark.parametrize("model", _canonicos())
def test_todo_modelo_canonico_resolve_para_um_veiculo(tmp_path, model):
    """As duas camadas tem de concordar sobre o que EXISTE.

    A sintaxe diz a familia; o conjunto canonico diz a existencia. Um modelo que
    o registry conhece e a regex recusa e divergencia entre as duas, nao decisao:
    foi assim que `claude-fable-5-1` -- retirado, porem real -- saia como
    `unknown_or_nonexact` ate 2026-09-12.
    """
    ledger = tmp_path / "feedback-ledger.jsonl"
    vehicle = _veiculo_de(model)
    result = write_feedback(ledger, ConductorModel=model, ConductorVehicle=vehicle)
    if model == "claude-sonnet-5.5":
        assert result.returncode != 0
        assert "invalid:executor_requires_orchestrator" in result.stderr
        assert not ledger.exists()
        return
    assert result.returncode == 0, f"{model} -> {vehicle}: {result.stderr}"


@pytest.mark.parametrize("model", ["gpt-9.9-inexistente", "claude-opus-99", "gemini-9.9-flash"])
def test_sintaxe_valida_nao_prova_existencia(tmp_path, model):
    """Ate 2026-09-12 estes tres passavam: a validacao so olhava a forma do nome.

    Nenhum esta em MODEL_REGISTRY nem em MODELOS_RETIRADOS. Aceitar um modelo
    inexistente grava proveniencia que parece verificada e nao e.
    """
    ledger = tmp_path / "feedback-ledger.jsonl"
    vehicle = _veiculo_de(model)
    result = write_feedback(ledger, ConductorModel=model, ConductorVehicle=vehicle)
    assert result.returncode != 0
    assert not ledger.exists()


def test_campo_ausente_nao_e_reportado_tambem_como_invalido():
    """Ausente e ausente. Ate 2026-09-12 um campo vazio saia com os dois motivos.

    A duplicata nao mudava elegibilidade, mas inflava qualquer contagem agregada
    de motivos -- e contagem inflada e a materia-prima de conclusao errada.
    """
    script = (
        f". '{OPS / 'AgentCalibrationProvenance.ps1'}'; "
        "$r = [pscustomobject]@{session_id='';scope='';conductor_model='';"
        "conductor_vehicle='';supervision_mode=''}; "
        "(Get-AgentCalibrationProvenance -Record $r).reasons -join ','"
    )
    saida = subprocess.run(
        ["pwsh", "-NoProfile", "-NonInteractive", "-Command", script],
        capture_output=True,
        text=True,
        check=False,
    )
    assert saida.returncode == 0, saida.stderr
    motivos = [m for m in saida.stdout.strip().split(",") if m]
    assert motivos == sorted(set(motivos), key=motivos.index), f"motivo duplicado: {motivos}"
    assert "missing:supervision_mode" in motivos
    assert "invalid:supervision_mode" not in motivos


@pytest.mark.parametrize(
    "duo",
    [
        "orchestrator:gemini-4-neon+gemini-4-helium",
        "orchestrator:gemini-4-carbon+gemini-4-helium",
        "orchestrator:gemini-4-argon+gemini-4-helium",
        "orchestrator:gemini-4-argon+gemini-4-hydrogen",
        "orchestrator:gemini-4-carbon+gemini-4-hydrogen",
        "orchestrator:gemini-4-carbon+claude-sonnet-5.5",
        "orchestrator:gemini-4-neon+gemini-4-hydrogen",
        "orchestrator:claude-opus-5.5+gemini-4-hydrogen",
        "orchestrator:gemini-4-argon+claude-sonnet-5.5",
    ],
)
def test_orchestrator_duo_accepted_and_recorded_once(tmp_path: Path, duo: str) -> None:
    """Modo Orquestrador registra feedback unico para o duo planejador+executor."""
    ledger = tmp_path / "feedback-ledger.jsonl"
    result = write_feedback(ledger, ConductorModel=duo, ConductorVehicle="antigravity")
    assert result.returncode == 0, result.stderr
    rows = [json.loads(line) for line in ledger.read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == 2  # genesis + 1 feedback do duo
    assert rows[-1]["conductor_model"] == duo
    assert rows[-1]["conductor_vehicle"] == "antigravity"


@pytest.mark.parametrize(
    ("model", "vehicle"),
    [
        ("claude-opus-5.5", "antigravity"),
        ("claude-opus-5.5", "claude-code"),
        ("gemini-4-argon", "antigravity"),
        ("gemini-4-carbon", "antigravity"),
        ("gemini-4-helium", "antigravity"),
        ("swe-2-flash", "devin-desktop"),
        ("swe-1.7-slow", "devin-desktop"),
        ("swe-2-flash", "devin-cloud"),
        ("indeterminado", "devin-cloud"),
        ("gpt-6.0-luna", "codex"),
    ],
)
def test_antigravity_claude_devin_next_e_codex_solo_elegiveis(tmp_path: Path, model: str, vehicle: str) -> None:
    """Valida Carbon, Opus, Argon e outros condutores que podem operar em modo solo."""
    ledger = tmp_path / "feedback-ledger.jsonl"
    result = write_feedback(ledger, ConductorModel=model, ConductorVehicle=vehicle)
    assert result.returncode == 0, result.stderr


@pytest.mark.parametrize("vehicle", ["antigravity", "claude-code"])
def test_sonnet_solo_rejected_because_it_is_executor_only(tmp_path: Path, vehicle: str) -> None:
    ledger = tmp_path / "feedback-ledger.jsonl"
    result = write_feedback(ledger, ConductorModel="claude-sonnet-5.5", ConductorVehicle=vehicle)
    assert result.returncode != 0
    assert "invalid:executor_requires_orchestrator" in result.stderr
    assert not ledger.exists()


@pytest.mark.parametrize(
    ("duo", "vehicle"),
    [
        ("orchestrator:gemini-4-neon+unknown-1", "antigravity"),
        ("orchestrator:gemini-4-neon+gemini-4-neon", "antigravity"),
        ("orchestrator:gemini-4-neon+gemini-4-hydrogen", "codex"),
        ("orchestrator:claude-sonnet-5.5+gemini-4-hydrogen", "antigravity"),
        ("orchestrator:gemini-3.8-flash+gemini-4-hydrogen", "antigravity"),
    ],
)
def test_orchestrator_duo_invalido_rejeitado_sem_gravar(tmp_path: Path, duo: str, vehicle: str) -> None:
    """Duos invalidos, duplicados ou com conector divergente devem falhar fechados."""
    ledger = tmp_path / "feedback-ledger.jsonl"
    result = write_feedback(ledger, ConductorModel=duo, ConductorVehicle=vehicle)
    assert result.returncode != 0
    assert not ledger.exists()
