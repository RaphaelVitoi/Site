---
id: protocolo-validacao-campo-sprint1
tipo: protocolo
escopo: Site -- Validacao de Campo Sprint Cientifico 1 (/benchmark-pmev)
autor: Gemini 4 Helium
criado_em: '2026-12-30'
atualizado_em: '2026-12-30'
caminhos:
- reports/protocolo_validacao_campo_sprint1.md
- frontend/src/components/benchmark/BenchmarkPmevContent.tsx
verificado:
- 'roteiro alinhado as 5 perguntas do Sprint Cientifico 1 e ao Paper Vivo /benchmark-pmev'
nao_verificado:
- 'coleta real com 5-10 jogadores/coaches externos ainda nao executada (aguarda Patch 01 em producao)'
---

# Protocolo de Validação de Campo — Sprint Científico 1 (`/benchmark-pmev`)

> **Público-alvo:** `5` a `10` jogadores/coaches externos de MTT (amostra qualitativa estruturada; não substituir por bots nem por equipe interna).  
> **Pré-requisito:** Patch 01 (`3606bca7`) publicado em `/benchmark-pmev` com Selo de Reprodutibilidade (`bundle_sha256`, `digest_amostra`, `seed=20261213`, bootstrap por torneio) e Protocolo de Tentativa de Falsificação Externa.

## 1. Instruções ao avaliador (sem indução)

1. Abra `/benchmark-pmev` em uma sessão anônima, sem explicação prévia do autor.
2. Cronometre o tempo até conseguir explicar, em uma frase, o que a tabela principal (Seção I) e o ledger de hipóteses (Seção II) comparam.
3. Responda objetivamente às **5 perguntas padronizadas** abaixo. Contraexemplos numéricos devem informar o spot exato para reprodução independente.

## 2. Questionário padronizado (5 itens obrigatórios)

1. **Tempo até compreensão sem ajuda:** quantos segundos ou minutos até entender o gráfico/tabela principal sem assistência? (`____ s` / `____ min` + o que travou primeiro).
2. **Hipótese de maior ceticismo (`H1`–`H12`):** qual hipótese gerou mais resistência e qual contraexemplo prático você propõe para tentá-la falsificar?
3. **Divergência frente a solver comercial (`HRC` / `GTO Wizard`):** algum resultado de ICM/FGS contradisse um solver comercial que você utiliza? Se sim, registre o spot exato:
   - `estrutura/formato`, `buy-in`, `stacks (em fichas ou BB)`, `payouts`, `blinds/ante`, `posição/ação`, `solver + versão`, `valor exibido vs. valor esperado`.
4. **Priorização de uso semanal (ordenar 1º → 3º):** qual dos 3 recursos você realmente usaria toda semana?
   - `(a)` Paper Vivo / Benchmark público (`/benchmark-pmev`);
   - `(b)` Upload de HH / HRC → **Top 10 vazamentos em `< 60s`**;
   - `(c)` Diagnóstico CSV de variância / drift de sessão.
5. **Principal atrito de UX ou confiança:** qual elemento visual, termo técnico, falta de prova ou etapa de exportação reduziu sua confiança ou atrasou sua leitura?

## 3. Tabela de consolidação (anonimizada, Zero-PII)

| ID | Perfil (ex.: reg MTT mid, coach STT) | Q1 Tempo | Q2 Hipótese + Contraexemplo | Q3 Contradição solver (spot?) | Q4 Ranking (1º/2º/3º) | Q5 Atrito UX / confiança |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| P01 | — | — | — | — | — | — |
| P02 | — | — | — | — | — | — |
| P03 | — | — | — | — | — | — |
| P04 | — | — | — | — | — | — |
| P05 | — | — | — | — | — | — |
| P06–P10 | *(opcional)* | — | — | — | — | — |

## 4. Critério de retroalimentação para a Onda 2

- **Confirmação de prioridade:** contabilizar frequência de `1º lugar` em Q4 (`(a)` vs `(b)` vs `(c)`) para calibrar o escopo do MVP da Onda 2 (`PMev Live Auditor`).
- **Contraexemplos reproduzíveis:** todo spot registrado em Q3 entra como caso de teste em `tests/` (sem suavizar falhas).
- **Honestidade de evidência:** `H8` permanece com `0/7` pares externos reproduzíveis até que os builds comerciais de `HRC`/`GTO Wizard` sejam reproduzidos com semente e configuração públicas.
