# Task Sprint 5 (proposta) — Contrato laya 0.6 + suíte determinística + piloto prospectivo + formalização

- Preparada por: Tinsel Alpha Free (Tier 1b), por direção do Tier 0 (2026-12-10)
  — a maior dificuldade até aqui, proporcional à capacidade SOTA demonstrada na
  Sprint 4 (86 hops retroativos + drill em ~11min de relógio, zero anomalias).
- Estado: **proposta pronta para nomeação** (Virtus nomeia, Ars enquadra no
  plano da Sprint 5 e gateia). Nenhum hop despachado por este brief.
- Pré-condição F0: template prospectivo do Aeris ativo (residual da Sprint 4 — 3
  carimbos por hop daqui em diante, protocolo no processo-log).

## Por que é a maior dificuldade até aqui

Quatro eixos acoplados, cada um com uma armadilha conhecida: (1) **contrato
ambíguo código×teste×ambiente** — o teste exige `laya 0.6.` mas o ambiente
resolve 0.5.13; corrigir o lado errado é fácil e errado; (2) **determinismo de
suíte sob xdist** — a mesma árvore falhou o laya numa medição, passou em duas
medições integrais de hook, e sofreu freeze de 99s numa terceira: causa-raiz ou
sintoma, a decidir com medição (buckets/outliers do `suite_verde`); (3)
**primeiro dataset prospectivo limpo** — os hops desta missão nascem com
dispatch+início+reply registrados, exercitando fila×execução reais pela primeira
vez; (4) **decisão constitucional** — o pacote de formalização do
estimador-consultor + vice-liderança em charter, que exige o backtest vivo desta
missão como evidência, não a retroativa (reprovada por observabilidade, não pelo
estimador).

## Evidência de partida (medida pelo Tier 1, 2026-12-10)

- `llm/laya_bridge.py:89-96`: `get_laya_version()` retorna a versão do pacote
  instalado via `importlib.metadata` (fallback `"0.5.4"`).
- `tests/test_laya_bridge.py:318-335`: exige versão `0.6.` **e** exercita
  `compute_jev_confidence`/`laya_shortlist_choice` — funções repo-nativas
  (`llm/laya_bridge.py:1402/1421`), ou seja, o teste mistura contrato de
  ambiente (versão do pacote) com contrato de feature do repo.
- Contrato declarado: `laya>=0.6.0` em `pyproject.toml:104` e
  `requirements.txt:39`.
- Ambiente medido: metadata resolveu **0.5.13** na corrida targeted (falhou) e o
  teste passou nas duas medições integrais de hook seguintes — assinatura de
  resolução dependente de contexto (venv/path/worker), a isolar na F1.

## Fases

- **F0 Moldura (Virtus + Ars):** plano da Sprint 5 localizado/adotado ou este
  brief como moldura; critérios de aceite da Sentinela publicados antes do F1;
  template prospectivo do Aeris confirmado ativo (3 carimbos/hop).
- **F1 Diagnóstico do contrato (Argus + Artifex):** inventário com hashes —
  todas as resoluções de `laya` por ambiente/worker (`.venv` vs sistema,
  `sys.path` efetivo sob xdist), quem declara/instala o pin, histórico git do
  par teste/código (quando o 0.6 virou expectativa e por quê). Saída: hipótese
  arbitrada com fonte primária — ambiente atrasado, teste adiantado, ou
  resolução sombreada — e o lado correto da correção nomeado. Impasse sobe ao
  Ars pela consulta direta registrada.
- **F2 Correção no lado certo (Artifex, TDD):** vermelho-antes com o teste que
  falha pela causa isolada na F1; correção mínima no lado arbitrado (ambiente/
  pin, ou contrato do teste para versionar feature do repo sem depender de
  metadata, ou código — nunca os três por precaução). Zero toque fora do
  contrato laya identificado.
- **F3 Determinismo da suíte (Artifex + Sentinela):** reproduzir a
  não-determinismo (laya sob xdist; freeze da cauda via `buckets`/`outliers` do
  `suite_verde`) e eliminá-la na causa — ordem de teste, estado global, recurso
  concorrente (CDP/perfil), o que a medição mostrar. Aceite: **duas corridas
  integrais consecutivas verdes** + targeted verde, com os 6 skips atuais
  declarados nome a nome (nunca contar skip como aprovação).
- **F4 Piloto prospectivo (todos os hops F1–F3):** o Aeris prevê cada hop vivo
  com os 3 carimbos sendo coletados (template prospectivo R2; fila×execução só
  com fonte de `t_start` não-null — medida no R2: `started_at` ausente e
  `brief_fetched_at` null nas fontes conferidas, senão parede declarada); a
  Virtus compromete com `motivo_divergencia` quando divergir. Tabela
  previsto×compromisso×real com fila×execução separados — o primeiro backtest
  limpo do estimador.
- **F5 Pacote de formalização (Virtus consolida, Ars gateia):** proposta de
  escrita em charter (`fractal-delegation` §12 + T20 regra 7) do
  estimador-consultor e da vice-liderança (§2.1), com a evidência F4 viva +
  retroativo reprovado por observabilidade, **ou** reprovação fundamentada do
  pacote. Inclui a fila de requisitos de observabilidade do runtime
  (`observability-runtime-asks-2026-12-10.md`) como insumo, sem implementá-los.

## Critérios de aceite (Sentinela publica a régua fina em F0)

- [ ] Causa do contrato laya isolada por ambiente/worker, com a correção no lado
      arbitrado e o teste 060 verde determinístico (repetição medida).
- [ ] Duas suítes integrais consecutivas verdes; freeze da cauda explicado ou
      reproduzido sob controle — nenhum verde por cache sem medição nova.
- [ ] Dataset prospectivo com os 3 campos de carimbo registrados por hop nos
      hops F1–F3 (`t_start` null declarado enquanto o runtime não expuser fonte
      não-null) e tabela declarado×real publicada.
- [ ] Pacote de formalização com veredito do Ars por item (aprova/reprova a
      escrita em charter), incluindo o destino das lições da Sprint 4.

## Guardrails (target locks)

- Escrita só nos arquivos do contrato laya arbitrado na F1, testes dedicados,
  relatórios desta missão em `reports/orca-team-test-2026-12-08/` e memórias.
- Zero edição em código alheio ao contrato, no design v1.4/commitado ou no T20.
- Zero commit/push da equipe sem ordem expressa do Tier 0; entrega por envelope
  com diffs/hashes por hop.
- Sem servidor novo nem derrubada de listener: suíte mede no ambiente dado;
  perfil CDP fallback continua declarado como não-equivalente ao Measure.

## Entrega (preenchida no envio da proposta)

- Proposta à Virtus: `msg_7c0f87e8e80c` · ao Ars: `msg_e649f81b400e`
  (2026-12-10, sem hops despachados; o envelope à Virtus carrega também o
  residual R2 — template prospectivo do Aeris — para despacho dela).
