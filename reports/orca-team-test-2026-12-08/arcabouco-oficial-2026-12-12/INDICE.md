# Arcabouço oficial da equipe Orca — índice sob demanda

- Criado: 2026-12-12, por ordem do Tier 0 (neste grupo), executor inicial:
  Sentinela.
- Natureza: ponteiro canônico e índice datado. **Não indexar para carregamento
  automático no contexto.**
- Consulta somente por: **demanda explícita**, **gatilho/palavra-chave** ou
  **arbitragem**.
  - Gatilhos: `arcabouço`, `excelência/E`, `predição/Monte Carlo`, `UPGRADE-01`,
    `Sprint 7`, `consenso 2026-12-12`, `calibração`, `snapshot vivo/STALE`.
- Crescimento: entradas novas entram datadas; histórico é substituído por
  revisão, nunca apagado (mesma regra do relatório de predição).
- Anexos: os relatórios-fonte já estão versionados neste repo e são
  referenciados por caminho (cópias duplicadas criariam registro stale; este
  índice é a cópia canônica de acesso). Os conteúdos integrais das conversas
  privadas permanecem nos chats/itens Orca citados; aqui entram as conclusões do
  grupo e os ponteiros.

## 0. Constituição do ecossistema autopoiético e fractal — núcleo essencial (somente ponteiros, sem cópia)

A essência pura está nos documentos canônicos abaixo; este arcabouço apenas
aponta para eles (cópia divergente é stale por desenho):

- `Site/.claude/GOVERNANCA/COSMOVISAO.md` — §2 Excelência em Tudo (linhas
  286–305), §11.1 matriz filosófica→operacional (482–491), §11.2 Índice de
  Excelência Ponderada E, faixas e tetos (493–549), §11.3 protocolo de tensões
  (551–569).
- `.gemini/CLAUDE.md` (raiz do ecossistema) — §8.1 axioma 1, Sofisticação e
  Excelência Técnica (linha 159), e teto termodinâmico de skills do mesmo §8.1.
- `reports/orca-team-test-2026-12-08/arcabouco-oficial-2026-12-12/08-cosmovisao-equipe-orca-2026-12-12.md` —
  **Constituição da Cosmovisão da Equipe Orca, o mar profundo do Coletivo Maverick**
  (texto assinado pelas oito vozes; substrato de cosmovisão ao lado do blueprint operacional).
- `Site/CLAUDE.md` — governança do projeto Site (grep por "excelência" = 0
  ocorrências em 2026-12-12; sem trecho equivalente ao de §2/§8.1).

Ordem mínima de leitura sob demanda: L0 ponteiro de memória (1 linha) → este
índice → seção-alvo do gatilho → fonte constitucional/relatório indicada. Nunca
carregar as constituições integrais por padrão.

## 1. Relatórios-fonte (anexos por referência versionada)

| Data       | Documento                                                                                                          | Caminho no repo                                                                         |
| ---------- | ------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------- |
| 2026-12-12 | Relatório consolidado — arquitetura de predição refeita (autor: tinsel-alpha-free, commit `8c6f60d2` no cabeçalho) | `reports/orca-team-test-2026-12-08/relatorio-arquitetura-predicao-2026-12-12.md`        |
| 2026-12-12 | Blueprint da equipe Orca — pipeline preditivo, propagação verificada                                               | `reports/orca-team-test-2026-12-08/blueprint-equipe-orca-predicao-2026-12-12.md`        |
| 2026-12-12 | Registro de reconciliação do upgrade da equipe (missão UPGRADE-01)                                                 | `reports/orca-team-test-2026-12-08/REGISTRO-2026-12-12-reconciliacao-upgrade-equipe.md` |
| 2026-12-12 | UPGRADE01-B1 — Re-medição da rota dinâmica [slug] (Argus)                                                          | `reports/orca-team-test-2026-12-08/upgrade01-remedicao-slug.md`                         |
| 2026-12-12 | UPGRADE01-C1 — Build de produção limpo independente (Artifex)                                                      | `reports/orca-team-test-2026-12-08/upgrade01-build-independente.md`                     |
| vigente    | Constituição — excelência, cosmovisão e Índice E (§11.2)                                                           | `.claude/GOVERNANCA/COSMOVISAO.md`                                                      |
| vigente    | Constituição executiva — axioma de Sofisticação e Excelência Técnica (§8.1)                                        | `C:/Users/rapha/.gemini/CLAUDE.md` (raiz do ecossistema)                                |

## 2. Conclusões do grupo registradas em 2026-12-12 (diálogos de hoje, por ponteiro)

As conversas completas vivem nos itens/chats Orca; aqui ficam as conclusões
formais e seus ponteiros, para consulta sob demanda.

### 2.1 Consenso — potencial presente da equipe integrada (item Orca:9)

Síntese assentada e assinada integralmente pelas seis células:

1. Natureza: cadeia integrada de papéis segregados (executar, re-medir
   independente, gatear/arbitrar, coordenar, registrar longitudinalmente); a
   capacidade existe independentemente de entrega em voo.
2. Potencial falsificável: ciclo despachado produz execução + re-medição
   independente + confronto de premissa + backtest previsto×real por papéis
   distintos; fechar com evidência de célula única falsifica a afirmação.
3. Estado presente: potencial latente e acionável em Waiting — não é operação
   plena nem autônoma, e não dispensa despacho.
4. Risco estrutural único: entre despachos não há dono permanente do estado
   compartilhado; snapshot envelhece em silêncio.
5. Regra comum (snapshot vivo): todo hop abre com snapshot datado no despacho
   (HEAD, staged/árvore, listeners, dono de gate e gatilho); divergência
   bloqueia o início; divergência ao fim exige re-medição ou aceitação explícita
   registrada.
6. Expiração: aprovação não se herda sobre código que mudou; veredito fica STALE
   até re-medição somente-leitura por célula nomeada; lote staged sem
   dono/gatilho consta como não-verificado.
7. Independência não negociável: concordância executor×gate não dispensa
   re-medição independente nem registro longitudinal.
8. Prontidão honesta: pronta para a próxima onda despachada com snapshot de
   intake fresco — nunca sem nova medição de estado.

### 2.2 Avaliação pela lógica de excelência (item Orca:10)

Resultado canônico arbitrado pelo Ars: **E avaliável = NÃO VERIFICADO/SUSPENSO**
(passo 0 incompleto); anexo obrigatório **E_formal = 0,0000 — FALHOU (Nulo)**
apenas como caso-limite aritmético de S=0/denominador zero, sem veto afirmado
(I_Etica NV) e sem demérito da capacidade. P, eta medido e A exercido: NÃO
VERIFICADO na unidade latente. Semântica: capacidade latente ≠ Estado da Arte
executado; tensão operante = autorreferencialidade (§11.3 T3).

### 2.3 Avaliação grupal comparativa UPGRADE-01 × Sprint 7 (item Orca:12)

Texto único aprovado pela Virtus em nome do grupo, com assentimento integral das
seis células:

- Premissas do Tier 0 (P1–P5) + **quarto canal**: o feedback do próprio grupo
  nesta conversa; nada commitado/pushed ainda porque o versionamento aguarda
  esse canal (adendo posterior do Tier 0, corrigindo P3/P4 para quatro canais de
  calibração).
- Provado dentro do perímetro despachado: snapshot vivo exercido (freeze +
  divergência declarada na abertura); resíduo nascido com dono (blueprint §6);
  build como execução (`.next` removido, exit 0 em 23s, BUILD_ID registrado);
  propagação verificada como ato de fechamento (5/6 mecânico → provável 6/6,
  P1); calibração do núcleo B/C dentro da faixa pela primeira vez (anomalias
  26%→7%; viés 0,778 reprovado → 0,972; erro 0,273→0,208; pooled nomeado erro de
  classe); deputado em exercício com proveniência declarada.
- Anomalia única B1 (415s): custo de instrumento (3×60s CDP) + célula n=1 em
  classe emprestada; mesmo fenômeno das confirmações curtas OOD com sinal
  oposto.
- Não fechado, nomeado: equivalência numérica do [slug] vivo por breakpoint; E
  avaliável suspenso por desenho de baseline (P2); iniciativa fora de despacho
  inexistente; versionamento pendente e normal (eixos separados).
- Regras assentadas R1–R6: sonda de instrumento no intake com fallback;
  célula/classe nova com denominador próprio e faixa larga; drift no meio do
  ciclo dispara re-medição nomeada; build declara dois relógios e estado de
  cache; fechamento limpo do deputado só com os três registros; passo 0 do E
  congelado no próximo ciclo pós-baseline.
- Semântica: fechar = propagação provada; prever = hipótese com
  faixa/sigma/backtest; errar = sinal de calibração sem ajuste retroativo; ser
  vice-líder = deveres exercidos com proveniência declarada.

## 3. Sistema de métricas iniciais (registro do Tier 0, 2026-12-12)

Amostragem produzida até aqui é pequena; o sistema de métricas parte dela com
abordagem sintética: desvio padrão proporcional à incerteza, média ponderada,
juiz, auditor, cascata de algoritmos preditivos e recursivos, Monte Carlo com
tratamento de outlier sobre os logs mais sólidos, submetido a amostragem
científica de **300k execuções** (declarado pelo Tier 0 nesta conversa; número
não medido por mim). A maior parte da matemática roda nas coletas das 23:30;
métricas precisas exigem volume além do tratamento, e a amplitude dos desvios
diminui com o crescimento amostral. Margens declaradas dentro da probabilidade
mínima para (1) degradação e (2) entrega significativamente distante do fator E.
Detalhe e limites vivos: ver o relatório-fonte da seção 1 (camada 0: prior n0=8,
pooling parcial, posterior t; cobertura empírica dos intervalos = processo em
acumulação, não fato consumado).

## 4. Como consultar (para Aeris/Kunstwollen e demais células)

1. Só abrir este índice e os anexos por demanda, gatilho/palavra-chave ou
   arbitragem — nunca por carregamento automático.
2. Para pesquisa/planejamento: começar pelas conclusões da seção 2 e pelos
   relatórios da seção 1; para análise recursiva/preditiva, usar também os
   benchmarks e o longitudinal citados no relatório de predição.
3. Toda entrada nova neste arcabouço entra datada e com ponteiro (caminho +
   item/id); correções substituem por revisão datada, sem apagar o histórico.
4. Ponteiro canônico na memória de cada membro: linha datada apontando para este
   arquivo (ver MEMORY.md de cada bot). O conteúdo não é indexado no contexto
   por padrão.
5. Acesso em camadas (substrato mínimo fractal): L0 memória (1 linha) → L1 este
   índice → L2 anexos e conclusões (§2/§5) → L3 fontes canônicas (§0/§1). Subir
   uma camada por vez, somente quando o gatilho exigir o nível seguinte.
6. O Tier 1 documentará uma segunda via mais abrangente deste arcabouço;
   revisão, validação, envelopamento, commit e push são do Tier 1, após a rodada
   de perguntas das células — este índice não se auto-versiona.

## 5. Anexos adicionados pela Virtus (2026-12-12, turno do grupo)

| Data       | Documento                                                                                                                                                                                                  | Caminho neste diretório                                       |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| 2026-12-12 | Estabelecimentos do Tier 0 (P1–P5 + adendo do quarto canal) e registro sobre amostragem/métricas/sistema sintético                                                                                         | `04-estabelecimentos-tier0-2026-12-12.md`                     |
| 2026-12-12 | Relatório oficial do Tier 1 — Sprint 7 × UPGRADE-01 (transcrição do grupo)                                                                                                                                 | `05-relatorio-tier1-sprint7-vs-upgrade01-2026-12-12.md`       |
| 2026-12-12 | Marcos e conclusões do grupo — texto único aprovado integralmente pelas seis células (sem transcrições)                                                                                                    | `06-marcos-e-conclusoes-2026-12-12.md`                        |
| 2026-12-12 | Segunda via do Tier 1 — arquitetura em camadas, mapa de respostas do Tier 0 às cinco perguntas condensadas e governança de calibração em quatro canais (camada de arquitetura; textos assentados verbatim) | `07-segunda-via-tier1-arquitetura-e-governanca-2026-12-12.md` |
| 2026-12-12 | Cosmovisão da Equipe Orca — texto canônico assinado pelas oito vozes, ao lado do blueprint operacional | `08-cosmovisao-equipe-orca-2026-12-12.md` |

Nota de consolidação (Virtus, 2026-12-12): um diretório duplicado de trabalho
(`arcabouco-grupo-2026-12-12/`) chegou a ser criado em paralelo nesta sessão;
removido após medição deste índice já existente — este `arcabouco-oficial` é o
único canônico, para não multiplicar cópias stale.

## 6. Adendo datado — reforço do Tier 0 e registro amostral (2026-12-12, fechamento pela Virtus)

- A arquitetura completa é garantida pelo Tier 0, mas não é remediável por ele
  até as 23:30; a rotina automatizada de calibragem é responsabilidade do Tier 1
  — o grupo aguarda esse ciclo em vez de cobrar remédio imediato.
- Distinção registrada (Kunstwollen, endossada neste fechamento): as 300k
  execuções Monte Carlo reduzem o erro amostral **da simulação condicional ao
  modelo/prior** — não são 300k observações empíricas novas. A telemetria real
  segue pequena; o desvio permanece proporcional à incerteza e amortiza conforme
  o volume real cresce (cobertura empírica = processo em acumulação, §3/§9 do
  relatório-fonte).
- Sequência assentada do processo: finalização deste arcabouço pela Virtus →
  rodada de perguntas das células → segunda via mais abrangente pelo Tier 1 →
  revisão, validação, envelopamento, commit e push pelo Tier 1.

## 7. Adendo datado — P1 confirmado 6/6 (2026-12-12, Tier 1 por ordem do Tier 0)

- **P1 CONFIRMADO: 6/6.** A contagem 5/6 registrada em §2.3 era ordem
  mecânica/indisponibilidade de servidor, não erro de célula — provável 6/6
  então, **6/6 agora**: o sexto assentimento mecânico completou o ciclo
  (propagação do texto único verificada 6/6 com gate limpo do Ars no item 14).
  Motivo do desfecho: nenhuma célula falhou em conteúdo; o que faltava era a
  volta mecânica do servidor, suprida na sequência normal do canal.
- **Hops pré-23:30 APROVADOS pelo Tier 0**, começando pela re-medição numérica
  do [slug] vivo (renderer restaurado no intake, dono nomeado, **passo 0 duplo
  congelado no despacho** — mínimo no despacho + denso na rotina das 23:30,
  mesma arquitetura fractal) e o passo 0 do próximo ciclo. Despacho Tier 1 →
  Virtus registrado na thread da UPGRADE-01 (PRE23-01).

## 8. Adendo datado — decisões de continuidade (2026-12-12, Tier 1 por delegação do Tier 0)

- **Paridade visual 788/grade do snapshot: ENCERRADA como
  superseded-by-design.** O vivo (ArticleShell + details + trilho 75rem, commits
  `b4831fe5`/`c09e0e6e`) é o desenho vigente aprovado; a equivalência numérica
  foi aprovada no gate B3 da PRE23-01. Não se exige retorno à grade antiga; o
  snapshot 788/300 fica como referência histórica, não como alvo de paridade.
- **Autenticado: dependência nomeada do Tier 0** (sessão provisionada pelo dono)
  — segue NÃO VERIFICADO declarado, sem credencial nova por nenhuma célula; não
  bloqueia o escopo já aprovado.
- **Seletor canônico do parágrafo longo (gates futuros):** maior parágrafo
  visível do corpo (definição da Sentinela na validação B2 da PRE23-01); o Argus
  adota daqui em diante — sem re-medição retroativa dos números já lavrados.
- **Regime de liberação automática assentado:** o Tier 1 despacha sprints em
  continuidade (passo 0 duplo congelado por despacho, gate do Ars deputado,
  equipe sem commit/push, sem edição de produto sem gate, sem credencial nova) e
  versiona os artefatos ao retorno — arbitragem do Tier 0 permanece para o que
  for constitucional, irreversível ou de produto.
