import { SniperAdvisor } from '@/components/analytics/SniperAdvisor';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { NexusOperationsPanel } from '@/components/analytics/NexusOperationsPanel';
import { EngineCapabilitiesPanel } from '@/components/analytics/EngineCapabilitiesPanel';
import { TemploHubNavbar } from '@/components/analytics/TemploHubNavbar';
import { ChrysalisLiveEnginePanel } from '@/components/analytics/ChrysalisLiveEnginePanel';
import { NexusWarmupMeshPanel } from '@/components/analytics/NexusWarmupMeshPanel';
import { NexusKeyPoolsPanel } from '@/components/analytics/NexusKeyPoolsPanel';
import { buildNexusServerUrl } from '@/lib/api-contract';
import { shouldQueryDashboardOrchestrator } from '@/lib/server/dashboard-orchestrator';
import Link from 'next/link';
import { ROUTES } from '@/constants/routes';

// Painel privado: telemetria e predição dependem da sessão e do relay local.
// Nunca pré-renderizar durante o build sem esse contexto operacional.
export const dynamic = 'force-dynamic';

export const metadata = {
  title: 'Telemetria AGN | Dashboard SOTA',
  description: 'Orquestrador híbrido, monitoramento de agentes e fila termodinâmica.',
};

function isNetworkRefused(error: unknown): boolean {
  if (!(error instanceof Error)) return false;
  if (error.message.includes('ECONNREFUSED')) return true;
  if ('code' in error && error.code === 'ECONNREFUSED') return true;
  if (error.cause && typeof error.cause === 'object' && 'code' in error.cause) {
    return (error.cause as { code?: string }).code === 'ECONNREFUSED';
  }
  return false;
}

const ASCII_TO_UTF8_MAP = new Map<string, string>([
  ['Aversao ao Risco', 'Aversão ao Risco'],
  ['Pot Entrapment', 'Pot Entrapment'],
  ['Miopia de Payjump', 'Miopia de Payjump'],
  ['Excesso de Agressao', 'Excesso de Agressão'],
  ['Passivo Estrutural (RIO)', 'Passivo Estrutural (RIO)'],
  ['Desvio de Nash', 'Desvio de Nash'],
]);

function parseProfileMap(rawData: unknown): Map<string, number> {
  const profile = new Map<string, number>();
  if (typeof rawData !== 'object' || rawData === null || !('profile' in rawData)) {
    return profile;
  }
  const rawProfile = (rawData as { profile?: unknown }).profile;
  if (typeof rawProfile !== 'object' || rawProfile === null) {
    return profile;
  }

  for (const [key, value] of Object.entries(rawProfile as Record<string, unknown>)) {
    if (key === '__proto__' || key === 'constructor' || key === 'prototype') continue;
    const mappedKey = ASCII_TO_UTF8_MAP.get(key) ?? key;
    const numValue = typeof value === 'number' && Number.isFinite(value) ? value : 0;
    profile.set(mappedKey, numValue);
  }
  return profile;
}

async function getOrchestratorTelemetry(requestId: string) {
  if (!shouldQueryDashboardOrchestrator()) {
    return {
      available: false,
      activeTasks: 0,
      dailyBudget: 0,
      consumedBudget: 0,
      agentsRegistered: 0,
    };
  }

  try {
    // Busca telemetria SOTA da API do Orquestrador Python (sem cache privado em rota force-dynamic)
    const token = process.env['API_SECRET_TOKEN'] || '';
    const res = await fetch(buildNexusServerUrl('/db-summary'), {
      headers: {
        'X-Request-Id': requestId,
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      signal: AbortSignal.timeout(6_000),
      cache: 'no-store',
    });

    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    return {
      available: true,
      activeTasks: (data?.tasks?.running || 0) + (data?.tasks?.pending || 0),
      // Teto e agentes vêm do backend (llm/budget.py e data/agents_manifest.json). Até 2026-09-17
      // eram constantes aqui — 5000 e 15, com 19 agentes no manifesto (FE-05).
      dailyBudget: typeof data?.budget_limit === 'number' ? data.budget_limit : 0,
      consumedBudget: typeof data?.budget === 'number' ? data.budget : 0,
      agentsRegistered: typeof data?.agents_registered === 'number' ? data.agents_registered : 0,
    };
  } catch (error: unknown) {
    if (isNetworkRefused(error)) {
      if (process.env['NODE_ENV'] !== 'production' || process.env['DEBUG']) {
        console.warn('[Telemetry SOTA] Orquestrador offline (ECONNREFUSED) - usando fallback.');
      }
    } else {
      console.error('[Telemetry SOTA] Falha ao buscar dados do orquestrador:', error);
    }
    // SOTA Guard: Fallback resiliente caso o Orquestrador esteja offline (evita quebra de UI)
    return {
      available: false,
      activeTasks: 0,
      dailyBudget: 0,
      consumedBudget: 0,
      agentsRegistered: 0,
    };
  }
}

async function getPredictiveProfile(requestId: string) {
  if (!shouldQueryDashboardOrchestrator()) {
    return { available: false, topVazamento: 'Indisponível' };
  }

  try {
    // SOTA: Fricção Zero. Substitui o subprocesso CLI pesado por um fetch direto
    // ao motor aiohttp, unificando a topologia de comunicação no SSR.
    const token = process.env['API_SECRET_TOKEN'] || '';
    const res = await fetch(buildNexusServerUrl('/predictive-profile'), {
      headers: {
        'X-Request-Id': requestId,
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
      },
      signal: AbortSignal.timeout(6_000),
      cache: 'no-store',
    });

    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();

    const profile = parseProfileMap(data);
    const sortedEntries = Array.from(profile.entries()).sort((a, b) => b[1] - a[1]);
    const topLeak = sortedEntries[0]?.[0] ?? null;

    return {
      available: true,
      topVazamento: topLeak,
    };
  } catch (error: unknown) {
    if (isNetworkRefused(error)) {
      if (process.env['NODE_ENV'] !== 'production' || process.env['DEBUG']) {
        console.warn('[Predictive SOTA] Orquestrador offline (ECONNREFUSED) - usando fallback.');
      }
    } else {
      console.error('[Predictive SOTA] Falha na inferência preditiva:', error);
    }
    // Fallback silencioso (Fricção Zero) para evitar ruptura em tela caso o modelo preditivo não esteja treinado
    return { available: false, topVazamento: 'Indisponível' };
  }
}

export default async function DashboardPage() {
  const requestId = crypto.randomUUID().replaceAll('-', '').slice(0, 16);
  const [telemetry, predictive] = await Promise.all([
    getOrchestratorTelemetry(requestId),
    getPredictiveProfile(requestId),
  ]);

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Telemetria AGN"
        subtitle="Painel quântico de monitoramento do ecossistema de agentes SOTA e telemetria financeira."
        category="Orquestrador"
        icon="fa-satellite-dish"
      />

      <TemploHubNavbar />

      <div className="sota-container relative z-10 -mt-12">
        <NexusWarmupMeshPanel />
        <NexusKeyPoolsPanel />
        <ChrysalisLiveEnginePanel />
        <NexusOperationsPanel />
        <EngineCapabilitiesPanel />

        {!telemetry.available || !predictive.available ? (
          <GlassPanel className="text-text-muted mb-6 border-amber-400/30 p-4 text-sm">
            Dados operacionais indisponíveis: o relay autenticado do orquestrador não está configurado neste ambiente. O
            painel não estima nem substitui telemetria real.
          </GlassPanel>
        ) : null}

        {predictive.available ? <SniperAdvisor topVazamento={predictive.topVazamento} /> : null}

        <div className="mb-12 grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-4">
          <GlassPanel className="border-accent-indigo/20 p-6">
            <div className="text-text-muted mb-2 text-xs font-black tracking-widest uppercase">Tarefas Ativas</div>
            <div className="text-3xl font-black text-white">{telemetry.available ? telemetry.activeTasks : '—'}</div>
          </GlassPanel>

          <GlassPanel className="border-accent-emerald/20 p-6">
            <div className="text-text-muted mb-2 text-xs font-black tracking-widest uppercase">
              Chamadas de API Hoje
            </div>
            <div className="text-accent-emerald-light text-3xl font-black">
              {telemetry.available ? (
                <>
                  {telemetry.consumedBudget}{' '}
                  <span className="text-text-muted text-sm font-medium">/ {telemetry.dailyBudget}</span>
                </>
              ) : (
                '—'
              )}
            </div>
          </GlassPanel>

          <GlassPanel className="border-accent-indigo/20 p-6">
            <div className="text-text-muted mb-2 text-xs font-black tracking-widest uppercase">Agentes Registrados</div>
            <div className="text-3xl font-black text-white">
              {telemetry.available ? telemetry.agentsRegistered : '—'}
            </div>
          </GlassPanel>

          <GlassPanel className="border-rose-500/20 p-6">
            <div className="text-text-muted mb-2 text-xs font-black tracking-widest uppercase">Vazamento Principal</div>
            <div className="text-3xl font-black text-rose-400">
              {predictive.available ? (predictive.topVazamento ?? '—') : '—'}
            </div>
          </GlassPanel>
        </div>

        <div className="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
          <Link href={ROUTES.DASHBOARD_FILES} className="group block focus:outline-none">
            <GlassPanel className="hover:border-accent-indigo/40 h-full border-white/10 p-6 transition-all duration-300 hover:bg-slate-900/60">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-4">
                  <div className="bg-accent-indigo/20 border-accent-indigo/30 text-accent-indigo flex h-11 w-11 shrink-0 items-center justify-center rounded-xl border">
                    <i className="fa-solid fa-folder-open text-lg" />
                  </div>
                  <div>
                    <h2 className="group-hover:text-accent-indigo-light m-0 text-base font-bold text-white transition-colors">
                      Explorador de Arquivos
                    </h2>
                    <p className="text-text-muted m-0 mt-1 text-xs">Visualizador de hand histories e relatórios</p>
                  </div>
                </div>
                <i className="fa-solid fa-arrow-right text-accent-indigo-light text-xs transition-transform group-hover:translate-x-1" />
              </div>
            </GlassPanel>
          </Link>

          <Link href={ROUTES.TEMPLO.ANALYTICS} className="group block focus:outline-none">
            <GlassPanel className="hover:border-accent-emerald/40 h-full border-white/10 p-6 transition-all duration-300 hover:bg-slate-900/60">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-4">
                  <div className="bg-accent-emerald/20 border-accent-emerald/30 text-accent-emerald flex h-11 w-11 shrink-0 items-center justify-center rounded-xl border">
                    <i className="fa-solid fa-chart-pie text-lg" />
                  </div>
                  <div>
                    <h2 className="group-hover:text-accent-emerald-light m-0 text-base font-bold text-white transition-colors">
                      Laboratório Quântico (EV)
                    </h2>
                    <p className="text-text-muted m-0 mt-1 text-xs">Telemetria e distorções ICM em tempo real</p>
                  </div>
                </div>
                <i className="fa-solid fa-arrow-right text-accent-emerald-light text-xs transition-transform group-hover:translate-x-1" />
              </div>
            </GlassPanel>
          </Link>

          <Link href={ROUTES.TEMPLO.LAYA} className="group block focus:outline-none">
            <GlassPanel className="h-full border-white/10 p-6 transition-all duration-300 hover:border-cyan-400/40 hover:bg-slate-900/60">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-4">
                  <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl border border-cyan-400/30 bg-cyan-500/20 text-cyan-300">
                    <i className="fa-solid fa-microchip text-lg" aria-hidden="true" />
                  </div>
                  <div>
                    <h2 className="m-0 text-base font-bold text-white transition-colors group-hover:text-cyan-300">
                      Laya S1 Solver Bridge
                    </h2>
                    <p className="text-text-muted m-0 mt-1 text-xs">Modulação de solvers analíticos e telemetria GPU</p>
                  </div>
                </div>
                <i
                  className="fa-solid fa-arrow-right text-xs text-cyan-300 transition-transform group-hover:translate-x-1"
                  aria-hidden="true"
                />
              </div>
            </GlassPanel>
          </Link>

          <Link href={ROUTES.TEMPLO.GEMMA} className="group block focus:outline-none">
            <GlassPanel className="h-full border-white/10 p-6 transition-all duration-300 hover:border-violet-400/40 hover:bg-slate-900/60">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-4">
                  <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl border border-violet-400/30 bg-violet-500/20 text-violet-300">
                    <i className="fa-solid fa-brain text-lg" aria-hidden="true" />
                  </div>
                  <div>
                    <h2 className="m-0 text-base font-bold text-white transition-colors group-hover:text-violet-300">
                      Oráculo (Gemma)
                    </h2>
                    <p className="text-text-muted m-0 mt-1 text-xs">Inferência soberana local e multimodal com TTS</p>
                  </div>
                </div>
                <i
                  className="fa-solid fa-arrow-right text-xs text-violet-300 transition-transform group-hover:translate-x-1"
                  aria-hidden="true"
                />
              </div>
            </GlassPanel>
          </Link>

          <Link href={ROUTES.TEMPLO.S1_CASCADE} className="group block focus:outline-none">
            <GlassPanel className="h-full border-white/10 p-6 transition-all duration-300 hover:border-amber-400/40 hover:bg-slate-900/60">
              <div className="flex items-center justify-between gap-4">
                <div className="flex items-center gap-4">
                  <div className="flex h-11 w-11 shrink-0 items-center justify-center rounded-xl border border-amber-400/30 bg-amber-500/20 text-amber-300">
                    <i className="fa-solid fa-tower-broadcast text-lg" aria-hidden="true" />
                  </div>
                  <div>
                    <h2 className="m-0 text-base font-bold text-white transition-colors group-hover:text-amber-300">
                      Cascata S1 (A/B)
                    </h2>
                    <p className="text-text-muted m-0 mt-1 text-xs">Homologação de packs, batch e gold labels</p>
                  </div>
                </div>
                <i
                  className="fa-solid fa-arrow-right text-xs text-amber-300 transition-transform group-hover:translate-x-1"
                  aria-hidden="true"
                />
              </div>
            </GlassPanel>
          </Link>
        </div>
      </div>
    </div>
  );
}
