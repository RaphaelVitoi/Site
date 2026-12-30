import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { B2bVarianceCopilot } from '@/components/analytics/B2bVarianceCopilot';
import { TemploHubNavbar } from '@/components/analytics/TemploHubNavbar';
import DashboardSOTADynamic from '@/components/simulator/DashboardSOTADynamic';
import { auth } from '@/auth';
import prisma from '@/lib/prisma';
import type { Metadata } from 'next';

export const dynamic = 'force-dynamic';

export const metadata: Metadata = {
  title: 'Laboratório de Telemetria EV | Poker Racional',
  description: 'Distorção ICM e Telemetria de Perspectiva',
};

export default async function AnalyticsPage() {
  // FE-03 (auditoria 2026-09-17): a consulta filtrava `userId: 'anonymous'`, que nenhuma escrita
  // produz -- a gravação exige sessão e usa o id dela. A página sempre caía nos dados sintéticos do
  // componente. Agora a telemetria é a da sessão; sem sessão, não há histórico a exibir.
  const session = await auth();
  const userId = session?.user?.id;
  let events: Array<{ evLoss: number; isCorrect: boolean; createdAt: Date }> = [];
  if (userId) {
    try {
      events = await prisma.telemetryEvent.findMany({
        where: { userId },
        orderBy: { createdAt: 'desc' },
        take: 1000,
      });
    } catch (error) {
      console.warn('[ANALYTICS] Telemetria indisponivel (banco offline ou sem migracao):', error);
    }
  }

  // Leitura de `VitoiPerspectiveMetric` (antes write-only da rota de
  // telemetria): fecha o ciclo escrita→leitura das métricas de perspectiva
  // gravadas a cada decisão do simulador. Offline/vazio declara, não zera.
  let metricRows: Array<{ perspectiveUtility: number; insolvencyCoefficient: number | null }> = [];
  try {
    metricRows = await prisma.vitoiPerspectiveMetric.findMany({
      orderBy: { createdAt: 'desc' },
      take: 200,
      select: { perspectiveUtility: true, insolvencyCoefficient: true },
    });
  } catch (error) {
    console.warn('[ANALYTICS] Métricas de perspectiva indisponíveis:', error);
  }
  const media = (vals: number[]) => (vals.length ? vals.reduce((a, b) => a + b, 0) / vals.length : null);
  const mediaUtility = media(metricRows.map((r) => r.perspectiveUtility));
  const mediaInsolvencia = media(
    metricRows.flatMap((r) => (r.insolvencyCoefficient === null ? [] : [r.insolvencyCoefficient])),
  );

  // Prepara os dados para o DashboardSOTA (initialData)
  const initialData = {
    telemetry: events.map((e) => ({
      evLoss: e.evLoss,
      isCorrect: e.isCorrect,
      createdAt: e.createdAt,
    })),
  };

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Laboratório de Telemetria EV"
        subtitle="Telemetria de Perspectiva & Distorção ICM Dinâmica"
        category="Ecossistema"
        icon="fa-flask-vial"
      />

      <TemploHubNavbar />

      <div className="sota-container">
        <DashboardSOTADynamic initialData={initialData} />

        <GlassPanel className="mt-8 p-6">
          <h2 className="m-0 text-sm font-black tracking-widest text-white uppercase">Métricas de Perspectiva</h2>
          <p className="text-text-muted mt-1 text-xs">
            Resumo das últimas {metricRows.length} métricas gravadas por `/api/v1/telemetry` a cada decisão (utility de
            perspectiva e coeficiente de insolência).
          </p>
          {metricRows.length === 0 ? (
            <p className="text-text-dim mt-4 text-sm">
              Nenhuma métrica de perspectiva registrada ainda — use o simulador para gerar decisões telemetradas.
            </p>
          ) : (
            <div className="mt-4 grid grid-cols-1 gap-3 sm:grid-cols-3">
              <div className="rounded-xl border border-white/10 bg-slate-950/60 p-4">
                <span className="text-text-muted block text-[10px] tracking-widest uppercase">Registros</span>
                <span className="mt-1 block font-mono text-lg font-black text-white">{metricRows.length} métricas</span>
              </div>
              <div className="rounded-xl border border-white/10 bg-slate-950/60 p-4">
                <span className="text-text-muted block text-[10px] tracking-widest uppercase">Utility média</span>
                <span className="mt-1 block font-mono text-lg font-black text-emerald-200">
                  {mediaUtility === null ? '—' : mediaUtility.toFixed(2)}
                </span>
              </div>
              <div className="rounded-xl border border-white/10 bg-slate-950/60 p-4">
                <span className="text-text-muted block text-[10px] tracking-widest uppercase">Insolência média</span>
                <span className="mt-1 block font-mono text-lg font-black text-amber-200">
                  {mediaInsolvencia === null ? '—' : mediaInsolvencia.toFixed(2)}
                </span>
              </div>
            </div>
          )}
        </GlassPanel>

        <B2bVarianceCopilot />
      </div>
    </div>
  );
}
