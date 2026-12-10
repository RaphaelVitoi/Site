'use client';

/**
 * IDENTITY: Painel de Perfil Preditivo SOTA
 * PATH: src/components/simulator/panels/PredictiveProfilePanel.tsx
 * ROLE: Monitoramento das heurísticas e distorções cognitivas do ambiente.
 * PROVENIÊNCIA: consome `/api/v1/predictive`; sem perfil, declara o motivo
 * (`sem-sessao`/`sem-modelo-individual`/`indisponivel`) em vez de sumir —
 * perfil global é do operador e perfil individual não é inventado (FE-03).
 */

import { useEffect, useState } from 'react';
import { fetchJson, isAbortError } from '@/lib/client-fetch';

interface PredictiveProfile {
  'Aversão ao Risco': number;
  'Pot Entrapment': number;
  'Miopia de Payjump': number;
  'Excesso de Agressão': number;
  'Passivo Estrutural (RIO)': number;
  'Desvio de Nash': number;
}

const LABELS = {
  title: 'Perfil Preditivo',
  psiFactor: 'Fator Ψ',
} as const;

type PredictiveSource = 'nexus-operador' | 'sem-modelo-individual' | 'sem-sessao' | 'indisponivel';

export default function PredictiveProfilePanel() {
  const [profile, setProfile] = useState<PredictiveProfile | null>(null);
  const [source, setSource] = useState<PredictiveSource>('indisponivel');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const controller = new AbortController();

    async function fetchProfile() {
      try {
        // Fricção Zero: Leitura dinâmica via API Local/Proxy
        const data = await fetchJson<{ profile?: PredictiveProfile | null; source?: PredictiveSource }>(
          '/api/v1/predictive',
          {
            signal: controller.signal,
            timeoutMs: 8_000,
          },
        );
        if (!controller.signal.aborted) {
          setSource(data.source ?? 'indisponivel');
          if (data.profile) {
            setProfile(data.profile);
          }
        }
      } catch (e) {
        if (isAbortError(e)) return;
        console.error('[ENTROPIA] Falha ao carregar Perfil Preditivo', e);
      } finally {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      }
    }
    void fetchProfile();

    return () => {
      controller.abort();
    };
  }, []);

  if (loading) {
    return (
      <div className="text-accent-indigo animate-pulse rounded-3xl border border-white/5 bg-black/20 p-8 text-center font-mono text-[0.7rem] tracking-widest uppercase">
        Sincronizando Oráculo Preditivo...
      </div>
    );
  }

  if (!profile) {
    const semSessao = source === 'sem-sessao';
    return (
      <output aria-live="polite" className="block rounded-3xl border border-white/10 bg-black/20 p-8 text-center">
        <p className="text-text-muted m-0 text-[0.75rem] font-black tracking-[0.25em] uppercase">
          {semSessao ? 'Perfil Preditivo — sem sessão' : 'Perfil Preditivo — sem modelo individual'}
        </p>
        <p className="text-text-dim mx-auto mt-3 max-w-xl text-sm leading-relaxed">
          {semSessao
            ? 'Entre para ver a sua telemetria de decisões. O perfil preditivo individual é calculado apenas para a sessão autenticada.'
            : 'O modelo preditivo global é o do operador; ainda não há modelo preditivo individual treinado para esta conta. Suas decisões registradas alimentam a telemetria, sem perfil inventado.'}
        </p>
      </output>
    );
  }

  return (
    <div className="glass-panel bg-bg-panel/80 group/pred relative overflow-hidden rounded-4xl border border-white/10 p-8 shadow-2xl backdrop-blur-xl lg:p-10">
      <div className="pointer-events-none absolute top-0 right-0 p-8 opacity-5 transition-opacity group-hover/pred:opacity-10">
        <i className="fa-solid fa-brain text-accent-indigo text-8xl"></i>
      </div>

      <div className="relative z-10 mb-10 flex flex-col">
        <h2 className="text-accent-indigo-light m-0 flex items-center gap-3 text-[0.75rem] font-black tracking-[0.3em] uppercase">
          <div className="bg-accent-indigo h-2 w-2 animate-pulse rounded-full shadow-[0_0_10px_var(--accent-indigo)]" />
          {LABELS.title} &middot; <span className="text-text-muted">{LABELS.psiFactor}</span>
        </h2>
        <p className="text-text-dim m-0 mt-2 text-[0.65rem] font-medium tracking-widest uppercase">
          Modelagem Comportamental &middot; Teoria dos Sistemas
        </p>
      </div>

      <div className="relative z-10 grid grid-cols-1 gap-6 md:grid-cols-2">
        {Object.entries(profile).map(([key, value]) => {
          // Termometria de Entropia (Cores baseadas no perigo da métrica)
          let colorClass = 'bg-emerald-500 shadow-[0_0_10px_rgba(16,185,129,0.5)]';
          if (value > 0.7) colorClass = 'bg-rose-500 shadow-[0_0_10px_rgba(244,63,94,0.5)]';
          else if (value > 0.4) colorClass = 'bg-amber-500 shadow-[0_0_10px_rgba(245,158,11,0.5)]';

          return (
            <div
              key={key}
              className="flex flex-col gap-3 rounded-2xl border border-white/5 bg-black/40 p-5 transition-colors hover:bg-black/60"
            >
              <div className="flex items-center justify-between">
                <span className="text-text-muted text-[0.65rem] font-black tracking-widest uppercase">{key}</span>
                <span className="font-mono text-[0.75rem] font-black text-white">{(value * 100).toFixed(0)}%</span>
              </div>
              <div className="h-1.5 w-full overflow-hidden rounded-full bg-white/5">
                <div
                  className={`h-full rounded-full transition-all duration-1000 ease-out ${colorClass}`}
                  style={{ width: `${(value * 100).toFixed(0)}%` }}
                />
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
