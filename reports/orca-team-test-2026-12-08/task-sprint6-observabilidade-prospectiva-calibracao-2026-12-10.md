# Task Sprint 6 (proposta) — Observabilidade prospectiva + calibração viva do estimador

- Preparada por: Tinsel Alpha Free (Tier 1b), por direção do Tier 0 (2026-12-10)
  — contexto aprovado por ele ("Diga-me um contexto de tarefa dificil para
  melhoria do ecossistema para a proxima sprint" → "aprovado").
- Estado: **proposta pronta para nomeação** (Virtus nomeia, Ars enquadra no
  plano da Sprint 6 e gateia). Nenhum hop despachado por este brief.
- Pré-condições já satisfeitas: template prospectivo R2 ativo (limitação
  `t_start` null nomeada), dependências atualizadas (`hypothesis 6.170.40`;
  tenacity retido por teto upstream — commit `e395901d`), guarda de
  interpretador na suíte (commit `e5e6fe59`).

## O problema medido (por que esta missão)

O ecossistema orquestra com gates e drills, mas não mede onde o tempo vai:
retroativo 0/86 hops com 3 carimbos; prospectivo Sprint 5 com fila/execução em
1/5 hops (fonte `brief_fetched_at` não-null só ali). Sobre essa base, o
estimador reprovou precisão (F4: viés 0,449 / erro 0,551) sem que se possa
distinguir erro de modelo de erro de medição. E o ambiente carrega uma segunda
cegueira: a `.venv` do Site sustenta pacotes ad-hoc fora do lock (`uv sync`
simples removeu 44 e eles foram restaurados via `uv pip`; `--all-extras` falha
por `onnxruntime` sem wheel cp315) — o ambiente de teste não é reproduzível só
pelo lockfile.

## Fases

- **F0 Moldura (Virtus + Ars):** plano da Sprint 6 localizado/adotado ou este
  brief como moldura; critérios da Sentinela antes do F1; template prospectivo
  R2 confirmado ativo (3 campos/hop, `t_start` null declarado até fonte não-null
  existir).
- **F1 Censo de schemas e resolução (Argus + Artifex):** campo a campo, o que
  cada registro emite hoje — task/dispatch (`dispatched_at`,
  `brief_fetched_at`), eventos de worker, mailbox (`worker_done`), run-show —
  com presença medida por tipo de hop; e a resolução de interpretador por
  contexto de invocação (`.venv` do Site vs PATH vs workers xdist), incluindo
  por que uma medição targeted resolveu laya 0.5.13 sob a `.venv` na Sprint 5.
  Saída: tabela fonte→campos→semântica, com o que é carimbo de início legítimo
  nomeado (nunca dedução de checkpoint).
- **F2 Coletor de pareamento (Aeris, sob despacho da Virtus):** o template
  prospectivo vira coletor executável — linha/hop com `t_dispatch`, `t_start`
  (fonte nomeada do censo ou null declarado com código+motivo+fonte_tentada),
  `t_reply`, ids de vínculo por payload estruturado; identidade
  `fila+execução = parede` (tol ≤1s) validada pelo validador estendido. Nenhuma
  inferência sobre o retroativo.
- **F3 Reprodutibilidade de ambiente (Artifex + Sentinela):** declarar no
  repositório o conjunto mínimo reproduzível da `.venv` (extras corretos por
  grupo ou manifesto ad-hoc versionado), de modo que um clone limpo rode a suíte
  sem depender de pacotes fora do lock; o bloqueio `onnxruntime`/cp315 nomeado
  com a decisão (extra opcional fora do caminho da suíte padrão, ou pin de
  python suportado) — nunca `uv sync` simples como passo de aceite.
- **F4 Backtest vivo do estimador v1.1 (Aeris prevê / Virtus compromete / Ars
  spot-check):** sobre os hops prospectivos F1–F3 desta missão, com os fatores
  novos (dual-executor ≥1,6× provisório; tentativas em aceite repetitivo) e
  fila×execução onde a fonte entregar. Denominadores explícitos; retroativo não
  fundido; célula sem n = OOD com contagem.
- **F5 Pacote de calibração do ecossistema (Virtus consolida, Ars gateia):**
  síntese S4+S5+S6 para o portão de calibração aberto (ledger, limiar de sessões
  já atingido): o que está provado, o que segue não provado, a fila de
  observabilidade R-OBS quantificada pelo censo F1, e a recomendação sobre
  revisitar a alegação de precisão do estimador. Escrita em charter além do já
  formalizado só com veredito favorável + ordem expressa do Tier 0.

## Critérios de aceite (Sentinela publica a régua fina em F0)

- [ ] Censo fecha por fonte com presença medida de cada carimbo (n/denominador).
- [ ] Coletor ativo sobre os hops da missão: recuperabilidade prospectiva
      publicada por hop, identidade fila+exec=parede conferida onde houver os 3.
- [ ] Ambiente reproduzível: clone limpo (só lock/extras declarados) roda a
      suíte targeted sem depender dos 44 pacotes ad-hoc atuais — ou o desvio
      restante nomeado um a um com dono.
- [ ] Backtest vivo com veredito do Ars por item sobre viés/erro/anomalia/
      cobertura/fallback da régua viva (n≥5 por célula só onde houver n).
- [ ] Pacote de calibração com destino das lições S4+S5 e fila R-OBS
      repriorizada pelo censo, gateado pelo Ars.

## Guardrails (target locks)

- Escrita só em coletor/validador, templates do Aeris, relatórios desta missão
  em `reports/orca-team-test-2026-12-08/` e nos arquivos de ambiente nomeados na
  F3 (extras/pins), com teste dedicado por mudança de código.
- Zero edição retroativa nos datasets S4/S5 (erratas só como registro novo).
- Zero commit/push da equipe sem ordem expressa do Tier 0; críticos operacionais
  via Tier 1 por mailbox (guarda de permissões vigente).
- Nenhuma fonte de `t_start` por dedução: sem campo de runtime não-null,
  `t_start`/fila/execução seguem null declarados.

## Entrega (preenchida no envio da proposta)

- Proposta à Virtus: `msg_64970994db36` · ao Ars: `msg_e0ddf0fe5023`
  (2026-12-10, sem hops despachados; respostas no mailbox do remetente).
