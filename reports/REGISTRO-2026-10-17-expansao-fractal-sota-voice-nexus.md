---
id: REGISTRO-2026-10-17-expansao-fractal-sota-voice-nexus
tipo: registro
escopo: expansao fractal de sintese de voz neural SOTA, normalizacao fonetica de poker
  e teoria dos jogos e integracao na biblioteca
autor: Hermes Agent / Antigravity [Tier 1]
criado_em: '2026-10-17'
verificado:
  - python -m unittest tests/test_sota_voice_client.py (4 passed)
  - npm test -- useSotaSpeech.test.tsx geminiVoicePlayer.test.tsx articleVoiceNarration.test.tsx dynamic-article-status.test.tsx (9 passed, zero erros, zero warnings)
nao_verificado:
  - Auditoria de CWV via CDP 9222 (requer sessao interativa com navegador)
---


# REGISTRO — Expansao Fractal SOTA Voice Nexus & Teoria dos Jogos

## 1. Contexto e Proposito

Evolucao e transferencia fractal da tecnologia desenvolvida para os Studios SOTA (Chrome Cockpit e Nano) para o ecossistema do Site (Poker Theory, PMev, ICM e Biblioteca).

## 2. Mudancas Realizadas

1. **Engine Python (`Site/engine/sota_voice_client.py`):**
   - Conector sincrono e assincrono para o Voice Nexus Orchestrator (`127.0.0.1:9333`).
   - Normalizacao acustica de termos de poker e teoria dos jogos (ICM, chipEV, PMev, GTO, c-bet, shove, vPIP, PKO, Nash).
   - Teste unitario dedicado em `Site/tests/test_sota_voice_client.py` com 4/4 aprovados.

2. **Hook Frontend (`Site/frontend/src/components/simulator/hooks/useSotaSpeech.ts`):**
   - Despacho hibrido (Voice Nexus :9333 com fallback para SAPI local).
   - Exportacao de `cleanTextForSpeech` para reaproveitamento modular em componentes de interface.
   - Protecao contra erro de referencia SSR em SpeechSynthesisUtterance.
   - Testes unitarios em `useSotaSpeech.test.tsx` com 100% de sucesso.

3. **Componentes Frontend:**
   - `GeminiVoicePlayer.tsx`: Badge visual dinâmico do motor de sintese e higienizacao de poker.
   - `ArticleVoiceNarration.tsx`: Player compacto de narracao para artigos com velocidade variavel e equalizador animado.
   - `DynamicArticleClient.tsx`: Integracao fluida no topo dos ensaios da biblioteca.
   - Bateria de testes executada com 0 erros e 0 warnings no Jest Guard.
