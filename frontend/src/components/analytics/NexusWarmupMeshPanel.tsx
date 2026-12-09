'use client';

/**
 * IDENTITY: Painel de Ativação, Warmup & Malha de Motores
 * PATH: src/components/analytics/NexusWarmupMeshPanel.tsx
 * ROLE: Único consumidor no dashboard da rota `/api/sota/nexus-mesh` —
 * escaneia os nós da malha (poll 15s) e dispara as ações de warmup que
 * cada nó declara (`actionType/actionLabel`), com feedback ao operador.
 */

import { useCallback, useEffect, useRef, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import type { EcosystemNode } from '@/app/api/sota/nexus-mesh/route';
import { fetchJson, isAbortError } from '@/lib/client-fetch';

interface MeshApiResponse {
  timestamp: string;
  scanLatencyMs: number;
  totalNodes: number;
  activeNodes: number;
  homeostasisRate: number;
  nodes: EcosystemNode[];
}

export function NexusWarmupMeshPanel() {
  const [data, setData] = useState<MeshApiResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [actionLoading, setActionLoading] = useState<string | null>(null);
  const [feedback, setFeedback] = useState<{ message: string; type: 'success' | 'error' } | null>(null);
  const [showGuide, setShowGuide] = useState(false);
  const mountedRef = useRef(true);
  const pollControllerRef = useRef<AbortController | null>(null);
  const actionControllerRef = useRef<AbortController | null>(null);

  const fetchMeshStatus = useCallback(async () => {
    pollControllerRef.current?.abort();
    const controller = new AbortController();
    pollControllerRef.current = controller;

    try {
      const json = await fetchJson<MeshApiResponse>('/api/sota/nexus-mesh', {
        signal: controller.signal,
        timeoutMs: 12_000,
        fallbackError: 'Falha ao consultar malha',
      });
      if (!mountedRef.current || controller.signal.aborted) return;
      setData(json);
    } catch (cause) {
      if (isAbortError(cause)) return;
      // Fallback gracioso mantendo integridade visual
    } finally {
      if (mountedRef.current && pollControllerRef.current === controller) {
        setLoading(false);
      }
    }
  }, []);

  useEffect(() => {
    mountedRef.current = true;
    void fetchMeshStatus();
    const interval = setInterval(() => {
      if (document.visibilityState === 'visible') {
        void fetchMeshStatus();
      }
    }, 15000);
    return () => {
      mountedRef.current = false;
      clearInterval(interval);
      pollControllerRef.current?.abort();
      actionControllerRef.current?.abort();
    };
  }, [fetchMeshStatus]);

  const executeAction = async (actionType: string, nodeId: string) => {
    actionControllerRef.current?.abort();
    const controller = new AbortController();
    actionControllerRef.current = controller;

    setActionLoading(nodeId);
    setFeedback(null);
    try {
      const result = await fetchJson<{ success?: boolean; message?: string; error?: string; status?: string }>(
        '/api/sota/nexus-mesh',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ action: actionType }),
          signal: controller.signal,
          timeoutMs: 30_000,
          fallbackError: 'Falha ao executar acao',
        },
      );
      if (!result.success) {
        throw new Error(result.error || 'Falha ao executar acao');
      }
      if (!mountedRef.current || controller.signal.aborted) return;
      setFeedback({
        message: result.message || result.status || 'Acao executada com louvor na malha.',
        type: 'success',
      });
      await fetchMeshStatus();
    } catch (err: unknown) {
      if (!mountedRef.current || isAbortError(err)) return;
      setFeedback({
        message: err instanceof Error ? err.message : 'Falha na operacao de warmup',
        type: 'error',
      });
    } finally {
      if (mountedRef.current && actionControllerRef.current === controller) {
        setActionLoading(null);
      }
    }
  };

  const getStatusBadge = (status: EcosystemNode['status']) => {
    switch (status) {
      case 'ACTIVE':
        return (
          <span className="inline-flex items-center gap-1.5 rounded-full border border-emerald-500/30 bg-emerald-500/10 px-2.5 py-0.5 text-xs font-semibold text-emerald-400">
            <span className="h-1.5 w-1.5 animate-pulse rounded-full bg-emerald-400" />
            <span>Ativo</span>
          </span>
        );
      case 'STANDBY':
        return (
          <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-500/30 bg-amber-500/10 px-2.5 py-0.5 text-xs font-semibold text-amber-300">
            <span className="h-1.5 w-1.5 rounded-full bg-amber-400" />
            <span>Standby</span>
          </span>
        );
      default:
        return (
          <span className="inline-flex items-center gap-1.5 rounded-full border border-rose-500/30 bg-rose-500/10 px-2.5 py-0.5 text-xs font-semibold text-rose-300">
            <span className="h-1.5 w-1.5 rounded-full bg-rose-400" />
            <span>Offline</span>
          </span>
        );
    }
  };

  return (
    <GlassPanel className="border-accent-indigo/30 relative mb-8 overflow-hidden p-6 md:p-8">
      {/* Background Accent Glow */}
      <div className="bg-accent-indigo/10 pointer-events-none absolute top-0 right-0 -mt-20 -mr-20 h-96 w-96 rounded-full blur-3xl" />

      {/* Header */}
      <div className="relative z-10 flex flex-col justify-between gap-4 border-b border-white/10 pb-6 md:flex-row md:items-center">
        <div>
          <div className="mb-1 flex items-center gap-2">
            <span className="rounded border border-cyan-500/30 bg-cyan-500/20 px-2 py-0.5 text-[10px] font-black tracking-widest text-cyan-300 uppercase">
              Nexus SOTA v8.0 GOLD
            </span>
            <span className="text-text-muted text-xs">Escaneamento em {data?.scanLatencyMs ?? 0}ms</span>
          </div>
          <h2 className="m-0 flex items-center gap-2 text-xl font-black tracking-tight text-white md:text-2xl">
            <i className="fa-solid fa-server text-lg text-cyan-400" />
            <span>Painel de Ativação, Warmup & Malha de Motores</span>
          </h2>
          <p className="text-text-muted mt-1 mb-0 text-xs md:text-sm">
            Controle integrado de serviços, aceleração de VRAM no Ollama, percepção multimodal e inspeção CDP em tempo
            real.
          </p>
        </div>

        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={() => setShowGuide(!showGuide)}
            className="text-text-muted flex items-center gap-1.5 rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 text-xs font-medium transition-all hover:border-white/20 hover:text-white"
          >
            <i className="fa-solid fa-circle-question text-cyan-400" />
            <span>{showGuide ? 'Ocultar Guia' : 'Guia Didático'}</span>
          </button>

          <button
            type="button"
            onClick={() => void fetchMeshStatus()}
            disabled={loading}
            className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active border-accent-indigo/40 text-accent-indigo-light flex items-center gap-2 rounded-lg border px-3.5 py-1.5 text-xs font-semibold transition-all"
          >
            <i className={`fa-solid fa-arrows-rotate text-xs ${loading ? 'animate-spin' : ''}`} />
            <span>Sincronizar Malha</span>
          </button>
        </div>
      </div>

      {/* Feedback Alert */}
      {feedback ? (
        <div
          className={`mt-4 flex items-center justify-between gap-3 rounded-xl border p-3 text-xs font-medium ${
            feedback.type === 'success'
              ? 'border-emerald-500/30 bg-emerald-500/10 text-emerald-200'
              : 'border-rose-500/30 bg-rose-500/10 text-rose-200'
          }`}
        >
          <div className="flex items-center gap-2">
            <i
              className={`fa-solid ${
                feedback.type === 'success'
                  ? 'fa-circle-check text-emerald-400'
                  : 'fa-triangle-exclamation text-rose-400'
              }`}
            />
            <span>{feedback.message}</span>
          </div>
          <button type="button" onClick={() => setFeedback(null)} className="text-white/60 hover:text-white">
            <i className="fa-solid fa-xmark text-sm" />
          </button>
        </div>
      ) : null}

      {/* Didactic Guide Box */}
      {showGuide ? (
        <div className="text-text-muted mt-4 space-y-2 rounded-xl border border-cyan-500/20 bg-slate-900/80 p-4 text-xs">
          <div className="flex items-center gap-2 text-sm font-bold text-cyan-300">
            <i className="fa-solid fa-book-open text-xs" />
            <span>Didática da Topologia do Ecossistema Nexus</span>
          </div>
          <p className="m-0 leading-relaxed">
            • <strong>Ollama VRAM (11434):</strong> Carrega os modelos neurais locais (ex:{' '}
            <code>qwen-code-surgical</code>) na GPU. O aquecimento prévio elimina o atraso de carregamento de ~35
            segundos, permitindo inferência cirúrgica em &lt; 2s para os subagentes.
          </p>
          <p className="m-0 leading-relaxed">
            • <strong>Chrome DevTools CDP (9222/9223):</strong> Conecta os agentes diretamente à árvore de
            acessibilidade do navegador e aos testes de Core Web Vitals e A11y em tempo real.
          </p>
          <p className="m-0 leading-relaxed">
            • <strong>Gateways MCP Compartilhados (8933/8931):</strong> Centralizam em HTTP SSE os servidores MCP locais
            (Exa, Neon, Jules, Playwright), mantidos de forma resiliente via Windows Task Scheduler.
          </p>
          <p className="m-0 leading-relaxed">
            • <strong>Percepção Multimodal &amp; DuckDB:</strong> Captura frames de tela ultrawide (3440x1440) em 30ms
            com anotação Set-of-Mark em 11ms, alimentando a memória analítica epêmera sem sobrecarga.
          </p>
        </div>
      ) : null}

      {/* Nodes Grid */}
      <div className="mt-6 grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3">
        {(data?.nodes || []).map((node) => {
          const isActing = actionLoading === node.id;
          return (
            <div
              key={node.id}
              className="flex flex-col justify-between rounded-xl border border-white/10 bg-slate-900/60 p-4 transition-all duration-200 hover:border-white/20"
            >
              <div>
                <div className="mb-2 flex items-start justify-between gap-2">
                  <div>
                    <span className="text-text-muted font-mono text-[10px] font-bold tracking-wider uppercase">
                      {node.protocol} • Porta {node.port}
                    </span>
                    <h3 className="m-0 mt-0.5 flex items-center gap-1.5 text-sm font-bold text-white">{node.name}</h3>
                  </div>
                  {getStatusBadge(node.status)}
                </div>

                <p className="text-text-muted mb-3 line-clamp-2 text-xs leading-relaxed">{node.role}</p>

                <div className="mb-3 rounded-lg border border-white/5 bg-black/30 p-2.5 font-mono text-[11px] wrap-break-word text-cyan-200/90">
                  {node.details}
                </div>
              </div>

              {node.actionAvailable ? (
                <button
                  type="button"
                  onClick={() => executeAction(node.actionType || '', node.id)}
                  disabled={isActing}
                  className="flex w-full items-center justify-center gap-2 rounded-lg border border-cyan-500/30 bg-slate-800 px-3 py-1.5 text-xs font-semibold text-cyan-300 transition-all hover:bg-slate-700 hover:text-white"
                >
                  {isActing ? (
                    <>
                      <i className="fa-solid fa-spinner animate-spin text-xs" />
                      <span>Aquecendo...</span>
                    </>
                  ) : (
                    <>
                      <i className="fa-solid fa-bolt text-xs" />
                      <span>{node.actionLabel}</span>
                    </>
                  )}
                </button>
              ) : null}
            </div>
          );
        })}
      </div>

      {/* Footer Metrics */}
      <div className="text-text-muted mt-6 flex flex-wrap items-center justify-between gap-4 border-t border-white/5 pt-4 text-xs">
        <div className="flex items-center gap-4">
          <span>
            Nós Ativos:{' '}
            <strong className="text-white">
              {data?.activeNodes ?? 0} / {data?.totalNodes ?? 6}
            </strong>
          </span>
          <span>
            Taxa de Homeostase: <strong className="text-emerald-400">{data?.homeostasisRate ?? 100}%</strong>
          </span>
        </div>
        <div className="text-text-muted font-mono text-[11px]">
          Última sincronização: {data?.timestamp ? new Date(data.timestamp).toLocaleTimeString('pt-BR') : '—'}
        </div>
      </div>
    </GlassPanel>
  );
}
