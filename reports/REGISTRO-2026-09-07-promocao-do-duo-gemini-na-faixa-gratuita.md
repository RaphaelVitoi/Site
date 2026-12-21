---
id: registro-2026-09-07-promocao-do-duo-gemini-na-faixa-gratuita
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: "Claude Opus 5 [Tier 1.B] -- sessao claude-opus5-site-2026-09-07-pmev"
criado_em: 2026-09-07T22:20:00-03:00
atualizado_em: 2026-09-07T22:20:00-03:00
classes: [interno, medido, roteamento, governanca, decisao-do-tier-0]
caminhos:
  - llm/routing_policy.py
  - data/ESTADO_DE_ROTEAMENTO.json
  - reports/FRENTE-4-2026-08-28-autoridade-de-roteamento.md
  - tests/test_routing_policy.py
  - scripts/ops/invoke_lighthouse_production_audit.ps1
config_medida:
  congelada_em: '2026-11-13'
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  so: Windows
  python: '3.14.6'
  pwsh: '7.6.5'
objetivo: >-
  Promover o duo Gemini 3.6 Flash e 3.5 Flash-Lite nas duas rotas de faixa
  gratuita, por decisao do Tier 0, e fechar a verificacao pendente do auditor
  Lighthouse.
classe_tarefa: promocao-de-rota-por-decisao-de-politica
criterio_de_aceite:
  - As duas rotas de Faixa.GRATUITA deixam de rotear para modelo inadequado a faixa.
  - O gemini-3.8-flash permanece no registro e onde a faixa e outra.
  - O detector da frente 4 acompanha a mudanca em vez de ser afrouxado.
  - O exit code do auditor Lighthouse corrigido fica medido, nao suposto.
verificado:
  - >-
    VERIFICACAO passou de gemini-3.8-flash para gemini-3.6-flash e OPERACIONAL
    para gemini-3.5-flash-lite, ambas em Faixa.GRATUITA, com fallback e
    escalonamento intactos. Confirmado por execucao de core.config.
  - >-
    AS DUAS CAMADAS EM SERIE DISCORDAVAM, e ninguem tinha medido:
    llm/routing._score_standard_preference pontua gemini-3.5 em -4 e gemini-3.6
    em -2, enquanto gemini-3.8-flash cai no generico 'flash' e pontua 3 -- pior
    que os tres. A heuristica de economia ja preferia o duo; era a tabela de
    ROTAS que mandava o 3.8. A promocao alinhou as camadas.
  - >-
    O caminho quente foi de 5 para 6 modelos distintos, medido por
    core.config.AGENT_MODEL_MAP. O detector da frente 4 guarda contra COLAPSO, e
    a mudanca anda no sentido oposto. ESTADO_DE_ROTEAMENTO.json e o registro da
    frente 4 foram atualizados no mesmo commit, como o proprio teste exige.
  - >-
    As faixas por agente nao mudaram, remedidas por execucao: 11 gratuita, 7
    api_paga, 1 local, 12 em custo marginal zero, e 19 agentes resolvidos.
  - >-
    gemini-3.5-flash-lite custa 0.15/0.60 por 1M contra 0.20/1.20 da
    gpt-5.6-luna. O primario da OPERACIONAL passou a ganhar NOS DOIS EIXOS, e a
    rota deixou de exemplificar a tensao faixa-contra-preco que documentava.
  - >-
    EXIT CODE 0 do invoke_lighthouse_production_audit.ps1 corrigido, MEDIDO nesta
    sessao apos liberar a porta 9230. O aviso de limpeza apareceu como projetado
    e nao derrubou o veredito. tbtMs 0, lcpMs 396.163, cls 0, performanceScore 1,
    e input_fingerprint_sha256 c44eb9946f4489879fb0392986e38e34fdd163fb9e97fabf94a5f464e48883cc
    identico ao fingerprint atual de frontend/.
  - >-
    O lock que causava o exit 1 e REPRODUTIVEL, nao acidental: ocorreu nas duas
    execucoes desta sessao, e havia perfil orfao de 2026-09-04 em TEMP. O auditor
    nunca saiu 0 antes desta correcao.
nao_verificado:
  - >-
    Nao medi latencia nem qualidade real do duo em producao. As cotas (1.500 e
    2.000 RPD, 1.000.000 TPM) vem do estudo da sessao do Gemini, nao de medicao
    minha, e gemini-3.7-flash segue NAO_VERIFICADO no registro quanto a preco.
  - >-
    avaliar_uso_condicional_pro continua devolvendo gemini-3.8-flash. Ela decide
    por PRECO UNITARIO contra o Sol, nao por faixa, e nao e uma rota. Fica fora
    do escopo desta promocao.
  - >-
    data/agents_manifest.json continua com primary_model gemini-3.8-flash em
    varios agentes. Isso NAO e divergencia: a secao 3 declara o manifesto como
    fonte da preferencia e a politica como fonte do modelo concreto, e
    test_conflitos_com_o_manifesto_estao_declarados segue verde.
  - >-
    O perfil temporario da ultima auditoria seguia travado ao fechar este
    registro. E residuo em TEMP, declarado pelo proprio aviso do script.
  - >-
    AS CADEIAS DE data/system_config.json NAO DISTINGUEM FAIXA, e nao as toquei.
    deep_thinking, coding e general_purpose comecam por gemini-3.8-flash; so
    fast_operations comeca pelo Lite. Pela secao 3 elas respondem outra pergunta
    -- ordem de fallback, nao modelo do agente --, entao encabecar com o modelo
    mais capaz e coerente ali. Mas se alguma dessas cadeias for exercida DENTRO
    da cota gratuita, o 3.8 volta a encabecar e o teto de 50 RPD reaparece por
    uma porta que esta promocao nao fecha. Nao medi se isso acontece hoje; quem
    for mexer em cadeia de fallback precisa saber disso antes.
referencias_nao_resolviveis:
  - llm/free_router.py
  - llm/routing_policy.py
---

# Registro: o duo Gemini promovido, e o auditor que nunca saía 0

**Sessão:** `claude-opus5-site-2026-09-07-pmev` · **Regime:** `assistida`
**Decisão:** Tier 0, nesta data.

---

## 1. A tabela mandava para onde a análise dizia que não se devia ir

A sessão do Gemini de 2026-09-07 concluiu — e o Tier 0 aprovou com nota 9,0 —
que o `gemini-3.8-flash` **não sustenta a faixa gratuita**: teto de 50 RPD e
4k–16k thinking tokens por chamada esgotam a cota em menos de uma hora de
trabalho agêntico.

A correção dela viveu em `llm/free_router.py`, um orquestrador que **nada no
runtime consome**. As duas rotas de `Faixa.GRATUITA` da tabela canônica
continuaram intactas, apontando para o modelo que a própria análise recusara.

É o mesmo padrão do Fable, corrigido dois commits antes: *a tabela roteava para
um modelo que a malha não usa, e nada acusava.*

## 2. A medição que ninguém tinha feito: as camadas já discordavam

O `ESTADO_DE_ROTEAMENTO.json` estabelece que `routing_policy` e `routing` operam
**em série** — a política escolhe o modelo, o reordenador ordena a lista de
tentativas.

Medido por execução nesta data:

| modelo | `_score_standard_preference` |
| :--- | ---: |
| `gemini-3.5-flash-lite` | **−4** |
| `gemini-3.6-flash` | **−2** |
| `gemini-3.7-flash` | −1 |
| `gemini-3.8-flash` | **3** |

Menor vence. **A heurística de economia já preferia o duo e já punha o 3.8
atrás dele** — porque o 3.8 não tem regra própria e cai no genérico `flash`.

As duas camadas em série discordavam, em silêncio. A promoção não abriu
divergência: fechou uma.

## 3. O que a promoção fez, e o que não fez

| Rota | Antes | Depois | Por quê |
| :--- | :--- | :--- | :--- |
| `VERIFICACAO` | `gemini-3.8-flash` | **`gemini-3.6-flash`** | auditoria e síntese, 1.500 RPD |
| `OPERACIONAL` | `gemini-3.8-flash` | **`gemini-3.5-flash-lite`** | triagem e parsing, 2.000 RPD, <300 ms |

**O 3.8 não foi retirado de nada.** Segue no `MODEL_REGISTRY`, `VERIFICADO`,
`autorizado`, e continua fallback de `architect` e `implementor`. A recusa é de
**faixa**, não de capacidade — os três eixos da §3 continuam separados, e é
exatamente a distinção que o caso Fable fixou.

## 4. Uma rota perdeu o argumento que a justificava

`test_operacional_usa_faixa_gratuita_e_nao_o_menor_preco` guardava a regressão de
rotear operacional para a `gpt-5.6-luna` por preço unitário. O argumento era: a
Luna custa menos e **ainda assim** perde para a faixa.

Com o Lite a **$0,15/$0,60** contra **$0,20/$1,20** da Luna, o primário passou a
ganhar **nos dois eixos**. A tensão sumiu daqui.

A regressão protegida continua a mesma — a Luna não volta a primária —, mas o
teste deixou de fixar a desigualdade de preço, que hoje é **falsa**. A regra
"cota livre vence preço unitário menor" é governança anterior a esta rota e não
depende dela; o que se perdeu foi o *exemplo*. Isso está declarado nos dois
lugares, em vez de virar prosa que não corresponde ao código.

## 5. O auditor Lighthouse nunca saiu 0

A verificação que ficara pendente no commit anterior está fechada: **exit code
0**, medido depois de liberar a porta 9230.

E o achado ficou maior do que parecia. O lock que derrubava o código de saída é
**reprodutível** — ocorreu nas duas execuções desta sessão —, e havia perfil
órfão de **2026-09-04** em `%TEMP%`. Ou seja: aquele script **nunca** saiu 0
desde que existe. Quem o automatizasse leria falha em toda execução e
descartaria um certificado válido.

O aviso apareceu como projetado, e o certificado saiu com `tbtMs 0`, `lcpMs
396,163`, `cls 0` e fingerprint idêntico ao `frontend/` atual.

---

**Assinatura:** `Claude Opus 5 [Tier 1.B]`
**Propósito:** executar a decisão do Tier 0 de promover o duo Gemini nas rotas de
faixa gratuita, alinhando a tabela canônica à heurística que já a contradizia, e
fechar por medição o exit code do auditor Lighthouse.
