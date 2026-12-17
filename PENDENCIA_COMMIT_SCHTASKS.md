# Pendência — bloqueio de commit por `schtasks.exe` na blacklist

Status: **PARCIALMENTE RESOLVIDA** · Medido: 2026-12-16 12:25 -03:00 · Por: WorkBuddy (hy4-flash)

> **Atualização 12:25:** a causa `schtasks` foi **corrigida** em
> `saude_da_malha.py` (opt-in `SOTA_SCHTASKS_ENABLED`, default 0). Os gates
> de âncora (17 revisões) e registro (15 arquivos) agora passam. O commit
> ainda é bloqueado, mas por uma **segunda causa**: o passo 4 do pre-commit
> (`scripts/ops/suite_verde.py`) recebe SIGTERM da política de sandbox do
> runtime, que permanece ativa apesar da ordem do Tier 0 de desativá-la.
> Não houve retry (a mensagem proíbe). O diagnóstico abaixo descreve a causa
> original; a causa atual é idêntica em natureza — intervenção do runtime
> em comando externo do pipeline, não defeito de código.

## Achado fechado

Todo commit neste repo está bloqueado no pre-commit, independente do conteúdo.
Não é decorrente da integração dos quatro operadores.

Cadeia medida:

1. `.husky/pre-commit` passo 1 executa `scripts/ops/record_anchor_gate.ps1`.
2. O pipeline de registro chega a `scripts/ops/saude_da_malha.py`.
3. `saude_da_malha.py:108` chama `subprocess.run(["schtasks", "/query", ...])`.
4. `schtasks.exe` está na **blacklist de programas do ambiente** — o sandbox
   termina o processo com SIGTERM, que não é `OSError`/`SubprocessError`,
   então o `try/except` existente em `_estado_da_tarefa` não intercepta.

Evidência de que é preexistente e conhecida: o próprio `saude_da_malha.py:125-129`
declara, literalmente, *"medido em 2026-12-05, `schtasks.exe` está na blacklist
do ambiente e a consulta falha em TODA sessão"*. O código já tem fallback
(`_xml_da_tarefa` lê `%SystemRoot%\System32\Tasks\<nome>`), mas o SIGTERM
do sandbox ocorre antes do Python poder cair nele.

Duas tentativas de commit foram feitas com assinatura válida e ambas foram
bloqueadas neste ponto (a primeira também acusou 3 arquivos fora do formato
ruff — corrigidos e revalidados; a segunda passou ruff e parou só no schtasks).

## Estado do trabalho (pronto, não commitado)

Stage contém 10 arquivos, 1103 inserções:

- `httpmesh/` (9 arquivos) — 4 operadores integrados, 7 testes verdes.
- `data/governance_operators.json` — manifesto dos 4 operadores.
- `tests/test_httpmesh_governance.py` — suíte de integração.

Validações: `7 passed` (novos) + `14 passed` (RAG existente), zero erros,
zero warnings, homeostase verde. Nenhum arquivo de outro condutor tocado
(mtimes de `api/v1/handlers.py`, `core/config.py`, `llm/client.py`,
`pyproject.toml`, `requirements.txt` inalterados desde 10:35-10:39).

## Dono nativo e resolução

Território: infraestrutura do harness / dono de `scripts/ops/saude_da_malha.py`,
não meu (sou WorkBuddy, Tier 1b). Não alterei o script, não pulei hooks
(`--no-verify` é proibido pela governança) e não usei workaround de sandbox
(a mensagem de bloqueio proíbe explicitamente qualquer contorno).

Resoluções possíveis, por ordem de menor impacto:

1. Tier 0/administrador remove `schtasks.exe` da Command Security → Program Blacklist.
2. Dono de `saude_da_malha.py` troca `subprocess.run(["schtasks", ...])` por
   leitura direta do XML em `%SystemRoot%\System32\Tasks\<nome>` (fallback
   já existe na linha 123) — elimina a dependência do binário bloqueado.

Até lá, o commit permanece em stage, assinatura pronta:
`Assinatura: Hy4 Flash [Tier 1b] -- modelo=hy4-flash condutor=workbuddy
ts=<ISO> sha=<tree> supervisao=assistida sessao=workbuddy-2026-12-16-11-25-04`
