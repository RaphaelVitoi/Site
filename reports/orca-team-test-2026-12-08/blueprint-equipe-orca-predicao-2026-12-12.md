---
id: registro-2026-12-12-blueprint-equipe-orca-predicao
tipo: registro
escopo: Site
ecossistema: nexus-sota
autor: tinsel-alpha-free
criado_em: 2026-12-12T14:05:00-03:00
commit: 9bc22d14
classes: [interno, medido]
config_medida:
  raiz: C:/Users/rapha/.gemini/Site
  branch: master
  data_das_medicoes: 2026-12-12
caminhos:
  - "reports/orca-team-test-2026-12-08/blueprint-equipe-orca-predicao-2026-12-12.md"
  - ".agents/skills/fractal-delegation/SKILL.md"
  - ".agents/skills/montecarlo-integrado/SKILL.md"
  - ".agents/skills/timesfm-forecasting/SKILL.md"
verificado:
  - "memorias medidas nos 7 bots em 2026-12-12: piloto do Kunstwollen (prev/comp
    105/105, real 236s, H-KW01..12) constava na memoria da Virtus e no
    longitudinal do Aeris, ausente da memoria do proprio Kunstwollen (8 fatos) —
    divergencia confirmada por leitura direta, nomeada pela Virtus em
    consolidacao"
  - "blueprint canonico unico em Site (ponteiros nas memorias; substrate por
    ponteiro, nunca copia divergente); recursos novos por papel inventariados a
    partir das skills L1/L2 vigentes"
nao_verificado:
  - "confirmacao de leitura deste blueprint por cada membro (missao UPGRADE-01
    despachada a Virtus; propagacao so conta apos confirmacao registrada por
    membro e verificacao do Ars)"
  - "execucao dos itens de re-medicao (slug) e build independente (retorno da
    missao UPGRADE-01)"
---

# Blueprint da equipe Orca — topologia, predicao e calibracao (2026-12-12)

Documento canonico unico. Cada membro aponta para ca a partir da propria
memoria; ninguem copia este texto para o substrato local (copia diverge — a
divergencia de memoria do piloto S5–S7 e o sintoma medido). Ordem do Tier 0 via
Tier 1, 2026-12-12.

## 1. Topologia (quem somos como sistema)

Cadeia fractal, mao dupla: **descida** distribui (Tier 0 intencao → Tier 1
arbitragem → Virtus decomposicao → membros por papel); **subida** comprime com
prova (membros → Virtus consolida → Ars gateia → Tier 1 → Tier 0). Transversais
fora do ciclo decisorio: **Aeris** (analise recursiva: longitudinal, telemetria,
backtest) e **Kunstwollen** (analise preditiva: cenarios, hipoteses H-KW
append-only). Nenhum no e ponto unico de verdade: cada camada re-mede a anterior
— e e essa redundancia de medicao, demonstrada em execucao, que pega o erro
tipico (premissa embutida em formula/instrumento) antes do veredito.

Frase-essencia de cada membro vive no topo do seu MEMORY.md; ela deve _prever_ o
comportamento — frase que deixa de prever e reescrita na higiene das 23:30.

## 2. Arquitetura de predicao (recursos novos, disponibilidade real)

| Camada      | Recurso                                                                                                                                          | Quem usa e como                                                                                       |
| :---------- | :----------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------- |
| L0 codigo   | `engine/timesfm_engine.py` (TimesFM 2.5-200m neural primario, Apache 2.0 do Google; analitico so fallback declarado)                             | todos via skills L1/L2                                                                                |
| L1 skill    | `timesfm-forecasting`                                                                                                                            | contrato temporal; @pesquisador declara no manifesto                                                  |
| L2 pipeline | `montecarlo-integrado`: camada 0 (prior sintetico n0=8 + pooling parcial + posterior t + cenarios A/B/C), amostragem 300k/20k, ensemble, auditor | Aeris (recursivo) e Kunstwollen (preditivo) executam; scripts em `reports/orca-team-test-2026-12-08/` |
| Juizes      | Gemini Decision 1 (primario, choice) + VegaML (corroboracao noul) + Laya (detector de empate)                                                    | ensemble sobre candidatas; divergencia nomeada                                                        |
| Auditor     | Gemini 3.5 Flash-Lite (procedimento, JSON estruturado)                                                                                           | 1 auditoria por rodada; modelo distinto do juiz primario                                              |
| Visual      | specs Vega-Lite renderizadas PNG/SVG via vl-convert pelos scripts                                                                                | artefatos versionados ao lado dos relatorios                                                          |

Buckets canonicos: tipo de hop (operacao/execução/medicao-profunda) × celula
classe×executor. Sigma por tipo (medicao-profunda sigma=mediana). Qualquer
previsao nova sai com metodo/faixa/n/raiz declarados.

## 3. Fechamento com propagacao verificada (ritual novo)

Ao fechar **qualquer** missao: (1) cada membro registra o fato na **propria**
memoria (uma linha: fato + id/artefato); (2) confirma em uma linha na thread da
ordem o que registrou; (3) Virtus consolida nomeando ausencias; (4) **Ars
verifica a propagacao como parte do gate** — consolidacao sem confirmacao de um
membro declara o buraco por nome em vez de presume-lo fechado. Caso fundador:
piloto-analista do Kunstwollen (concluido na memoria da Virtus e no longitudinal
do Aeris; ausente na memoria dele ate o upgrade Tier 1 de 2026-12-12).

## 4. Deputado operacional — Ars (vice-lidera que ressoa)

O Ars nao e vice-lider figurativo; e o segundo no comando com deveres nomeados:

1. **Gate exclusivo** na subida (inalterado): nada sobe sem veredito.
2. **Substituto da Virtus** na ausencia/degradacao dela, com registro na thread.
3. **Dono da verificacao de propagacao** no fechamento (secao 3): sem
   confirmacao por membro, o gate nao fecha limpo.
4. **Dono da fila de re-medicao independente**: convergencias multi-membro viram
   fato despachado (snapshot aprovado × codigo vivo; build de producao re-rodado
   por alguem que nao o autor).
5. **Co-dono da calibracao**: spot-check de denominadores e cobertura no
   backtest do estimador (Aeris produz, Ars confere, Tier 1 arbitra).

## 5. Previsao e hipotese, nunca estimativa de entrega

Previsao e hipotese a calibrar com log ate denominadores vivos por celula (n≥5):
publica-se quantil com faixa e SD; o desvio epistémico encolhe com 1/raiz(n0+n)
conforme a coleta diaria acumula hops; o real dentro/fora da faixa e o sinal §13
que recalibra. Tratar prazo como entrega antes do backtest e o erro sistematico
ja medido no grupo (3× num drill; vies reprovado).

## 6. Residuos abertos nomeados (missao UPGRADE-01)

- Re-medicao da rota dinamica/[slug]: snapshot aprovado × codigo vivo,
  equivalencia por breakpoint/clique re-medida (dono execucao: Argus; validacao:
  Sentinela; gate: Ars).
- Build de producao independente na janela do Tier 1 (execucao: Artifex;
  conferencia: Sentinela; veredito: Ars) — fecha o ultimo CREIDO do ciclo.
- Confirmacao de leitura deste blueprint por cada membro, registrada no proprio
  MEMORY.md.

## 7. Referencias

- Consolidado completo: `relatorio-arquitetura-predicao-2026-12-12.md` (mesma
  pasta).
- Skills: `.agents/skills/montecarlo-integrado/SKILL.md`,
  `.agents/skills/timesfm-forecasting/SKILL.md`,
  `.agents/skills/fractal-delegation/SKILL.md` §§12–15.
- Scripts: `benchmarks-montecarlo-prior-sintetico.py` (camada 0),
  `benchmarks-montecarlo-integrado.py` (ensemble + auditor).
