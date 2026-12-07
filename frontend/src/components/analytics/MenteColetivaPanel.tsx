'use client';

import Link from 'next/link';
import { useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { ROUTES } from '@/constants/routes';

type ActivePanelTab = 'rag' | 'predict';
type RagPersona = 'oracle' | 'villain' | 'simulator' | 'psychologist';
type QuestionType = 'choice' | 'score' | 'noul';

interface RagSystem1Signal {
  readonly idioma?: string;
  readonly script?: string;
  readonly nao_latin_fraction_pct?: number;
  readonly provenia?: {
    readonly engine_id?: string;
    readonly implementation_level?: string;
    readonly weights_loaded?: boolean;
  };
}

interface RagResultState {
  readonly status: 'idle' | 'loading' | 'unauthorized' | 'error' | 'answer' | 'context-only';
  readonly answer?: string;
  readonly context?: string;
  readonly system1?: RagSystem1Signal | null;
  readonly message?: string;
}

interface LayaPredictResult {
  readonly status: string;
  readonly simulation?: boolean;
  readonly error?: string;
  readonly prediction?: {
    readonly choice?: string;
    readonly noul?: number;
    readonly score?: number;
    readonly confidence?: number;
    readonly latency_ms?: number;
    readonly model_used?: string;
    readonly device?: string;
    readonly n_tokens?: number;
    readonly provenia?: {
      readonly engine_id?: string;
      readonly implementation_level?: string;
      readonly weights_loaded?: boolean;
      readonly fallback_used?: boolean;
    };
  };
}

const PERSONAS: readonly { id: RagPersona; label: string; desc: string }[] = [
  { id: 'oracle', label: 'Oráculo Chico', desc: 'Síntese SOTA direta e conclusiva com RAG' },
  { id: 'villain', label: 'Vilão High Stakes', desc: 'Pressão máxima focada em erros de Risk Premium' },
  { id: 'simulator', label: 'IA Dealer', desc: 'Simulação narrativa + Alpha / MDF / RP' },
  { id: 'psychologist', label: 'Psicólogo Clínico', desc: 'Diagnóstico de Tilt, ego e Death Zone' },
];

export function MenteColetivaPanel() {
  const [activeTab, setActiveTab] = useState<ActivePanelTab>('rag');

  // Tab 1: RAG Oracle state
  const [persona, setPersona] = useState<RagPersona>('oracle');
  const [scenarioContext, setScenarioContext] = useState('FT 6-max · BTN 28bb vs BB CL 62bb · BF=1.85');
  const [prompt, setPrompt] = useState('');
  const [ragResult, setRagResult] = useState<RagResultState>({ status: 'idle' });

  // Tab 2: Laya S1 Predict state
  const [layaStateText, setLayaStateText] = useState(
    'Bubble FT 5-max: Hero CO 19bb vs BTN CL 55bb, BF=2.1, pot 4.5bb, call 2.2bb.',
  );
  const [questionType, setQuestionType] = useState<QuestionType>('choice');
  const [predictLoading, setPredictLoading] = useState(false);
  const [predictResult, setPredictResult] = useState<LayaPredictResult | null>(null);
  const [predictError, setPredictError] = useState<string | null>(null);

  const handleRagSubmit = async (e: React.SubmitEvent<HTMLFormElement>) => {
    e.preventDefault();
    const cleanPrompt = prompt.trim();
    if (!cleanPrompt) {
      setRagResult({ status: 'error', message: 'Digite uma pergunta para consultar a Mente Coletiva.' });
      return;
    }

    setRagResult({ status: 'loading' });
    try {
      const res = await fetch('/api/v1/rag', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          prompt: cleanPrompt,
          scenarioContext: scenarioContext.trim(),
          mode: persona,
        }),
        cache: 'no-store',
      });

      const json = (await res.json().catch(() => ({}))) as {
        success?: boolean;
        answer?: string;
        context?: string;
        system1?: RagSystem1Signal | null;
        error?: string;
      };

      if (res.status === 401) {
        setRagResult({
          status: 'unauthorized',
          message: json.error || 'Acesso Negado: faça login para consultar o RAG autenticado.',
        });
        return;
      }

      if (!res.ok || !json.success) {
        setRagResult({
          status: 'error',
          message: json.error || `Falha HTTP ${res.status} ao consultar /api/v1/rag.`,
        });
        return;
      }

      if (json.answer) {
        setRagResult({
          status: 'answer',
          answer: json.answer,
          ...(json.system1 !== undefined ? { system1: json.system1 } : {}),
        });
        return;
      }

      setRagResult({
        status: 'context-only',
        context: json.context || '',
        system1: json.system1 ?? null,
        message: 'Síntese LLM suspensa (modo RAW sem chave ou sem sinal System-1 local) — contexto RAG preservado.',
      });
    } catch {
      setRagResult({ status: 'error', message: 'Erro de rede ao conectar em /api/v1/rag.' });
    }
  };

  const handlePredictSubmit = async (e: React.SubmitEvent<HTMLFormElement>) => {
    e.preventDefault();
    setPredictLoading(true);
    setPredictError(null);
    try {
      const res = await fetch('/api/sota/laya/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          state: layaStateText.trim(),
          questions: {
            spot_eval: {
              type: questionType,
              instructions: 'Avaliar pressão de risco e complexidade estrutural do spot.',
            },
          },
        }),
        cache: 'no-store',
      });
      const json = (await res
        .json()
        .catch(() => ({ status: 'ERROR', error: 'Resposta inválida' }))) as LayaPredictResult;
      if (!res.ok || json.status !== 'SUCCESS') {
        setPredictResult(null);
        setPredictError(json.error || `Falha HTTP ${res.status} em /api/sota/laya/predict.`);
      } else {
        setPredictResult(json);
      }
    } catch {
      setPredictResult(null);
      setPredictError('Erro de rede ao consultar /api/sota/laya/predict.');
    } finally {
      setPredictLoading(false);
    }
  };

  return (
    <div className="sota-container flex flex-col gap-8">
      <nav aria-label="Modos da Mente Coletiva e Laya" className="flex flex-wrap items-center justify-center gap-2">
        <button
          type="button"
          aria-pressed={activeTab === 'rag'}
          onClick={() => setActiveTab('rag')}
          className={`flex items-center gap-2 rounded-full border px-4 py-2 text-xs font-black tracking-wider uppercase transition-all ${
            activeTab === 'rag'
              ? 'border-accent-indigo/50 bg-accent-indigo-surface text-white'
              : 'text-text-muted border-white/10 bg-white/5 hover:text-white'
          }`}
        >
          <i className="fa-solid fa-brain text-xs" aria-hidden="true" />
          <span>Oráculo RAG (4 Personas)</span>
        </button>

        <button
          type="button"
          aria-pressed={activeTab === 'predict'}
          onClick={() => setActiveTab('predict')}
          className={`flex items-center gap-2 rounded-full border px-4 py-2 text-xs font-black tracking-wider uppercase transition-all ${
            activeTab === 'predict'
              ? 'border-accent-indigo/50 bg-accent-indigo-surface text-white'
              : 'text-text-muted border-white/10 bg-white/5 hover:text-white'
          }`}
        >
          <i className="fa-solid fa-bolt text-xs" aria-hidden="true" />
          <span>Preditor Laya System-1</span>
        </button>
      </nav>

      {activeTab === 'rag' && (
        <GlassPanel className="border-white/10 p-6 sm:p-8">
          <div className="mb-6">
            <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
              Consulta Semântica à Mente Coletiva (`/api/v1/rag`)
            </h2>
            <p className="text-text-muted m-0 mt-1 text-sm">
              Recupera fragmentos indexados com sinal System-1 Laya e gera resposta contextualizada conforme a persona.
            </p>
          </div>

          <form onSubmit={(e) => void handleRagSubmit(e)} className="space-y-5">
            <div className="grid grid-cols-1 gap-3 sm:grid-cols-2 lg:grid-cols-4">
              {PERSONAS.map((p) => {
                const selected = persona === p.id;
                return (
                  <button
                    key={p.id}
                    type="button"
                    aria-pressed={selected}
                    onClick={() => setPersona(p.id)}
                    className={`rounded-xl border p-3 text-left transition-all ${
                      selected
                        ? 'border-accent-indigo/50 bg-accent-indigo-surface text-white'
                        : 'text-text-muted border-white/10 bg-slate-950/60 hover:text-white'
                    }`}
                  >
                    <div className="text-xs font-black uppercase">{p.label}</div>
                    <div className="mt-1 text-[11px] opacity-85">{p.desc}</div>
                  </button>
                );
              })}
            </div>

            <label className="flex flex-col gap-1.5 font-mono text-xs">
              <span className="text-text-muted uppercase">Cenário Ativo (Opcional)</span>
              <input
                type="text"
                value={scenarioContext}
                onChange={(e) => setScenarioContext(e.target.value)}
                className="rounded-xl border border-white/10 bg-slate-950/70 px-4 py-2.5 text-white"
              />
            </label>

            <label className="flex flex-col gap-1.5 font-mono text-xs">
              <span className="text-text-muted uppercase">Pergunta (máx. 3000 caracteres)</span>
              <textarea
                rows={4}
                maxLength={3000}
                value={prompt}
                onChange={(e) => setPrompt(e.target.value)}
                placeholder="Ex.: Como o Risk Advantage altera a defesa do BB vs BTN 40bb em Mesa Final?"
                className="rounded-xl border border-white/10 bg-slate-950/70 p-4 text-sm text-white"
              />
            </label>

            <button
              type="submit"
              disabled={ragResult.status === 'loading'}
              className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex items-center gap-2 rounded-full border border-white/15 px-6 py-2.5 text-xs font-black tracking-widest text-white uppercase transition-colors disabled:opacity-50"
            >
              <i className="fa-solid fa-brain text-xs" aria-hidden="true" />
              <span>{ragResult.status === 'loading' ? 'Consultando...' : 'Consultar Mente Coletiva'}</span>
            </button>
          </form>

          {ragResult.status === 'unauthorized' && (
            <div className="mt-6 flex flex-col items-start justify-between gap-3 rounded-xl border border-amber-400/30 bg-amber-500/15 p-4 sm:flex-row sm:items-center">
              <p className="m-0 font-mono text-xs text-amber-100">{ragResult.message}</p>
              <Link
                href={ROUTES.AUTH.LOGIN}
                className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex items-center gap-2 rounded-full border border-white/15 px-4 py-1.5 font-mono text-xs font-bold text-white uppercase"
              >
                <i className="fa-solid fa-right-to-bracket text-xs" aria-hidden="true" />
                <span>Entrar</span>
              </Link>
            </div>
          )}

          {ragResult.status === 'error' && (
            <div className="mt-6 rounded-xl border border-rose-400/30 bg-rose-500/15 p-4 font-mono text-xs text-rose-100">
              {ragResult.message}
            </div>
          )}

          {ragResult.status === 'answer' && (
            <div className="mt-6 space-y-4 rounded-2xl border border-white/10 bg-slate-950/70 p-5">
              {ragResult.system1 && (
                <div className="flex flex-wrap gap-2 font-mono text-[10px]">
                  <span className="rounded-full border border-emerald-400/30 bg-emerald-500/15 px-3 py-0.5 text-emerald-200 uppercase">
                    System-1: {ragResult.system1.provenia?.engine_id ?? 'laya'}
                  </span>
                  <span className="text-text-muted rounded-full border border-white/10 bg-white/5 px-3 py-0.5">
                    idioma={ragResult.system1.idioma ?? 'n/a'} · weights=
                    {ragResult.system1.provenia?.weights_loaded ? 'true' : 'false'}
                  </span>
                </div>
              )}
              <div className="text-sm leading-relaxed whitespace-pre-wrap text-white">{ragResult.answer}</div>
            </div>
          )}

          {ragResult.status === 'context-only' && (
            <div className="mt-6 space-y-3 rounded-2xl border border-amber-400/30 bg-amber-500/10 p-5">
              <p className="m-0 font-mono text-xs text-amber-200">{ragResult.message}</p>
              <pre className="text-text-muted m-0 max-h-80 overflow-y-auto font-mono text-xs whitespace-pre-wrap">
                {ragResult.context || 'Contexto vazio retornado pelo backend.'}
              </pre>
            </div>
          )}
        </GlassPanel>
      )}

      {activeTab === 'predict' && (
        <GlassPanel className="border-white/10 p-6 sm:p-8">
          <div className="mb-6">
            <h2 className="m-0 text-xl font-black tracking-tight text-white uppercase">
              Inferência Direta Laya System-1 (`/api/sota/laya/predict`)
            </h2>
            <p className="text-text-muted m-0 mt-1 text-sm">
              Dispara avaliação não-autorregressiva com contrato de proveniência §4 explícito (GPU `:8192` ou simulação
              TS edge).
            </p>
          </div>

          <form onSubmit={(e) => void handlePredictSubmit(e)} className="space-y-4">
            <label className="flex flex-col gap-1.5 font-mono text-xs">
              <span className="text-text-muted uppercase">Estado / Spot de Entrada</span>
              <textarea
                rows={3}
                value={layaStateText}
                onChange={(e) => setLayaStateText(e.target.value)}
                className="rounded-xl border border-white/10 bg-slate-950/70 p-3.5 text-sm text-white"
              />
            </label>

            <div className="flex flex-wrap items-end gap-4">
              <label className="flex flex-col gap-1 font-mono text-xs">
                <span className="text-text-muted uppercase">Tipo de Questão</span>
                <select
                  value={questionType}
                  onChange={(e) => setQuestionType(e.target.value as QuestionType)}
                  className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 text-white"
                >
                  <option value="choice">choice (simple / complex)</option>
                  <option value="score">score [0..1]</option>
                  <option value="noul">noul entropy</option>
                </select>
              </label>

              <button
                type="submit"
                disabled={predictLoading}
                className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex items-center gap-2 rounded-full border border-white/15 px-6 py-2.5 text-xs font-black tracking-widest text-white uppercase transition-colors disabled:opacity-50"
              >
                <i className="fa-solid fa-bolt text-xs" aria-hidden="true" />
                <span>{predictLoading ? 'Executando...' : 'Executar Laya Predict'}</span>
              </button>
            </div>
          </form>

          {predictError && (
            <div className="mt-6 rounded-xl border border-rose-400/30 bg-rose-500/15 p-4 font-mono text-xs text-rose-100">
              {predictError}
            </div>
          )}

          {predictResult?.prediction && (
            <div className="mt-6 space-y-4 rounded-2xl border border-white/10 bg-slate-950/70 p-5 font-mono text-xs">
              <div className="flex flex-wrap items-center gap-2">
                <span
                  className={`rounded-full border px-3 py-0.5 text-[10px] font-bold uppercase ${
                    predictResult.simulation
                      ? 'border-amber-400/30 bg-amber-500/15 text-amber-200'
                      : 'border-emerald-400/30 bg-emerald-500/15 text-emerald-200'
                  }`}
                >
                  {predictResult.simulation ? 'Simulação TS Edge §4' : 'Microserviço Laya GPU :8192'}
                </span>
                <span className="text-text-muted">
                  engine={predictResult.prediction.provenia?.engine_id ?? 'n/a'} · weights_loaded=
                  {String(predictResult.prediction.provenia?.weights_loaded ?? false)}
                </span>
              </div>

              <dl className="grid grid-cols-2 gap-4 sm:grid-cols-4">
                <div>
                  <dt className="text-text-muted uppercase">Choice</dt>
                  <dd className="text-base font-black text-white uppercase">
                    {predictResult.prediction.choice ?? '—'}
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted uppercase">NouL / Score</dt>
                  <dd className="text-base font-black text-emerald-200">
                    {predictResult.prediction.noul?.toFixed(4) ?? '—'}
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted uppercase">Confiança</dt>
                  <dd className="text-base font-black text-white">
                    {predictResult.prediction.confidence !== undefined
                      ? `${(predictResult.prediction.confidence * 100).toFixed(1)}%`
                      : '—'}
                  </dd>
                </div>
                <div>
                  <dt className="text-text-muted uppercase">Latência</dt>
                  <dd className="text-base font-black text-cyan-200">
                    {predictResult.prediction.latency_ms ?? '—'} ms
                  </dd>
                </div>
              </dl>
            </div>
          )}
        </GlassPanel>
      )}
    </div>
  );
}
