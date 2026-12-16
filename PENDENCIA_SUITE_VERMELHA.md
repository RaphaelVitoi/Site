# Pendência — suite integral vermelha: RESOLVIDA (artefato de ambiente, não dívida de arquitetura)

Status: **RESOLVIDA por medição** · Medido: 2026-12-16 15:44–15:59 -03:00 · Por: WorkBuddy (deepseek-v4.1-flash)

## Achado fechado

A hipótese inicial (17 falhas; 8 preexistentes no HEAD + 9 por interferência de
estado) estava **incompleta**. A medição com o estado atual do working tree
reproduziu **50 falhas**. A causa raiz é única e externa ao repositório: o
harness WorkBuddy injeta `CODEBUDDY_MCP_CONFIG` com **51.618 caracteres**,
acima do limite de **32.767** do Windows para uma variável de ambiente.

Encadeamento medido:

1. `tests/test_stitch_bridge.py::test_stitch_client_unconfigured` faz
   `patch.dict("os.environ", ..., clear=True)`.
2. Ao restaurar, `os.environ.update()` tenta regravar a variável gigante e
   levanta `ValueError: the environment variable is longer than 32767 characters`.
3. O `os.environ` do worker fica sem `HOME`, `USERPROFILE` e `ComSpec`.
4. Cascata: `RuntimeError: Could not determine home directory`,
   `FileNotFoundError: [WinError 2]` em `CreateProcess`,
   `OSError: SHFileOperationW 0x7e` — 50 falhas em 20+ arquivos de teste
   aparentemente sem relação entre si.

Isso explica por que as mesmas falhas "passavam isoladas": isoladas, o teste
que corrompe o ambiente não roda antes delas.

## Contra-prova

Com a mesma árvore, o mesmo interpretador e a mesma suíte, removendo apenas a
variável do harness na invocação:

```bash
env -u CODEBUDDY_MCP_CONFIG .venv/Scripts/python.exe scripts/ops/suite_verde.py run -rf
```

Resultado medido: **EXIT=0 · 0 falhas · cobertura 65,10% (piso 60%)**.

O 500 em `/api/v1/engine-capabilities` também desapareceu: era o mesmo
`Path.home()` sem `USERPROFILE`, não defeito do handler nem do barramento
`aiohttp.web`.

## Conclusão sobre os testes

**Nenhum teste foi adaptado, marcado ou removido.** A hipótese de que testes
estivessem obsoletos após a compressão para Equipe Orca / Equipe Fleuma
(Tier 1.5, Coletivo MAVERICK) **não foi sustentada pela medição**: com o
ambiente limpo, inclusive os testes de skills, credenciais, Laya, CWV e
`code_mode` passam. Editá-los teria sido falso verde.

## Estado do marcador

A suíte passou, mas `suite_verde.py` **não gravou** `.git/sota-suite-verde`:
há 13 arquivos não rastreados de outro condutor em `scripts/cli/commands/` e
`scripts/cli/nexus.py`, além de resíduos `tmp_test_*` da própria suíte. O gate
recusa selar uma árvore que não consegue representar — decisão correta, preservada.

## Correção de invocação para todo condutor

Ao rodar a suite dentro do harness WorkBuddy, remover `CODEBUDDY_MCP_CONFIG`
da invocação. Nenhuma mudança de código do repo é necessária nem desejada para
contornar limite de ambiente do condutor.
