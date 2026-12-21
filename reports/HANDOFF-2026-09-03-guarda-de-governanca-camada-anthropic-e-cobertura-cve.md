---
id: handoff-2026-09-03-guarda-de-governanca-camada-anthropic-e-cobertura-cve
tipo: handoff
escopo: Site
ecossistema: nexus-sota
autor: claude@opus-5
criado_em: 2026-09-03T01:50:00-03:00
atualizado_em: 2026-09-03T01:50:00-03:00
classes: [interno, medido, handoff, calibracao]
caminhos:
  - .claude/agent-memory/chico/HANDOFF_LATEST.md
  - reports/agent-calibration/feedback-ledger.jsonl
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  pwsh: 7.6.5
verificado:
  - >-
    Suite Python 833 passam, 1 pula, 0 reprovam. Portao de 5 fases, de ancora e
    de registro aprovados em dois commits. Cadeia do ledger valida com 8
    registros e 5 sessoes distintas.
nao_verificado:
  - >-
    O ramo de fallback da fase 3 com git ausente do PATH; a bateria sob Windows
    PowerShell 5.1 real; e qualquer chamada a provedor de LLM, proibida pela
    raiz por as chaves estarem revogadas.
referencias_nao_resolviveis:
  - llm/adapters.py
---

# Handoff — guarda de governança, camada Anthropic e cobertura de CVE

**Sessão:** `claude-opus5-site-2026-09-02-guarda` · **Assinatura individual:** Claude Opus 5 [Tier 1.B]
**Início:** 2026-09-02T21:41:00-03:00 · **Nota do Tier 0:** 9,5

---

## 1. Entregas

| # | Entrega | Commit |
| :-- | :--- | :--- |
| 1 | Guarda executável do canônico e do ponteiro — 7 testes, cada detector provado por mutação | `dfbbcb9e` (levado por sessão alheia) |
| 2 | `llm/adapters.py` ligado ao caminho real da Anthropic — 19 testes herméticos | `dfbbcb9e` + `f8523a3e` |
| 3 | Conserto de `dfbbcb9e`, que saiu sem o import e era `NameError` | `f8523a3e` |
| 4 | Correção da nota da sessão Gemini, 9.5 → 9.0, por determinação do Tier 0 | `f8523a3e` |
| 5 | Fase 3 do portão passa a medir o repositório, não um diretório | `04544ea9` |

## 2. Os três achados que valem além das entregas

**O portão mede o working tree, não o índice.** Foi por isso que `dfbbcb9e`
passou quebrado: o import existia em disco e não no conteúdo commitado. Qualquer
commit parcial repete isso, e **não há guarda contra**.

**A fronteira do submódulo.** `skills/*` são gitlinks para repositórios de
terceiros. Auditar seus lockfiles no portão deste repositório faria o veredito
depender de quais submódulos estão inicializados na máquina — o mesmo commit
aprovaria numa e reprovaria noutra. A enumeração passou a perguntar ao git.

**As 5 vulnerabilidades de submódulo são reais e não são corrigíveis aqui.**
`browserslist` é alta, e este repositório executa aquele código. **Decisão do
Tier 0.**

## 3. Calibração

Ledger `valid`, 8 registros, **5 sessões distintas**, 0 faltantes, 0 com início
inconsistente. Min 7,5 · máx 9,5 · média 8,6 · `correcoes_aplicadas` = 2.

O feedback de 9,5 observa que os erros **são os mesmos**, porém percebidos e
corrigidos mais rápido, e menos frequentes — em duas sessões de calibragem. A
leitura acionável não é "melhorou": é que o custo residual segue sendo a
auto-correção, que o Tier 0 já apontara na nota 9 como gasto evitável.

**Portão estrutural aberto não é autorização.** Faltam duas confirmações
independentes do mesmo padrão operacional, obrigação do auditor. Registro
literal: **dados insuficientes — nenhuma calibração planejada.**

## 4. O padrão que esta sessão isolou

**Conferir o instrumento antes de acreditar na medição.** Quatro conclusões
erradas: grep num log que eu mesmo truncara; `Select-String -SimpleMatch` com
pattern de alternância, que desliga a regex e me fez anunciar perda de trabalho
inexistente; "a leitura do remoto funciona, logo a credencial está boa" num
repositório público; e um `git status` truncado com `-First 3`.

O mesmo reflexo, aplicado a tempo, destravou o portão: as 3 violações axe não
eram do frontend — o dev server em `:3000` tinha caído.

## 5. Verificações

**Rodaram:** suíte Python 833/1/0; portão de 5 fases quatro vezes; portões de
âncora e registro em dois commits; parse AST do `.ps1` e varredura de construto
exclusivo do PS7; auditoria dos 4 manifestos npm e dos 3 GHSAs contra o Advisory
Database; varredura pré-push por padrões de credencial nos 4 commits (nenhum).

**Não rodaram:** o ramo de fallback da fase 3 sem git no PATH; a bateria sob
Windows PowerShell 5.1 real; chamada a provedor de LLM, proibida pela raiz.
