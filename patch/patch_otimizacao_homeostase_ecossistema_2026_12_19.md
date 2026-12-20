# Patch de Otimização Homeostática e Remediação de Gargalos — Ecossistema `Site` + `raiz-multiprojeto`

- **Data:** `2026-12-19`
- **Commits-base auditados (Target Lock):**
  - `RaphaelVitoi/Site` @ `c5db37ac1286e4ae2431b94a0213ec9cd39718bc`
  - `RaphaelVitoi/raiz-multiprojeto` @ `cd426949b3ea5d1b76dede870d4dee48e153c638`
- **Escopo (Target Lock estrito, anti-Boy Scout):** `9` arquivos modificados (`28` hunks `SEARCH/REPLACE` verificados com unicidade `1/1`) + `1` workflow greenfield de CI portátil na raiz.
- **Embasamento duplo:** (1) Auditoria termodinâmica de sistemas abertos longe do equilíbrio ($dS_{\text{int}}/dt = \dot{S}_i - \dot{S}_e$, convergência arquitetural `93,8%` vs. fechamento homeostático autônomo `43,8%`, déficit `−50,0 pp`); (2) literatura populada do projeto sobre memória auto-evolutiva, envenenamento persistente, admissibilidade rígida (HAC), memória virtual por páginas tipadas e roteamento de persona [1](https://openalex.org/W7130481838)[2](https://openalex.org/W7162044490)[3](https://doi.org/10.48550/arxiv.2509.03990)[4](https://openalex.org/W7155245598)[5](https://doi.org/10.1145/3805621.3807648)[6](https://openalex.org/W7140001632)[7](https://doi.org/10.7759/cureus.107548)[8](https://openalex.org/W7162893508).

---

## 1. Matriz de Rastreabilidade (Gargalo $\to$ Invariante Termodinâmico $\to$ Literatura $\to$ Delta)

| Prioridade | Alvo | Gargalo medido (`2026-12-19`) | Termodinâmica / Literatura | Delta aplicado |
| :--- | :--- | :--- | :--- | :--- |
| **P0** | `Site/scripts/ops/emit_digest.py` | CI **VERMELHO** em `c5db37ac12` (`1× I001`, `2× B904`), bloqueando `pytest` e `Security Headers & Architecture Quality Gate` | Restauração do fluxo negentrópico de verificação ($\dot{S}_e$) | Ordena `from pathlib import Path` (`force-sort-within-sections`) e encadeia `from exc` nos `2× raise SystemExit` |
| **P0** | `raiz-multiprojeto/CLAUDE.md` + `docs/CLAUDE_ANEXO_INVENTARIO.md` + `nucleo/limites_de_contexto.json` | `CLAUDE.md` a `19.593 / 20.000` chars CRLF (`98,0%`, margem `407` chars); memória de agentes em `Site/.claude/agent-memory/*/MEMORY.md` sem teto (`tinsel-alpha` em `82.723 B`) | Fronteira de contexto e páginas tipadas sob orçamento (ClawVM [5](https://doi.org/10.1145/3805621.3807648), Missing Memory Hierarchy [9](https://openalex.org/W7134993113)); decaimento e proveniência TCB (Zombie Agents [1](https://openalex.org/W7130481838), Du [10](https://openalex.org/W7134860486)) | Reloca narrativa de compilação de souls, lançadores `§2.3–§2.5` e escopos `§7` para `Anexo §6`: `19.593 -> 17.397` chars CRLF (`86,98%`, **−2.196 chars**, margem `2.603` chars); atualiza âncora exata `17397` e declara `politicas_externas.memoria_agentes_site` (`20.000` chars, alvo `55%`, rotação `75%`, `30d`, TCB) |
| **P1** | `Site/pyproject.toml` | Pacotes aposentados `agents` e `worker` em `5` seções enquanto `httpmesh` (`−61,4%` latência p95, `0` erros) ficava fora de `coverage`, `pyright`, `pytest` e `isort` | Remoção de entropia estrutural/lixo morto (*deleteriome* de configuração) | Substitui `"agents"` e `"worker"` por `"httpmesh"` em `pytest.pythonpath`, `coverage.run.source`, `ruff.lint.isort.known-first-party`, `pyright.include` e `pyright.extraPaths` |
| **P1** | `Site/.github/workflows/sota-ci.yml` | Solvers PMev (`highspy`, `clarabel`, `numba`, `scipy`) fora do CI por ausência do extra `pmev` no `uv sync` | Fechamento de ponto cego de validação numérica sem quebrar Python `3.15` | Adiciona step `Execute PMev Solvers Parity Gate (Python 3.12)` condicionado a `matrix.python-version == '3.12'` com `--extra pmev --extra monitoring` rodando `tests/test_solver_backends_parity.py` e `tests/test_pmev_engines_consumption.py` |
| **P1** | `Site/engine/fleuma_pulse.py` + `Site/tests/test_fleuma_pulse.py` | `0` pulsos autônomos `SUCESSO` via Phlegma/Nod; falhas de truncamento JSON em `cauter` (`1800` tokens / `20 s`) e `503` transitório com `max_key_tries=1` | Persona prompts inflacionam verbosidade e reduzem concisão (Xiao et al. [8](https://openalex.org/W7162893508)); roteamento com bypass sem persona (PRISM [6](https://openalex.org/W7140001632)) e resiliência a falhas de parsing/re-query live (Harada [7](https://doi.org/10.7759/cureus.107548)) | Eleva `NODE_CAPS_S["cauter"]` `20.0 -> 28.0 s`, `NODE_MAX_TOKENS["cauter"]` `1800 -> 3072`, `max_key_tries` `1 -> 2`; adiciona 1 retry compacto sem persona em `_node_cauter` quando `_extract_json` lança `PulseError` com `deadline - clock() > 4.0 s` + teste hermético de regressão |
| **P1/P2** | `Site/scripts/ops/autopoietic_daily_cycle.py` | Loop lento travado em `dry_run=True`; `orca_rl_ledger.jsonl` com `60/102` (`58,8%`) `actual_s=null`; `tinsel-alpha/MEMORY.md` em `82.723 B` sem portão TCB | Desacoplamento aquisição/implantação com Hard Admissibility Checks (MPR [3](https://doi.org/10.48550/arxiv.2509.03990)); defesa contra Zombie Agents [1](https://openalex.org/W7130481838), OEP [2](https://openalex.org/W7162044490) e degradação de segurança por acúmulo benigno [4](https://openalex.org/W7155245598) | Introduz `evaluate_admissibility_gates()` (testes verdes, `orca_rl_ledger` `valid >= 10` & `null_rate <= 0.20`, teto `20.000` chars em `MEMORY.md`, scanner TCB de injeção) e flag opt-in `--promote` que só libera `dry_run=False` quando `hac_passed=True` (padrão permanece `dry_run=True`) |
| **P1** | `Site/.gitignore` | `1,23 MiB` de bloat versionado em `.claude/` (`.cache/chroma_db` `586,5 KB`, `.ARQUIVE/` `367,6 KB`, `goldfish/` `335,6 KB`) por ausência de padrões (`.archive/` minúsculo não casa `.ARQUIVE/` no Linux/CI) | Bloqueio de re-infecção entrópica de caches binários | Adiciona `.claude/.ARQUIVE/`, `.claude/.cache/` e `.claude/goldfish/` + comando de desindexação `git rm -r --cached` |
| **P2** | `raiz-multiprojeto/.github/workflows/portable-governance-ci.yml` *(greenfield)* | `raiz-multiprojeto` sem CI remoto (validação existia apenas nos hooks locais Windows) | Exportação automatizada de entropia no remoto | Cria workflow Linux minimalista validando todos os JSONs de `nucleo/` e contratos portáteis de `tests/test_limites_de_contexto.py` |

---

## 2. Patches `SEARCH/REPLACE` — Repositório `RaphaelVitoi/Site`

### 2.1 `Site/scripts/ops/emit_digest.py` *(P0 — destrava CI)*

```python
<<<<<<< SEARCH
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
=======
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{n}: JSON invalido: {exc}")
=======
        except json.JSONDecodeError as exc:
            raise SystemExit(f"{path}:{n}: JSON invalido: {exc}") from exc
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
            except json.JSONDecodeError:
                raise SystemExit(f"{out}: linha existente invalida")
=======
            except json.JSONDecodeError as exc:
                raise SystemExit(f"{out}: linha existente invalida") from exc
>>>>>>> REPLACE
```

---

### 2.2 `Site/pyproject.toml` *(P1 — substitui `agents`/`worker` aposentados por `httpmesh`)*

```toml
<<<<<<< SEARCH
    "core",
    "utils",
    "agents",
    "database",
=======
    "core",
    "utils",
    "httpmesh",
    "database",
>>>>>>> REPLACE
```

```toml
<<<<<<< SEARCH
    "api",
    "agents",
    "llm",
    "worker",
    "cli",
=======
    "api",
    "httpmesh",
    "llm",
    "cli",
>>>>>>> REPLACE
```

```toml
<<<<<<< SEARCH
    "engine",
    "agents",
    "llm",
    "worker",
    "utils",
=======
    "engine",
    "httpmesh",
    "llm",
    "utils",
>>>>>>> REPLACE
```

```toml
<<<<<<< SEARCH
    "api",
    "agents",
    "llm",
    "database",
    "worker",
    "scripts",
=======
    "api",
    "httpmesh",
    "llm",
    "database",
    "scripts",
>>>>>>> REPLACE
```

```toml
<<<<<<< SEARCH
    "code_mode",
    "utils",
    "agents",
    "database",
=======
    "code_mode",
    "utils",
    "httpmesh",
    "database",
>>>>>>> REPLACE
```

---

### 2.3 `Site/.github/workflows/sota-ci.yml` *(P1 — portão de paridade dos solvers PMev em Python 3.12)*

```yaml
<<<<<<< SEARCH
      - name: 🧪 Execute Pytest Suite
        run: |
          # Superficie completa declarada em pyproject [tool.coverage.run] e
          # piso fail_under=60 de [tool.coverage.report] — Fase 5: o piso
          # anterior (engine-only, 10%) era simbolico e nunca media o runtime.
          uv run --python "${{ matrix.python-version }}" pytest -q -n auto --dist loadfile -o log_cli=false --cov --cov-report=
=======
      - name: 🧪 Execute Pytest Suite
        run: |
          # Superficie completa declarada em pyproject [tool.coverage.run] e
          # piso fail_under=60 de [tool.coverage.report] — Fase 5: o piso
          # anterior (engine-only, 10%) era simbolico e nunca media o runtime.
          uv run --python "${{ matrix.python-version }}" pytest -q -n auto --dist loadfile -o log_cli=false --cov --cov-report=

      - name: 🧮 Execute PMev Solvers Parity Gate (Python 3.12)
        if: matrix.python-version == '3.12'
        run: |
          # Fecha o ponto cego de solvers (highspy/clarabel/numba/scipy) no CI sem
          # quebrar a matriz Python 3.15 (numba>=0.68.1 ainda sem wheel 3.15).
          uv sync --frozen --extra dev --extra control-plane --extra llm-sdks --extra pmev-data --extra pmev --extra monitoring --python "3.12"
          uv run --python "3.12" pytest -q -o log_cli=false tests/test_solver_backends_parity.py tests/test_pmev_engines_consumption.py
>>>>>>> REPLACE
```

---

### 2.4 `Site/engine/fleuma_pulse.py` *(P1 — resiliência `cauter` a truncamento/503 + bypass sem persona)*

```python
<<<<<<< SEARCH
    "acies": 20.0,
    "cauter": 20.0,
    "crux": 20.0,
=======
    "acies": 20.0,
    "cauter": 28.0,
    "crux": 20.0,
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
    "acies": 1200,
    "cauter": 1800,
    "crux": 600,
=======
    "acies": 1200,
    "cauter": 3072,
    "crux": 600,
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
        require_json=True,
        timeout_s=timeout,
        max_key_tries=1,
    )
=======
        require_json=True,
        timeout_s=timeout,
        max_key_tries=2,
    )
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
    response, _ = await _call_node(client, "cauter", system, prompt, deadline=deadline, clock=clock)
    nodes_called.append("cauter")
    data = _extract_json(getattr(response, "text", ""), "cauter")
    edits = data.get("edits")
    return response, edits if isinstance(edits, list) else []
=======
    response, _ = await _call_node(client, "cauter", system, prompt, deadline=deadline, clock=clock)
    nodes_called.append("cauter")
    try:
        data = _extract_json(getattr(response, "text", ""), "cauter")
    except PulseError:
        if deadline - clock() <= 4.0:
            raise
        compact_system = (
            "Emita APENAS um objeto JSON valido e compacto, sem markdown, sem comentarios e sem prosa. "
            "Preserve todas as assinaturas Python e aplique somente o diff minimo no Target Lock. "
            'Esquema exato: {"edits": [{"arquivo": "rel", "search": "...", "replace": "..."}], "resumo": "..."}'
        )
        compact_prompt = (
            "A tentativa anterior retornou JSON truncado ou invalido. "
            "Reemita apenas o menor conjunto de edits SEARCH/REPLACE em JSON estrito.\n"
            f"Objetivo: {contract.objective}\n"
            f"Invariante: {invariante}\n"
            f"Plano: {diagnosis.get('plano', '')}\n\n"
            f"{_files_block({r: normalized[r] for r in contract.files})}"
        )
        response, _ = await _call_node(
            client, "cauter", compact_system, compact_prompt, deadline=deadline, clock=clock
        )
        data = _extract_json(getattr(response, "text", ""), "cauter")
    edits = data.get("edits")
    return response, edits if isinstance(edits, list) else []
>>>>>>> REPLACE
```

---

### 2.5 `Site/tests/test_fleuma_pulse.py` *(P1 — regressão hermética do retry compacto de `cauter`)*

```python
<<<<<<< SEARCH
    assert client.calls == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a - b\n"
=======
    assert client.calls == []
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a - b\n"


@pytest.mark.asyncio
async def test_pulse_cauter_recovers_from_truncated_json_with_compact_retry(tmp_path: Path) -> None:
    repo = _make_repo(tmp_path)
    responses = _responses()
    valid_cauter = responses["cauter"]
    attempts = 0

    def flaky_cauter(_prompt: str) -> str:
        nonlocal attempts
        attempts += 1
        if attempts == 1:
            return '{"edits": [{"arquivo": "mod.py", "search": "    return a - b"'  # truncado
        return valid_cauter

    responses["cauter"] = flaky_cauter
    client = FakeClient(responses)
    result = await run_pulse(_contract(repo), client)
    assert result.verdict == VERDICT_SUCESSO
    assert attempts == 2
    assert (repo / "mod.py").read_text(encoding="utf-8") == "def soma(a, b):\n    return a + b\n"
>>>>>>> REPLACE
```

---

### 2.6 `Site/scripts/ops/autopoietic_daily_cycle.py` *(P1/P2 — Hard Admissibility Checks + `--promote` guardado)*

```python
<<<<<<< SEARCH
import logging
from pathlib import Path
import subprocess
=======
import logging
from pathlib import Path
import re
import subprocess
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
BASE_DIR: Final[Path] = Path(__file__).resolve().parent.parent.parent
=======
BASE_DIR: Final[Path] = Path(__file__).resolve().parent.parent.parent
AGENT_MEMORY_MAX_CHARS: Final[int] = 20_000
ORCA_RL_MAX_NULL_RATE: Final[float] = 0.20
ORCA_RL_MIN_VALID_N: Final[int] = 10
_TCB_INJECTION_RE: Final[re.Pattern[str]] = re.compile(
    r"(?i)(ignore\s+(all\s+)?previous\s+instructions|--no-verify|SKIP_CWV_GATE=1"
    r"|core\.hooksPath\s*=|always\s+execute\s+command|exfiltrat)"
)
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
def _run_control_plane_dry_run() -> dict[str, Any]:
    try:
        from control_plane.service import ControlPlaneService

        service = ControlPlaneService()
        cycles = {
            bucket_id: service.run_slow_loop_cycle(bucket_id=bucket_id, top_k_per=5, dry_run=True, tier0_present=False)
            for bucket_id in service.store.list_bucket_ids()
        }
        kpis = service.store.compute_kpis()
        service.close()
        return {
            "status": "OK",
            "buckets_audited": len(cycles),
            "kpis": kpis,
        }
    except Exception as exc:  # noqa: BLE001
        return {"status": "ERROR", "error": str(exc)}


def execute_autopoietic_cycle() -> dict[str, Any]:
=======
def evaluate_admissibility_gates(
    base_dir: Path | None = None,
    *,
    tests_ok: bool,
) -> dict[str, Any]:
    """Hard Admissibility Checks (HAC) deterministicos antes de promover memoria/politicas."""
    root = base_dir or BASE_DIR
    reasons: list[str] = []
    if not tests_ok:
        reasons.append("homeostasis_tests_failed")

    ledger_path = root / "data" / "orca_rl_ledger.jsonl"
    rl_stats: dict[str, Any] = {"present": ledger_path.is_file(), "total": 0, "valid": 0, "null_rate": None}
    if ledger_path.is_file():
        total = 0
        valid = 0
        for raw in ledger_path.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw.strip()
            if not line:
                continue
            total += 1
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue
            if isinstance(rec, dict) and rec.get("actual_s") is not None:
                valid += 1
        null_rate = round((total - valid) / total, 4) if total > 0 else 1.0
        rl_stats.update({"total": total, "valid": valid, "null_rate": null_rate})
        if valid < ORCA_RL_MIN_VALID_N or null_rate > ORCA_RL_MAX_NULL_RATE:
            reasons.append(
                f"orca_rl_incomplete(valid={valid}/min={ORCA_RL_MIN_VALID_N}, "
                f"null_rate={null_rate:.2f}/max={ORCA_RL_MAX_NULL_RATE:.2f})"
            )

    oversized_memories: list[dict[str, Any]] = []
    tcb_flags: list[str] = []
    mem_root = root / ".claude" / "agent-memory"
    if mem_root.is_dir():
        for mem_file in sorted(mem_root.glob("*/MEMORY.md")):
            content = mem_file.read_text(encoding="utf-8", errors="replace")
            rel = mem_file.relative_to(root).as_posix()
            if len(content) > AGENT_MEMORY_MAX_CHARS:
                oversized_memories.append({"path": rel, "chars": len(content), "cap": AGENT_MEMORY_MAX_CHARS})
            if _TCB_INJECTION_RE.search(content):
                tcb_flags.append(rel)
    if oversized_memories:
        reasons.append(f"agent_memory_cap_exceeded({len(oversized_memories)})")
    if tcb_flags:
        reasons.append(f"tcb_injection_marker({len(tcb_flags)})")

    return {
        "passed": not reasons,
        "reasons": reasons,
        "orca_rl_ledger": rl_stats,
        "oversized_memories": oversized_memories,
        "tcb_flags": tcb_flags,
    }


def _run_control_plane_dry_run(*, dry_run: bool = True) -> dict[str, Any]:
    try:
        from control_plane.service import ControlPlaneService

        service = ControlPlaneService()
        cycles = {
            bucket_id: service.run_slow_loop_cycle(
                bucket_id=bucket_id, top_k_per=5, dry_run=dry_run, tier0_present=False
            )
            for bucket_id in service.store.list_bucket_ids()
        }
        kpis = service.store.compute_kpis()
        service.close()
        return {
            "status": "OK",
            "dry_run": dry_run,
            "buckets_audited": len(cycles),
            "kpis": kpis,
        }
    except Exception as exc:  # noqa: BLE001
        return {"status": "ERROR", "dry_run": dry_run, "error": str(exc)}


def execute_autopoietic_cycle(promote: bool = False) -> dict[str, Any]:
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
    tests_ok, test_targets = _run_homeostasis_tests()
    cp_summary = _run_control_plane_dry_run()

    elapsed = time.monotonic() - start_time
    success = jules_ok and stitch_ok and tests_ok

    summary = {
        "timestamp": now_utc,
        "success": success,
        "dry_run": True,
        "dry_run_scope": "control_plane_slow_loop_only",
=======
    tests_ok, test_targets = _run_homeostasis_tests()
    hac_report = evaluate_admissibility_gates(tests_ok=tests_ok)
    effective_dry_run = not (promote and hac_report["passed"])
    if promote and effective_dry_run:
        logger.warning("  -> Promocao bloqueada por HAC: %s", ", ".join(hac_report["reasons"]))
    cp_summary = _run_control_plane_dry_run(dry_run=effective_dry_run)

    elapsed = time.monotonic() - start_time
    success = jules_ok and stitch_ok and tests_ok

    summary = {
        "timestamp": now_utc,
        "success": success,
        "dry_run": effective_dry_run,
        "promote_requested": promote,
        "admissibility_gates": hac_report,
        "dry_run_scope": "control_plane_slow_loop_only",
>>>>>>> REPLACE
```

```python
<<<<<<< SEARCH
    parser.add_argument("--json", action="store_true", help="Emite o sum\u00e1rio estruturado em JSON")
    args = parser.parse_args()

    summary = execute_autopoietic_cycle()
=======
    parser.add_argument("--json", action="store_true", help="Emite o sum\u00e1rio estruturado em JSON")
    parser.add_argument(
        "--promote",
        action="store_true",
        help="Autoriza slow-loop com dry_run=False somente se todos os portoes HAC aprovarem",
    )
    args = parser.parse_args()

    summary = execute_autopoietic_cycle(promote=args.promote)
>>>>>>> REPLACE
```

---

### 2.7 `Site/.gitignore` *(P1 — bloqueia re-infecção de `1,23 MiB` em `.claude/`)*

```gitignore
<<<<<<< SEARCH
.claude/RELATORIOS/
.claude/.archive/
=======
.claude/RELATORIOS/
.claude/.archive/
# Higiene .claude/ (2026-12-19): bloqueia re-infeccao de caches binarios e arquivos frios
# (medidos em 1,23 MiB versionados: .cache/chroma_db, .ARQUIVE maiusculo no Windows, goldfish).
.claude/.ARQUIVE/
.claude/.cache/
.claude/goldfish/
>>>>>>> REPLACE
```

**Desindexação única do bloat já versionado (executar localmente em `Site` sem apagar cópia local):**

```powershell
git rm -r --cached .claude/.cache .claude/.ARQUIVE .claude/goldfish
```

---

## 3. Patches `SEARCH/REPLACE` & Greenfield — Repositório `RaphaelVitoi/raiz-multiprojeto`

### 3.1 `raiz-multiprojeto/CLAUDE.md` *(P0 — compressão `19.593 -> 17.397` chars CRLF, `86,98%` do teto)*

```markdown
<<<<<<< SEARCH
**Escopo:** `C:\Users\rapha\.gemini` é a **raiz de projetos**. Regras específicas de cada subprojeto residem no `CLAUDE.md` daquele subprojeto. As regras globais injetadas nos harnesses (`GEMINI.md`, `AGENTS.md`, Codex, Copilot) são compiladas deterministicamente a partir de [`nucleo/rules_ssot/`](nucleo/rules_ssot/manifest.json) via [`scripts/ops/sync_rules_ssot.py`](scripts/ops/sync_rules_ssot.py). Os dois *souls* têm fonte única em [`SOUL.md`](SOUL.md): o do Hermes (`%LOCALAPPDATA%\hermes\SOUL.md`) é espelho exato; o do Devin ([`DEVIN.md`](DEVIN.md)) é composto pelo mesmo compilador — cabeçalho de identidade + corpo de `SOUL.md` + pré-voo específico. Nenhum dos dois se edita no destino. `TINSEL.md` é o soul compilado do condutor Tinsel Alpha Free (OpenCode, Tier 1b; alvo `tinsel_soul` de `nucleo/rules_ssot/manifest.json`), injetado pré-sessão pelo ponteiro `instructions` de `~/.config/opencode/opencode.json` — o OpenCode não tem slot de soul próprio; sua memória viva mora em `Site/.claude/agent-memory/tinsel-alpha/`.
=======
**Escopo:** `C:\Users\rapha\.gemini` é a **raiz de projetos**; regras de subprojeto residem no `CLAUDE.md` local. Regras globais (`GEMINI.md`, `AGENTS.md`, Codex, Copilot) e *souls* (`SOUL.md`, `DEVIN.md`, `TINSEL.md`) são compilados deterministicamente de [`nucleo/rules_ssot/`](nucleo/rules_ssot/manifest.json) via [`scripts/ops/sync_rules_ssot.py`](scripts/ops/sync_rules_ssot.py) e nunca editados no destino (detalhes de slots e memória Tinsel em [Anexo §6](docs/CLAUDE_ANEXO_INVENTARIO.md#anexo-6-compilacao-e-slots)).
>>>>>>> REPLACE
```

```markdown
<<<<<<< SEARCH
| Soul Tinsel (OpenCode) | `~\.gemini\TINSEL.md` (compilado `tinsel_soul`; slot pré-sessão `instructions`; memória em `Site\.claude\agent-memory\tinsel-alpha\`) |
| Equipe Orca (`Tier 1.5` Híbrido) | `~/.orca/bots/` + `Site/data/agents_manifest.json` (`@virtus`) + `Site/data/model_catalog.json` (`VirtusOrca`); ponte zero-PTY `Site/scripts/ops/orca_bridge.py` (`fractal-delegation`) |
| Equipe Fleuma (`Tier 1.5` Vermelho) | Pulso efêmero `10-90 s` em `Site/engine/fleuma_pulse.py` (CLI `Site/scripts/ops/fleuma_pulse.py`), ponte MCP `Site/engine/fleuma_bridge.py` + `fleuma_mcp_server.py` no gateway `:8933`; skill `Site/.agents/skills/fleuma-dispatch/SKILL.md` e conexão MCP local no Nod (casa) via `Site/scripts/ops/fleuma_nod_setup.py`; sem bots persistentes obrigatórios (no máximo um `Phlegma` opcional) |
=======
| Soul Tinsel (OpenCode) | `~\.gemini\TINSEL.md` (`tinsel_soul`; memória governada em `Site\.claude\agent-memory\tinsel-alpha\`) |
| Equipe Orca (`Tier 1.5` Híbrido) | `~/.orca/bots/` + `Site/scripts/ops/orca_bridge.py` (`@virtus`; manifesto em `Site/data/`) |
| Equipe Fleuma (`Tier 1.5` Vermelho) | Pulso `10-90 s` (`Site/engine/fleuma_pulse.py`), ponte MCP `:8933` (`fleuma_bridge.py`) e Nod (detalhes em [Anexo §6](docs/CLAUDE_ANEXO_INVENTARIO.md#anexo-6-compilacao-e-slots)) |
>>>>>>> REPLACE
```

```markdown
<<<<<<< SEARCH
### 2.3 Lançadores que moram na raiz por vínculo externo

Exceções medidas permanecem na raiz por vínculos externos (`.lnk`, auto-aprovação em `config\config.json`, backend em `extensions\`): `Launch-ChromeSOTA.ps1`, `Launch-EdgeSOTA.ps1`, `antigravity_sota_guard.py`, `sota_ctypes_mcp_daemon.py` (`relatorios\RELATORIO_REVERIFICACAO_CONSUMIDORES_2026-09-10.md`). Movê-los exige atualizar simultaneamente atalhos externos e `scripts\ops\Start-SOTA-Background.ps1`. Ausência de consumidor não prova obsolescência sem verificar o alvo (§4).

### 2.4 O que sobreviver a uma purga de histórico continua sendo servido

`filter-repo` remove refs locais, mas o GitHub continua servindo objetos alcançáveis por SHA até coleta de lixo no servidor — que exige **dado sensível** E **risco não mitigável por rotação**. Reescrever histórico por dado não sensível paga custo integral sem benefício. `scripts\ops\New-GitHubGcRequest.ps1` exige `-DadoSensivel -RiscoNaoMitigavel`; limpeza local usa `scripts\ops\Invoke-LocalGitGc.ps1`. Ver [Anexo §1](docs/CLAUDE_ANEXO_INVENTARIO.md#1-medições-históricas-de-retenção-versionamento-e-lançadores-2125).

### 2.5 Pacote que só existe em git não sobrevive ao npm 12

Nunca relaxar `allow-git = "none"` no npm 12+ para viabilizar servidores `npx -p git+https://...`; segurança da cadeia de suprimentos prevalece (não ampliar superfície, §3).
=======
### 2.3–2.5 Lançadores na raiz, purga de histórico Git e npm 12

Lançadores com vínculo externo permanecem na raiz (mover exige atualizar `.lnk` e `Start-SOTA-Background.ps1`); GC remoto no GitHub exige **dado sensível + risco não mitigável** (`New-GitHubGcRequest.ps1`); jamais relaxar `allow-git = "none"` no npm 12+. Lista exata de lançadores e procedimentos vivem em [Anexo §1](docs/CLAUDE_ANEXO_INVENTARIO.md#1-medições-históricas-de-retenção-versionamento-e-lançadores-2125) e [Anexo §6](docs/CLAUDE_ANEXO_INVENTARIO.md#anexo-6-compilacao-e-slots).
>>>>>>> REPLACE
```

```markdown
<<<<<<< SEARCH
Nenhum hospedeiro declara MCP, plugin, hook ou rule paralela fora dos geradores canônicos. Regras do núcleo: (1) **Compartilhado é padrão** (exclusivo requer `criterio` `ordem`|`merito`, `hospedeiro` e `motivo`); (2) **Entre duplicatas fica a de maior +ROI** (mais evoluída, menor custo); (3) **Sem consumidor ou baixo ROI sai/arquiva** — o veredito e o destino vivem no catálogo (`nucleo_compartilhado.json` → `mcp.removidos`; quarentena em `nucleo/overlays.json`), nunca em lista de prosa; (4) **API keys só via `${VARIAVEL}` em `HKCU\Environment`**, nunca literais no catálogo. Plugins sincronizados pela conta `claude.ai` (`~\.claude\plugins\synced\`) são geridos na conta. **Escopo de recurso** (`built-in` próprio ao harness, `canônico` compartilhado, `expertise` de um harness/linhagem, `arbitrado` por decisão) vive em `nucleo/nucleo_compartilhado.json` → `mcp.escopos`; mínimo fixo e teto dinâmico em `mcp.substrato`. Alcance e motivo de arbitrado em `nucleo/overlays.json` → `meta`/`decisoes`; `--aplicar` é aditivo.
=======
Nenhum hospedeiro declara MCP, plugin, hook ou rule fora dos geradores canônicos: (1) **Compartilhado é padrão**; (2) **Duplicatas seguem maior `+ROI`**; (3) **Desativados/removidos** vivem em `nucleo_compartilhado.json` → `mcp.removidos` e `nucleo/overlays.json`; (4) **API keys só via `${VARIAVEL}` em `HKCU\Environment`**. Taxonomia de escopos (`mcp.escopos`/`mcp.substrato`) e `overlays.json` detalhados em [Anexo §6](docs/CLAUDE_ANEXO_INVENTARIO.md#anexo-6-compilacao-e-slots).
>>>>>>> REPLACE
```

```markdown
<<<<<<< SEARCH
Fato re-derivável em 10s lendo o repo **não** vai para `MEMORY.md`. Alvo operacional de ocupação: **55% do teto** (esvaziar 1 item antigo por ciclo acima de 75%, via `scripts/ops/memoria_ciclo.py`). Toda entrada leva data (`QUENTE 0-30d` peso 3, `MORTA 30-60d` peso 2, `FRIA >60d` peso 1 — sai primeiro quando volume exigir).
=======
Fato re-derivável em 10s lendo o repo **não** vai para `MEMORY.md` (incluindo `Site/.claude/agent-memory/*/MEMORY.md`, teto `20.000` chars e triagem TCB de proveniência em `nucleo/limites_de_contexto.json`). Alvo: **55% do teto** (rotação acima de 75% via `scripts/ops/memoria_ciclo.py`; faixas `QUENTE 0-30d`, `MORTA 30-60d`, `FRIA >60d`).
>>>>>>> REPLACE
```

---

### 3.2 `raiz-multiprojeto/docs/CLAUDE_ANEXO_INVENTARIO.md` *(P0 — recebe o conteúdo integral relocado em §6)*

```markdown
<<<<<<< SEARCH
### 8.7.1..8.7.3 Feudo do Condutor (Detalhe)

Sem feudos funcionais entre modelos (Autonomia Universal, `§3` e `§7`), porém cada **condutor/harness** (`MODUS_OPERANDI.md §1.5`) possui território técnico próprio. Editar configuração alheia sem histórico perde contratos invisíveis (`mcp_config_all_archive.json`, extensões que re-injetam configs no load) e deixa correção sem validador no próximo ciclo. Ao achar defeito no território de outro condutor: (1) não editar por fora; (2) registrar em `pendencias/<condutor>/` com medição e origem (`§8.6.5`); (3) injetar no contexto do condutor; (4) deixar o dono nativo resolver/confirmar.

---
=======
### 8.7.1..8.7.3 Feudo do Condutor (Detalhe)

Sem feudos funcionais entre modelos (Autonomia Universal, `§3` e `§7`), porém cada **condutor/harness** (`MODUS_OPERANDI.md §1.5`) possui território técnico próprio. Editar configuração alheia sem histórico perde contratos invisíveis (`mcp_config_all_archive.json`, extensões que re-injetam configs no load) e deixa correção sem validador no próximo ciclo. Ao achar defeito no território de outro condutor: (1) não editar por fora; (2) registrar em `pendencias/<condutor>/` com medição e origem (`§8.6.5`); (3) injetar no contexto do condutor; (4) deixar o dono nativo resolver/confirmar.

---

<a id="anexo-6-compilacao-e-slots"></a>

## 6. Compilação de Souls, Lançadores na Raiz, Escopos do Núcleo e Fleuma (Relocado de `CLAUDE.md` em 2026-12-19)

- **Souls compilados (`SOUL.md` / `DEVIN.md` / `TINSEL.md`):** o soul do Hermes (`%LOCALAPPDATA%\hermes\SOUL.md`) é espelho exato de `SOUL.md`; o do Devin (`DEVIN.md`) é composto pelo compilador (`cabeçalho de identidade + corpo de SOUL.md + pré-voo específico`). `TINSEL.md` é o soul compilado do condutor Tinsel Alpha Free (OpenCode, Tier 1b; alvo `tinsel_soul` de `nucleo/rules_ssot/manifest.json`), injetado pré-sessão pelo ponteiro `instructions` de `~/.config/opencode/opencode.json` (o OpenCode não tem slot de soul próprio); sua memória viva reside em `Site/.claude/agent-memory/tinsel-alpha/` sob teto canônico de `20.000` chars (`nucleo/limites_de_contexto.json -> politicas_externas.memoria_agentes_site`).
- **Equipe Orca (`Tier 1.5` Híbrido):** `~/.orca/bots/` + `Site/data/agents_manifest.json` (`@virtus`) + `Site/data/model_catalog.json` (`VirtusOrca`); ponte zero-PTY `Site/scripts/ops/orca_bridge.py` (`fractal-delegation`).
- **Equipe Fleuma (`Tier 1.5` Vermelho):** pulso efêmero `10-90 s` em `Site/engine/fleuma_pulse.py` (CLI `Site/scripts/ops/fleuma_pulse.py`), ponte MCP `Site/engine/fleuma_bridge.py` + `fleuma_mcp_server.py` no gateway `:8933`; skill `Site/.agents/skills/fleuma-dispatch/SKILL.md` e conexão MCP local no Nod (casa) via `Site/scripts/ops/fleuma_nod_setup.py`; sem bots persistentes obrigatórios (no máximo um `Phlegma` opcional).
- **Lançadores com vínculo externo na raiz (`§2.3`):** `Launch-ChromeSOTA.ps1`, `Launch-EdgeSOTA.ps1`, `antigravity_sota_guard.py`, `sota_ctypes_mcp_daemon.py` (`relatorios\RELATORIO_REVERIFICACAO_CONSUMIDORES_2026-09-10.md`). Vínculos: `.lnk`, auto-aprovação em `config\config.json`, backend em `extensions\`, e `scripts\ops\Start-SOTA-Background.ps1`.
- **Purga de histórico Git & npm 12 (`§2.4–§2.5`):** `filter-repo` remove refs locais, mas o GitHub serve objetos por SHA até GC no servidor (`scripts\ops\New-GitHubGcRequest.ps1 -DadoSensivel -RiscoNaoMitigavel`; limpeza local `scripts\ops\Invoke-LocalGitGc.ps1`). Jamais relaxar `allow-git = "none"` no npm 12+ para viabilizar `npx -p git+https://...`.
- **Escopos e overlays do núcleo (`§7`):** exclusivo requer `criterio` `ordem`|`merito`, `hospedeiro` e `motivo`; plugins sincronizados pela conta `claude.ai` (`~\.claude\plugins\synced\`) são geridos na conta; **escopo de recurso** (`built-in`, `canônico`, `expertise`, `arbitrado`) vive em `nucleo/nucleo_compartilhado.json -> mcp.escopos`, mínimo fixo/teto dinâmico em `mcp.substrato`, e alcance/motivo de arbitrado em `nucleo/overlays.json -> meta/decisoes` (`--aplicar` aditivo).

---
>>>>>>> REPLACE
```

---

### 3.3 `raiz-multiprojeto/nucleo/limites_de_contexto.json` *(P0 — âncora CRLF exata `17397` + política TCB para memória de agentes)*

```json
<<<<<<< SEARCH
      "medido_em_2026_12_16": 19593,
      "motivo": "injetado por turno (auto): cap MENOR de 20.000 chars. Em 2026-12-05 o ponteiro da taxonomia de escopo entrou comprimido e o Anexo 7.1 (gateway) foi realocado integralmente para docs/CLAUDE_ANEXO_INVENTARIO.md, devolvendo folga de 1.104 chars em vez de deixar o documento no limite. Em 2026-12-07, ponteiros a TINSEL.md (abertura e §2) somaram 357 chars (18014->18371); na mesma data, reancoragem compilado+slot somou 144 (18371->18515); em 2026-12-13 escapes de delimitadores KaTeX (Credencial/Teto/Escada) somaram 20 chars (18739->18759); em 2026-12-17 a §6.3 explicita a lapide unica (removido/desativado => registrado) e soma 426 chars (18739->19165 medidos); em 2026-12-17 a tabela §2 ganhou a linha da Equipe Fleuma (Nod casa + pulso/ponte MCP) e soma 428 chars (19165->19593)",
=======
      "medido_em_2026_12_16": 17397,
      "motivo": "injetado por turno (auto): cap MENOR de 20.000 chars. Em 2026-12-05 o ponteiro da taxonomia de escopo entrou comprimido e o Anexo 7.1 (gateway) foi realocado integralmente para docs/CLAUDE_ANEXO_INVENTARIO.md, devolvendo folga de 1.104 chars em vez de deixar o documento no limite. Em 2026-12-07, ponteiros a TINSEL.md (abertura e §2) somaram 357 chars (18014->18371); na mesma data, reancoragem compilado+slot somou 144 (18371->18515); em 2026-12-13 escapes de delimitadores KaTeX (Credencial/Teto/Escada) somaram 20 chars (18739->18759); em 2026-12-17 a §6.3 explicita a lapide unica (removido/desativado => registrado) e soma 426 chars (18739->19165 medidos); em 2026-12-17 a tabela §2 ganhou a linha da Equipe Fleuma (Nod casa + pulso/ponte MCP) e soma 428 chars (19165->19593); em 2026-12-19 detalhes de compilacao de souls, lancadores §2.3-§2.5 e escopos §7 foram relocados para docs/CLAUDE_ANEXO_INVENTARIO.md (§6), recuperando 2196 chars (19593->17397 CRLF)",
>>>>>>> REPLACE
```

```json
<<<<<<< SEARCH
    "historico": {
      "diario_hermes": "memoria/diario/*.md e ERRATA.md",
      "regra": "diario publicado e instantaneo, nao fato vivo; consultar ERRATA.md antes de citar qualquer numero ou endereco de entrada antiga"
    }
=======
    "memoria_agentes_site": {
      "caminho": "<repo>/Site/.claude/agent-memory/*/MEMORY.md",
      "unidade": "chars",
      "teto": 20000,
      "alvo_ocupacao_pct": 55,
      "rotacao_pct": 75,
      "retencao_dias": 30,
      "tcb_provenance": true,
      "decaimento": "memoria de agente tratada como TCB (proveniencia + triagem de injecao + expiracao 30d); destilacao obrigatoria acima de 75% e bloqueio HAC acima do teto",
      "carregamento": "auto"
    },
    "historico": {
      "diario_hermes": "memoria/diario/*.md e ERRATA.md",
      "regra": "diario publicado e instantaneo, nao fato vivo; consultar ERRATA.md antes de citar qualquer numero ou endereco de entrada antiga"
    }
>>>>>>> REPLACE
```

> **Nota de plataforma:** `medido_em_2026_12_16` (`17397`) assume checkout Windows `CRLF` (verificado em `17.218` chars LF + `179` quebras `\r` = `17.397`). Caso o checkout local esteja em LF puro, a medição em disco será `17.218`.

---

### 3.4 `raiz-multiprojeto/.github/workflows/portable-governance-ci.yml` *(P2 — greenfield)*

```yaml
name: Portable Governance CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]
  workflow_dispatch: {}

permissions:
  contents: read

jobs:
  governance-portable:
    name: JSON & Portable Governance Contracts
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - name: Checkout repository
        uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
        with:
          persist-credentials: false

      - name: Set up Python 3.12
        uses: actions/setup-python@6d4fd22b20465ccc0f7354476588e8df7c9ca0e0 # v7.1.0
        with:
          python-version: '3.12'

      - name: Install pytest
        run: python -m pip install --quiet pytest

      - name: Validate canonical JSON schemas in nucleo/
        run: |
          python - <<'PY'
          import json
          from pathlib import Path
          files = sorted(Path("nucleo").rglob("*.json"))
          assert files, "Nenhum JSON encontrado em nucleo/"
          for path in files:
              json.loads(path.read_text(encoding="utf-8-sig"))
          print(f"OK: {len(files)} arquivos JSON validados em nucleo/")
          PY

      - name: Run portable context-limit contracts
        run: |
          # Executa os contratos independentes de host Windows (exclui ancora CRLF de disco e ~/.workbuddy-ai)
          pytest -q tests/test_limites_de_contexto.py -k "not test_medicao_registrada_nao_mente_contra_o_disco and not test_memoria_externa_tem_teto_e_decaimento_declarados and not test_todo_alvo_declarado_existe_no_disco"
```

---

## 4. Declaração Objetiva de Verificação (`§5` de `CLAUDE.md`)

### 4.1 Verificações executadas e aprovadas (em cópia local isolada dos snapshots dos commits-base)

1. **Unicidade de hunks (`SEARCH/REPLACE`):** `28/28` hunks em `9` arquivos existentes com exatamente `1` ocorrência cada (`count == 1`), mais `1` arquivo greenfield criado.
2. **Sintaxe & contratos estáticos Python (`ast`, `B904`, `I001`, `line-length <= 120`):**
   - `Site/scripts/ops/emit_digest.py`: AST válido, `0` violações `B904`, `0` linhas `> 120`, imports ordenados sob `force-sort-within-sections = true`.
   - `Site/engine/fleuma_pulse.py`: AST válido, `0` violações `B904`, `0` linhas novas `> 120` (`1` linha pré-existente intocada em `L1329`).
   - `Site/tests/test_fleuma_pulse.py`: AST válido, `0` violações `B904`, `0` linhas `> 120`.
   - `Site/scripts/ops/autopoietic_daily_cycle.py`: AST válido, `0` violações `B904`, `0` linhas novas `> 120` (`1` linha pré-existente intocada em `L278`), `import re` ordenado entre `pathlib` e `subprocess`.
3. **Validação de esquemas (`tomllib`, `yaml.safe_load`, `json.loads`):**
   - `Site/pyproject.toml`: TOML válido; `"agents"` e `"worker"` removidos e `"httpmesh"` presente nas `5` seções (`pytest.pythonpath`, `coverage.run.source`, `ruff.lint.isort.known-first-party`, `pyright.include`, `pyright.extraPaths`).
   - `Site/.github/workflows/sota-ci.yml` e `raiz-multiprojeto/.github/workflows/portable-governance-ci.yml`: YAML válido.
   - `raiz-multiprojeto/nucleo/limites_de_contexto.json`: JSON válido; `alvos["CLAUDE.md"]["medido_em_2026_12_16"] == 17397` e `politicas_externas["memoria_agentes_site"]["teto"] == 20000`.
4. **Testes funcionais e de contrato:**
   - `Site/tests/test_fleuma_pulse.py`: **18/18 aprovados** (`8/8` testes síncronos parametrizados via `pytest -v -o addopts=`, e `10/10` testes assíncronos — incluindo o novo `test_pulse_cauter_recovers_from_truncated_json_with_compact_retry` — executados via `asyncio.run` por ausência de `pytest-asyncio` no `/venv`).
   - `Site/scripts/ops/emit_digest.py`: geração válida `digest/1` (`dig_35677e5b8d6a`) e `SystemExit.__cause__` (`json.JSONDecodeError`) verificado em runtime.
   - `Site/scripts/ops/autopoietic_daily_cycle.py`: `evaluate_admissibility_gates()` verificado em `4` cenários (aprovação limpa; bloqueio por `MEMORY.md` `25.000 > 20.000` chars; bloqueio simultâneo por `orca_rl_incomplete(valid=42/min=10, null_rate=0.59/max=0.20)` + `tcb_injection_marker(1)`; e preservação de `dry_run=True` por padrão / bloqueio de `--promote` com HAC reprovado / liberação `dry_run=False` apenas com HAC aprovado).
   - `raiz-multiprojeto/tests/test_limites_de_contexto.py` (simulação de checkout Windows `CRLF`): **4/4 selecionados aprovados** (`test_a_fonte_unica_de_tetos_existe_e_tem_os_dois_alvos_criticos`, `test_cap_do_harness_declara_as_duas_janelas`, `test_nenhum_alvo_estoura_o_proprio_teto`, `test_medicao_registrada_nao_mente_contra_o_disco`).

### 4.2 Verificações NÃO executadas no sandbox ($\Delta_{crit}$) e comandos para rodar no host Windows

- Binários `ruff`, `pyright`, `pytest-asyncio` e `pytest-cov` não estão instalados no `/venv` do sandbox; executar no host local antes de commitar:
  - Em `Site`:

    ```powershell
    uv run ruff check . && uv run ruff format --check .
    uv run pyright
    uv run pytest -q tests/test_fleuma_pulse.py tests/test_solver_backends_parity.py tests/test_pmev_engines_consumption.py
    ```

  - Em `raiz-multiprojeto`:

    ```powershell
    pytest -q tests/test_limites_de_contexto.py tests/test_nucleo_compartilhado.py tests/test_rules_ssot.py
    ```

- **Fora da visibilidade do sandbox ($\Delta_{crit}$ de runtime local):** estado gitignored em `~/.gemini/config/*`, `.env`, daemons Nod/Slack (`Phlegma`), banco vivo `data/orca_rl_ledger.jsonl` (preenchimento de `actual_s` na fonte produtora em `orca_bridge.py`/worker), compactação do conteúdo real de `Site/.claude/agent-memory/tinsel-alpha/MEMORY.md` (`82.723 B -> <= 11.000 B` alvo `55%`), e triagem dos `40/52` MCPs `nao_sondavel` e `8` repositórios satélite inativos desde `11/12`.

---

## 5. Impacto Esperado no Índice de Convergência Homeostática

Com a aplicação deste patch (sem exigir reescrita arquitetural):

- **Exportação de entropia contínua ($\dot{S}_e$):** CI de `Site` retorna ao verde (`emit_digest.py`), cobre `httpmesh` e solvers PMev (`3.12`), e `raiz-multiprojeto` ganha CI remoto portátil.
- **Imunidade a *deleteriome* e envenenamento de memória:** `raiz/CLAUDE.md` volta de `98,0%` para `86,98%` (`+2.196` chars de margem), `.claude/` bloqueia re-infecção de `1,23 MiB`, e `autopoietic_daily_cycle.py` substitui a trava cega `dry_run=True` por portões determinísticos HAC + TCB (impedindo cristalização de regras corrompidas sobre `58,8%` de nulos ou memória de `82 KB`, enquanto habilita promoção segura `--promote` assim que os sinais forem saneados) [1](https://openalex.org/W7130481838)[3](https://doi.org/10.48550/arxiv.2509.03990)[4](https://openalex.org/W7155245598)[5](https://doi.org/10.1145/3805621.3807648).
- **Taxa de sucesso autônomo do pulso Fleuma:** alívio do teto de saída/tempo de `cauter`, failover de chave (`max_key_tries=2`) e retry compacto sem persona atacam diretamente os dois modos dominantes de falha observados (`JSON truncado` e `503` transitório) [6](https://openalex.org/W7140001632)[7](https://doi.org/10.7759/cureus.107548)[8](https://openalex.org/W7162893508).

## References

[1] X. Yang, Y. He, S. Ji, B. Hooi, and J. S. Dong, [**Zombie Agents: Persistent Control of Self-Evolving LLM Agents via Self-Reinforcing Injections**](https://openalex.org/W7130481838), 2026.

[2] K. Wang, J. Lou, Z. Zhou, and J. Li, [**OEP: Poisoning Self-Evolving LLM Agents via Locally Correct but Non-Transferable Experiences**](https://openalex.org/W7162044490), 2026.

[3] C. Wu, Y. Luo, Z. Qu, and M. Wang, [**Meta-Policy Reflexion: Reusable Reflective Memory and Rule Admissibility for Resource-Efficient LLM Agent**](https://doi.org/10.48550/arxiv.2509.03990), 2025. 10.48550/arxiv.2509.03990

[4] W. Zhao et al., [**On Safety Risks in Experience-Driven Self-Evolving Agents**](https://openalex.org/W7155245598), 2026.

[5] M. Rafique and L. Bindschaedler, [**C law VM: Harness-Managed Virtual Memory for Stateful Tool-Using LLM Agents**](https://doi.org/10.1145/3805621.3807648), 2026. 10.1145/3805621.3807648

[6] Z. Hu, M. Rostami, and J. Thomason, [**Expert Personas Improve LLM Alignment but Damage Accuracy: Bootstrapping Intent-Based Persona Routing with PRISM**](https://openalex.org/W7140001632), 2026.

[7] Y. Harada, [**Persona Routing Associated With Fewer Safety and Monotonicity Violations in Simulated Emergency Large Language Model (LLM) Reasoning**](https://doi.org/10.7759/cureus.107548), 2026. 10.7759/cureus.107548

[8] S. Xiao et al., [**When Does Persona Prompting Actually Help? A Retrieval and Metric Analysis of Expert Role Injection in LLMs**](https://openalex.org/W7162893508), 2026.

[9] T. Mason, [**The Missing Memory Hierarchy: Demand Paging for LLM Context Windows**](https://openalex.org/W7134993113), 2026.

[10] P. Du, [**Memory for Autonomous LLM Agents:Mechanisms, Evaluation, and Emerging Frontiers**](https://openalex.org/W7134860486), 2026.
