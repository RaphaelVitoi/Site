# Dream-RSI Offline Lab (`labs/dream_rsi/`)

Laboratorio **100% offline e desacoplado** do runtime de producao do `Site`,
baseado no nucleo oficial [`google-research/dream-rsi`](https://github.com/google-research/dream-rsi)
para evolucao de politicas de exploracao e aceleracao exata de algoritmos deterministas.

## Referencias pinadas

- **Repositorio upstream (sem fork):** `https://github.com/google-research/dream-rsi`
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
- **Runtime do `Site` e oraculo imutavel:** `engine/pmev_fgs.py` recebeu o fast-path
  auditado promovido em `0bca32d4` (`18.35x`, `max_abs_err = 1.421e-14`), mantendo
  `_fgs_recursive` e `_calculate_fgs_equity_reference` imutaveis como oraculo do
  `evaluator.py`. `conductor/dream_gate.py`, `control_plane/cascade.py`,
  `api/v1/handlers.py` e `engine/pmev_dream_bridge.py` permanecem intocados.
- **Zero LLM dentro de `evaluator.py`:** arbitro deterministico em duas portas
  (Porta 1 = correcao/invariantes/anti-reward-hacking; Porta 2 = velocidade relativa
  em chamadas frias com ordenacao intercalada `cand`/`ref`, GC desabilitado durante
  a janela cronometrada e lock interprocessos `FileLock`).
- **Alfandega de promocao:** auditoria read-only pura (0 edicoes) roteia direto para
  **Orca Azul L1** (`@acies` + `@crux`); **Equipe Fleuma** (`fleuma_pulse`) fica
  reservada para micro-patches com incisao real (1–4 arquivos, `10–90 s`).

## Portao de Promocao Evolutiva (3 checagens obrigatorias antes de promover para `engine/`)

1. **Auditoria matematica/algoritmica (`@acies`):** regimes extremos e assintoticos
   (cancelamento catastrofico `T - s_i` / `sq - q_i`, razoes `<= 1e-12`, subnormais
   e bordas de dominio).
2. **Auditoria de producao e fronteiras (`@crux`):** tipos publicos (`np.ndarray`,
   sequencias vazias/degeneradas, contratos de retorno `list[float]` e validacao
   sem duplicacao no hot path).
3. **Prova de nao-contaminacao do oraculo no `evaluator.py`:** o benchmark de
   referencia deve continuar chamando o oraculo imutavel (nunca o fast-path
   promovido), confirmado por reexecucao de `init_program.py ≈ 1.0x`.

## Calibragem anti-ruido da Porta 2

- Pontuacao relativa: `combined_score = 100.0 * speedup_vs_ref` (baseline ≈ `100.0`).
- Em cada `(pass_idx, case_idx)`, alterna ordem `cand -> ref` e `ref -> cand` para
  eliminar vies de ordem, com `_fgs_recursive.cache_clear()` imediato antes da
  referencia e perturbacao distinta `+ (pass_idx + 1) * 1e-4` por passagem.
- A janela cronometrada usa `FileLock` em `%TEMP%\drsi_pmev_fgs_gate2.lock` e
  desabilita GC temporariamente para reduzir ruido sob workers paralelos.

## Suporte a agentes no Windows

### `codex` (OpenAI Codex CLI)

- O shim npm `codex.cmd` funciona em `--version`, mas `dream_rsi/agents/codex.py`
  passa o prompt multi-linha inteiro como argumento de CLI (`-o <path> <prompt>`).
- `run_pilot.py` resolve automaticamente o binario nativo `codex.exe` em
  `%APPDATA%\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe`
  e exporta `CODEX_BIN` quando nao definido explicitamente.
- `codex-cli 0.180.0` removeu `--full-auto` e aguarda EOF em `stdin` quando
  herda um pipe aberto (`Reading additional input from stdin. Close stdin to
  start the turn.`). Sem forkar o upstream, `cli_bridge.py` substitui
  `--full-auto` por `--approve-for-me` (que ja ativa sandbox `workspace-write`),
  passa `stdin=asyncio.subprocess.DEVNULL` e mata o subprocesso em timeout.
- **Perfil CLI focado (padrao):** `cli_bridge.py` injeta flags headless enxutas
  logo apos `exec` (`--ignore-user-config --ephemeral --web-search disabled
  --no-read-memories --no-subagents --disable apps --disable browser_use
  --disable browser_use_external --disable browser_use_full_cdp_access`),
  eliminando MCPs/hooks/browser do Harness. Turn simples medido: `18.826 ->
  9.727` tokens de entrada (`-48,3%`); turno read+edit+shell: `32.093 -> 28.119`
  (`-12,4%`, zero avisos MCP). Use `CODEX_FOCUSED_CLI=0` para desativar ou
  `codex -p cli-focused` (`~/.codex/cli-focused.config.toml`) em uso interativo.

### `agy` (Antigravity CLI — adaptador fino sem fork)

- `labs/dream_rsi/agy_agent.py` implementa `AgyAgent` aderente ao protocolo
  `dream_rsi.agents.base.Agent` usando o binario oficial `agy.exe` (`1.6.4`) em
  **conta unica** (`agy login`).
- Contrato real verificado em `agy.exe 1.6.4`: todas as flags vao **antes** de
  `-p <prompt>` (prompts `> 24.000` chars referenciam `prompt.txt`), e o
  `--output-format stream-json` emite NDJSON com chave topo `"event"`
  (`step_update`, `result`, `error`).
- **Perfil CLI focado (padrao):** quando `~/.gemini/config/agents/cli-executor/agent.md`
  existe (`excludeDefaultComponents: true`, allowlist de 11 tools de codigo/shell),
  `from_env()` seleciona automaticamente `--agent cli-executor` (sobrescreva com
  `AGY_AGENT=<nome>` ou `AGY_AGENT=none` para voltar ao Harness completo). Turn
  simples medido: `25.519` (pre-poda) -> `23.922` (pos-poda) -> **`6.382`** tokens
  de entrada (`-75,0%`) e latencia `5.36s -> 3.70s` (o evento `init.tools` da CLI
  ainda lista estaticamente os 60 nomes registrados no binario).
- `labs/dream_rsi/cli_bridge.py` registra `"agy"` em memoria (`AGENTS`,
  `evolve.AGENTS`, `load_agent`, `discover.preflight` e `kill_proc_group` seguro
  no Windows), sem alterar o pacote upstream instalado na `.venv`.
- **Governanca ToS e teto de episodio:** remove `GEMINI_API_KEY` / `GEMINI_API_KEYS` /
  `GOOGLE_API_KEY` do ambiente do subprocesso, nunca faz rotacao multi-conta e falha
  rapido sem retries em erro de cota (`exit 3`, exceto `finished_reason="print_timeout"`,
  tratado como timeout explicito) ou autenticacao. Use `AGY_MAX_STEPS` (turnos LLM
  `agent_response:DONE`) e `AGY_MAX_INPUT_TOKENS` (tokens de entrada acumulados;
  ambos `0` = ilimitado por padrao) para limitar o orcamento por episodio via leitura
  incremental do `stream-json`; em `stage != "learning"`, se `artifact/program.py` ja
  tiver sido editado no disco antes do corte/timeout, o candidato parcial e preservado
  para avaliacao no `evaluator.py`.
- **Guardrail de paralelismo:** `--agent agy` limita `--max-workers` para `1` por
  padrao (pois `agy.exe -p` nao possui `--no-plugins` e multiplica processos
  MCP/Node por worker). Use `--allow-parallel-agy` apenas se quiser sobrescrever.

## Task pack atual

- `labs/dream_rsi/tasks/pmev_fgs_speed/`:
  - `pmev_fgs_speed.txt` — enunciado para o agente explorador.
  - `init_program.py` — baseline autocontido com memoizacao local por chamada.
  - `evaluator.py` — arbitro deterministico em duas portas (`evaluate(program_path) -> dict`).

## Comandos uteis

```powershell
# Avaliacao direta do baseline
.\.venv\Scripts\python.exe labs/dream_rsi/tasks/pmev_fgs_speed/evaluator.py labs/dream_rsi/tasks/pmev_fgs_speed/init_program.py

# Dry-runs (sem gastar tokens)
.\.venv\Scripts\python.exe labs/dream_rsi/run_pilot.py --dry-run --agent codex
.\.venv\Scripts\python.exe labs/dream_rsi/run_pilot.py --dry-run --agent agy

# Smoke E0 minimo com agy (1 worker, conta unica autenticada)
.\.venv\Scripts\python.exe labs/dream_rsi/run_pilot.py --mode e0 --agent agy --branches 2 --refine 1 --max-workers 1 --eval-timeout 120 --workspace labs/dream_rsi/workspaces/smoke_agy_e0

# Suites deterministicas e linters
.\.venv\Scripts\pytest.exe tests/test_dream_rsi_lab_evaluator.py tests/test_dream_rsi_lab_agy_adapter.py tests/test_pmev_fgs.py -v
.\.venv\Scripts\ruff.exe check labs/dream_rsi tests/test_dream_rsi_lab_evaluator.py tests/test_dream_rsi_lab_agy_adapter.py
```

## Notas de ambiente (Windows)

- `dream_rsi/exploration/evaluate.py` upstream usa `os.killpg` apenas no caminho
  de timeout (POSIX-only); mantenha candidatos dentro do limite de 60s.
- Em `--agent agy`, `cli_bridge.py` substitui `dream_rsi.agents.base.kill_proc_group`
  por encerramento compativel com Windows (`terminate()` / `kill()`).
