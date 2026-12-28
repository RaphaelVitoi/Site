# Dream-RSI Offline Lab (`labs/dream_rsi/`)

Laboratorio **100% offline e desacoplado** do runtime de producao do `Site`,
baseado no nucleo oficial [`google-research/dream-rsi`](https://github.com/google-research/dream-rsi)
para evolucao de politicas de exploracao e aceleracao exata de algoritmos deterministas.

## Referencias pinadas

- **Repositorio upstream:** `https://github.com/google-research/dream-rsi`
- **Commit pinado:** `7d13d2ab` (`7d13d2abc2934cb2b8762fa64f0d271d941dd403`)
- **Licenca upstream:** Apache-2.0
- **Artigo:** *Dream-RSI: Recursive Self-Improvement through Evolving Worlds* (Zheng et al., ICLR 2027, [`arXiv:2609.14858`](https://arxiv.org/abs/2609.14858), [`dream-rsi.com`](https://www.dream-rsi.com/))
- **Instalacao no `.venv` local (sem duplicar codigo no repo):**

```powershell
uv pip install --python .venv\Scripts\python.exe --no-deps "git+https://github.com/google-research/dream-rsi.git@7d13d2ab"
```

## Separacao de fronteiras

- **`labs/dream_rsi/`**: laboratorio offline. Traces e workspaces efemeros ficam em
  `labs/dream_rsi/workspaces/` (ignorado no `.gitignore`).
- **Runtime do `Site` (imutavel nesta fase):** `engine/pmev_fgs.py`,
  `conductor/dream_gate.py`, `control_plane/cascade.py`, `api/v1/handlers.py` e
  `engine/pmev_dream_bridge.py` permanecem intocados e atuam apenas como oraculo de
  referencia (`engine/pmev_fgs.py` e `engine/icm_matrix.py`).
- **Zero LLM dentro de `evaluator.py`:** arbitro deterministico em duas portas
  (Porta 1 = correcao/invariantes/anti-reward-hacking; Porta 2 = velocidade em
  chamadas frias com perturbacoes distintas por passagem).
- **Equipe Fleuma:** atua apenas na auditoria pre-`E0` e na alfandega de promocao
  para producao (quando `speedup_vs_ref >= 1.25x` e `max_abs_err <= 1e-8`).

## Task pack atual

- `labs/dream_rsi/tasks/pmev_fgs_speed/`:
  - `pmev_fgs_speed.txt` — enunciado para o agente explorador.
  - `init_program.py` — baseline autocontido com memoizacao local por chamada.
  - `evaluator.py` — arbitro deterministico em duas portas (`evaluate(program_path) -> dict`).

## Comandos uteis

```powershell
# Avaliacao direta do baseline
.\.venv\Scripts\python.exe labs/dream_rsi/tasks/pmev_fgs_speed/evaluator.py labs/dream_rsi/tasks/pmev_fgs_speed/init_program.py

# Dry-run completo (sem gastar tokens; valida contrato subprocesso __DRSI_RESULT__)
.\.venv\Scripts\python.exe labs/dream_rsi/run_pilot.py --dry-run

# Suites deterministicas e linters
.\.venv\Scripts\pytest.exe tests/test_dream_rsi_lab_evaluator.py tests/test_pmev_fgs.py -v
.\.venv\Scripts\ruff.exe check labs/dream_rsi tests/test_dream_rsi_lab_evaluator.py
```

## Notas de ambiente (Windows)

- O `dream_rsi/exploration/evaluate.py` upstream usa `os.killpg` apenas no caminho de
  timeout (POSIX-only); execucoes normais com `start_new_session=True` funcionam no
  Windows. Caso ocorra timeout em subprocesso no Windows, o fallback `proc.kill()` no
  upstream nao e alcancado se `os.killpg` lancar `AttributeError` — mantenha
  candidatos dentro do limite de 60s.
- No host atual, verifique a disponibilidade dos CLIs de agente (`gemini`, `claude`,
  `codex`) reportada por `run_pilot.py --dry-run` antes de disparar `E0` ou
  campanhas online.
