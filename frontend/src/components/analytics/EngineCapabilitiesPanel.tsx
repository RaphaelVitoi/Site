'use client';

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { fetchJson, isAbortError } from '@/lib/client-fetch';

interface EngineCapabilityEntry {
  readonly engine_id: string;
  readonly display_name: string;
  readonly family: string;
  readonly implementation_level: string;
  readonly runtime_availability: string;
  readonly runtimes: readonly string[];
  readonly safe_label: string;
  readonly api_routes: readonly string[];
}

interface EngineCapabilitiesManifest {
  readonly manifest_version: string;
  readonly updated_at: string;
  readonly capabilities: readonly EngineCapabilityEntry[];
}

interface WeightsProbe {
  readonly package: boolean;
  readonly weights_cached: boolean;
  readonly tier_enabled: boolean | null;
  readonly detail: string;
}

interface EngineCapabilitiesPayload {
  readonly status: string;
  readonly runtime_probe_performed?: boolean;
  readonly runtime_probe?: {
    readonly per_engine?: ReadonlyArray<{
      readonly engine_id: string;
      readonly weights_probe?: WeightsProbe | null;
    }>;
  };
  readonly manifest?: EngineCapabilitiesManifest;
  readonly error?: string;
}

const AVAILABILITY_BADGE_MAP: Record<string, string> = {
  'code-available': 'border-emerald-400/30 bg-emerald-500/15 text-emerald-200',
  // Valores reais do manifesto (RuntimeAvailability); os dois legados abaixo
  // cobrem payloads de probes antigos sem cair no estilo neutro.
  'runtime-dependent': 'border-amber-400/30 bg-amber-500/15 text-amber-200',
  'external-dependency': 'border-rose-400/30 bg-rose-500/15 text-rose-200',
  'weights-required': 'border-amber-400/30 bg-amber-500/15 text-amber-200',
  'service-dependent': 'border-cyan-400/30 bg-cyan-500/15 text-cyan-200',
};

export function EngineCapabilitiesPanel() {
  const [payload, setPayload] = useState<EngineCapabilitiesPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [errorMsg, setErrorMsg] = useState<string | null>(null);
  const [selectedFamily, setSelectedFamily] = useState<string>('all');
  const controllerRef = useRef<AbortController | null>(null);

  const loadManifest = useCallback(async () => {
    controllerRef.current?.abort();
    const controller = new AbortController();
    controllerRef.current = controller;
    setLoading(true);
    setErrorMsg(null);
    try {
      const data = await fetchJson<EngineCapabilitiesPayload>('/api/v1/engine-capabilities', {
        signal: controller.signal,
        timeoutMs: 5_000,
        cache: 'no-store',
      });
      if (!controller.signal.aborted) {
        if (data?.status === 'SUCCESS' && data.manifest) {
          setPayload(data);
        } else {
          setPayload(null);
          setErrorMsg(data?.error || 'Manifesto de capacidades indisponível.');
        }
      }
    } catch (err: unknown) {
      if (!isAbortError(err) && !controller.signal.aborted) {
        setPayload(null);
        setErrorMsg(err instanceof Error ? err.message : 'Falha ao consultar /api/v1/engine-capabilities.');
      }
    } finally {
      if (!controller.signal.aborted) {
        setLoading(false);
      }
    }
  }, []);

  useEffect(() => {
    void loadManifest();
    return () => controllerRef.current?.abort();
  }, [loadManifest]);

  const capabilities = useMemo(() => payload?.manifest?.capabilities ?? [], [payload]);

  const weightsProbeByEngine = useMemo(() => {
    const map = new Map<string, WeightsProbe>();
    for (const entry of payload?.runtime_probe?.per_engine ?? []) {
      if (entry.weights_probe) map.set(entry.engine_id, entry.weights_probe);
    }
    return map;
  }, [payload]);

  const families = useMemo(() => {
    const uniq = new Set<string>();
    for (const cap of capabilities) {
      if (cap.family) uniq.add(cap.family);
    }
    return ['all', ...Array.from(uniq).sort((a, b) => a.localeCompare(b))];
  }, [capabilities]);

  const filtered = useMemo(() => {
    if (selectedFamily === 'all') return capabilities;
    return capabilities.filter((cap) => cap.family === selectedFamily);
  }, [capabilities, selectedFamily]);

  return (
    <GlassPanel className="mb-10 border-white/10 p-6">
      <div className="mb-5 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
        <div className="flex items-center gap-3">
          <div className="bg-accent-indigo/15 border-accent-indigo/30 text-accent-indigo-light flex h-10 w-10 shrink-0 items-center justify-center rounded-xl border">
            <i className="fa-solid fa-server text-sm" aria-hidden="true" />
          </div>
          <div>
            <h2 className="m-0 text-base font-black tracking-tight text-white uppercase">
              Matriz de Capacidades de Engines
            </h2>
            <p className="text-text-muted m-0 mt-0.5 font-mono text-[11px]">
              {payload?.manifest
                ? `v${payload.manifest.manifest_version} · ${capabilities.length} engines · atualizado ${payload.manifest.updated_at}`
                : 'Contrato estático via /api/v1/engine-capabilities'}
            </p>
          </div>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          {payload && (
            <span className="rounded-full border border-amber-400/30 bg-amber-500/10 px-3 py-1 font-mono text-[10px] font-bold text-amber-200 uppercase">
              {payload.runtime_probe_performed ? 'Probe de runtime: ativo' : 'Probe de runtime: não executado'}
            </span>
          )}
          <button
            type="button"
            onClick={() => void loadManifest()}
            disabled={loading}
            className="rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 font-mono text-[11px] font-bold text-white transition-colors hover:bg-white/10 disabled:opacity-50"
          >
            {loading ? 'Atualizando...' : 'Atualizar'}
          </button>
        </div>
      </div>

      {errorMsg && (
        <div className="text-text-muted rounded-xl border border-amber-400/30 bg-amber-500/10 p-4 font-mono text-xs">
          {errorMsg}
        </div>
      )}

      {!errorMsg && families.length > 1 && (
        <fieldset
          className="m-0 mb-4 flex min-w-0 flex-wrap gap-2 border-0 p-0"
          aria-label="Filtrar por família de engine"
        >
          {families.map((fam) => {
            const active = selectedFamily === fam;
            return (
              <button
                key={fam}
                type="button"
                aria-pressed={active}
                onClick={() => setSelectedFamily(fam)}
                className={`rounded-full border px-3 py-1 font-mono text-[10px] font-bold uppercase transition-colors ${
                  active
                    ? 'border-accent-indigo/50 bg-accent-indigo/20 text-white'
                    : 'text-text-muted border-white/10 bg-white/5 hover:text-white'
                }`}
              >
                {fam === 'all' ? 'Todos' : fam}
              </button>
            );
          })}
        </fieldset>
      )}

      {!errorMsg && filtered.length > 0 && (
        <div className="overflow-x-auto">
          <table className="w-full border-collapse text-left font-mono text-xs">
            <thead>
              <tr className="text-text-muted border-b border-white/10 text-[10px] uppercase">
                <th className="py-2 pr-4">Engine</th>
                <th className="py-2 pr-4">Família</th>
                <th className="py-2 pr-4">Nível</th>
                <th className="py-2 pr-4">Disponibilidade</th>
                <th className="py-2 pr-4">Runtimes</th>
                <th className="py-2">Rotas API</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-white/5">
              {filtered.map((cap) => {
                const badgeTone =
                  AVAILABILITY_BADGE_MAP[cap.runtime_availability] ?? 'border-white/10 bg-white/5 text-text-muted';
                return (
                  <tr key={cap.engine_id} className="align-top hover:bg-white/2">
                    <td className="py-2.5 pr-4">
                      <div className="font-bold text-white">{cap.display_name}</div>
                      <div className="text-text-muted text-[10px]">{cap.engine_id}</div>
                    </td>
                    <td className="text-text-bright py-2.5 pr-4 uppercase">{cap.family}</td>
                    <td className="text-text-muted py-2.5 pr-4">{cap.implementation_level}</td>
                    <td className="py-2.5 pr-4">
                      <span className={`inline-block rounded-full border px-2 py-0.5 text-[10px] ${badgeTone}`}>
                        {cap.runtime_availability}
                      </span>
                      {(() => {
                        const probe = weightsProbeByEngine.get(cap.engine_id);
                        if (!probe) return null;
                        return (
                          <div className="text-text-muted mt-1 text-[10px]">
                            probe: pacote {probe.package ? 'sim' : 'não'} · weights{' '}
                            {probe.weights_cached ? 'em cache' : 'não em cache'}
                            {probe.tier_enabled !== null
                              ? ` · tier local ${probe.tier_enabled ? 'ligado' : 'desligado'}`
                              : ''}
                          </div>
                        );
                      })()}
                    </td>
                    <td className="text-text-muted py-2.5 pr-4">{cap.runtimes.join(', ')}</td>
                    <td className="py-2.5 text-cyan-200">
                      {cap.api_routes.length > 0 ? cap.api_routes.join(', ') : '—'}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}

      {!loading && !errorMsg && filtered.length === 0 && (
        <p className="text-text-muted m-0 font-mono text-xs">Nenhuma engine encontrada para o filtro selecionado.</p>
      )}
    </GlassPanel>
  );
}
