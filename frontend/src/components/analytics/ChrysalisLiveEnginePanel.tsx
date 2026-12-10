'use client';

/**
 * IDENTITY: Chrysalis Live Engine (adapter) — saúde + validação de plano
 * PATH: src/components/analytics/ChrysalisLiveEnginePanel.tsx
 * ROLE: Único consumidor no dashboard da rota `/api/sota/chrysalis`:
 * GET (poll de saúde 30s) e POST `validate-plan` (formulário do operador:
 * caminho + conteúdo novo + modo; `plan` nunca muta, `accept` exige aprovação).
 */

import { useCallback, useEffect, useRef, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { fetchJson, isAbortError } from '@/lib/client-fetch';

interface ChrysalisHealth {
  status: 'ONLINE' | 'OFFLINE';
  apps_count: number;
  base_url: string;
  reason?: string;
  provenia: { fallback_used: boolean };
}

interface ChrysalisPlanResult {
  status: 'SUCCESS' | 'ERROR';
  path?: string;
  revision?: string;
  undo_id?: string;
  error?: string;
}

type ChrysalisMode = 'plan' | 'accept' | 'full';

export function ChrysalisLiveEnginePanel() {
  const [health, setHealth] = useState<ChrysalisHealth | null>(null);
  const [loading, setLoading] = useState(true);
  const mountedRef = useRef(true);
  const controllerRef = useRef<AbortController | null>(null);

  const fetchHealth = useCallback(async () => {
    controllerRef.current?.abort();
    const controller = new AbortController();
    controllerRef.current = controller;

    try {
      const json = await fetchJson<ChrysalisHealth>('/api/sota/chrysalis', {
        signal: controller.signal,
        timeoutMs: 8_000,
      });
      if (!mountedRef.current || controller.signal.aborted) return;
      setHealth(json);
    } catch (cause) {
      if (isAbortError(cause)) return;
      // Fallback gracioso
    } finally {
      if (mountedRef.current && controllerRef.current === controller) {
        setLoading(false);
      }
    }
  }, []);

  useEffect(() => {
    mountedRef.current = true;
    void fetchHealth();
    const interval = setInterval(() => {
      if (document.visibilityState === 'visible') void fetchHealth();
    }, 30000);
    return () => {
      mountedRef.current = false;
      clearInterval(interval);
      controllerRef.current?.abort();
    };
  }, [fetchHealth]);

  const [workspacePath, setWorkspacePath] = useState('');
  const [currentContent, setCurrentContent] = useState('');
  const [newContent, setNewContent] = useState('');
  const [mode, setMode] = useState<ChrysalisMode>('plan');
  const [approved, setApproved] = useState(false);
  const [validating, setValidating] = useState(false);
  const [planResult, setPlanResult] = useState<ChrysalisPlanResult | null>(null);
  const [planError, setPlanError] = useState<string | null>(null);

  const handleValidatePlan = async () => {
    setValidating(true);
    setPlanError(null);
    setPlanResult(null);
    try {
      const json = await fetchJson<ChrysalisPlanResult>('/api/sota/chrysalis', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          workspace_path: workspacePath,
          content: currentContent,
          new_content: newContent,
          mode,
          approved,
        }),
        timeoutMs: 8_000,
      });
      setPlanResult(json);
    } catch (cause) {
      if (isAbortError(cause)) return;
      setPlanError(cause instanceof Error ? cause.message : 'Falha na validação do plano.');
    } finally {
      setValidating(false);
    }
  };

  const online = health?.status === 'ONLINE';
  let statusText = 'Offline';
  if (loading) {
    statusText = 'Verificando...';
  } else if (online) {
    statusText = `Online - ${health?.apps_count ?? 0} apps`;
  }
  const statusClass = online ? 'text-accent-emerald-light' : 'text-amber-400';

  return (
    <GlassPanel className="mb-6 p-4">
      <div className="flex items-center justify-between gap-4">
        <div>
          <div className="text-text-muted mb-1 text-xs font-black tracking-widest uppercase">
            Chrysalis Live Engine (adapter)
          </div>
          <div className={`text-sm font-bold ${statusClass}`}>{statusText}</div>
          {health?.reason ? <div className="text-text-muted mt-1 text-xs">{health.reason}</div> : null}
        </div>
        <button
          type="button"
          onClick={() => void fetchHealth()}
          className="text-text-muted hover:text-text-bright text-xs font-bold transition-colors"
        >
          Atualizar
        </button>
      </div>

      {/* Validação de plano (POST validate-plan): o verbo já existia na rota;
          este formulário é o seu consumidor de produto no dashboard. */}
      <form
        className="mt-4 border-t border-white/10 pt-4"
        onSubmit={(e) => {
          e.preventDefault();
          void handleValidatePlan();
        }}
      >
        <div className="text-text-muted mb-3 text-xs font-black tracking-widest uppercase">
          Validar plano de alteração
        </div>
        <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
          <div className="flex flex-col gap-1">
            <label className="text-text-muted text-xs font-bold" htmlFor="chrysalis-path">
              Caminho no workspace
            </label>
            <input
              id="chrysalis-path"
              type="text"
              value={workspacePath}
              onChange={(e) => setWorkspacePath(e.target.value)}
              placeholder="docs/plano.md"
              className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-sm text-white"
            />
          </div>
          <div className="flex flex-col gap-1">
            <label className="text-text-muted text-xs font-bold" htmlFor="chrysalis-mode">
              Modo
            </label>
            <select
              id="chrysalis-mode"
              value={mode}
              onChange={(e) => setMode(e.target.value as ChrysalisMode)}
              className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-sm text-white"
            >
              <option value="plan">plan (somente leitura)</option>
              <option value="accept">accept (exige aprovação)</option>
              <option value="full">full</option>
            </select>
          </div>
          <div className="flex flex-col gap-1">
            <label className="text-text-muted text-xs font-bold" htmlFor="chrysalis-current">
              Conteúdo atual
            </label>
            <textarea
              id="chrysalis-current"
              value={currentContent}
              onChange={(e) => setCurrentContent(e.target.value)}
              rows={3}
              className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-sm text-white"
            />
          </div>
          <div className="flex flex-col gap-1">
            <label className="text-text-muted text-xs font-bold" htmlFor="chrysalis-new-content">
              Novo conteúdo
            </label>
            <textarea
              id="chrysalis-new-content"
              value={newContent}
              onChange={(e) => setNewContent(e.target.value)}
              rows={3}
              className="rounded-lg border border-white/10 bg-slate-950/70 px-3 py-2 font-mono text-sm text-white"
            />
          </div>
        </div>
        <div className="mt-3 flex items-center gap-4">
          <div className="flex items-center gap-2">
            <input
              id="chrysalis-approved"
              type="checkbox"
              checked={approved}
              onChange={(e) => setApproved(e.target.checked)}
            />
            <label className="text-text-muted text-xs font-bold" htmlFor="chrysalis-approved">
              Aprovado pelo operador
            </label>
          </div>
          <button
            type="submit"
            disabled={validating || !workspacePath.trim() || !newContent.trim()}
            className="text-text-bright rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 text-xs font-bold uppercase transition-colors hover:bg-white/10 disabled:opacity-40"
          >
            {validating ? 'Validando...' : 'Validar plano'}
          </button>
        </div>
        {planError && (
          <div className="mt-3 rounded-lg border border-rose-500/40 bg-rose-950/40 p-3 text-xs text-rose-300">
            {planError}
          </div>
        )}
        {planResult?.status === 'SUCCESS' && (
          <div className="mt-3 rounded-lg border border-emerald-500/30 bg-emerald-950/30 p-3 font-mono text-xs text-emerald-200">
            <span className="block">Plano válido: {planResult.path}</span>
            <span className="block">revision: {planResult.revision}</span>
            <span className="block">undo_id: {planResult.undo_id}</span>
          </div>
        )}
      </form>
    </GlassPanel>
  );
}
