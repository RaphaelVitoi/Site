import type { Metadata } from 'next';
import prisma from '@/lib/prisma';
import { BenchmarkPmevContent, type EstudoHrcBenchmark } from '@/components/benchmark/BenchmarkPmevContent';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { getBenchmarkHubData } from '@/lib/pmev-benchmark-hub';

export const metadata: Metadata = {
  title: 'Benchmark Público PMev (PT/EN) — Paper Vivo & H1–H12',
  description:
    'Paper vivo falsificável da Perspectiva Matemática (PT/EN): 15.459 estados reais ICM × ChipEV, matriz de sensibilidade PMev vs ICMev, Ledger H1–H12 e exportação JSON/CSV.',
};

export default async function BenchmarkPmevPage() {
  const data = getBenchmarkHubData();

  // Estudo HRC × PMev mais recente do banco (seção complementar ao fixture
  // versionado); banco offline omite a seção — nunca quebra o paper vivo.
  let estudoHrc: EstudoHrcBenchmark | undefined;
  try {
    const row = await prisma.pmevBenchmarkStudy.findFirst({
      orderBy: { created_at: 'desc' },
      select: {
        source: true,
        scenario_name: true,
        stack_bb: true,
        bubble_factor: true,
        icm_req_equity: true,
        pmev_req_equity: true,
        delta_equity: true,
        hrc_ev_bb: true,
        pmev_ev_bb: true,
        monte_carlo_runs: true,
      },
    });
    if (row) {
      estudoHrc = {
        source: row.source,
        scenarioName: row.scenario_name,
        stackBb: row.stack_bb,
        bubbleFactor: row.bubble_factor,
        icmReqEquity: row.icm_req_equity,
        pmevReqEquity: row.pmev_req_equity,
        deltaEquity: row.delta_equity,
        hrcEvBb: row.hrc_ev_bb,
        pmevEvBb: row.pmev_ev_bb,
        monteCarloRuns: row.monte_carlo_runs,
      };
    }
  } catch (error) {
    console.warn('[BENCHMARK] PmevBenchmarkStudy indisponível — fixture soberana:', error);
  }

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Benchmark Público PMev"
        subtitle="Paper vivo falsificável (PT/EN): 15.459 estados reais, matriz de sensibilidade PMev vs ICMev e Ledger das 12 Hipóteses H1–H12 com exportação JSON/CSV."
        category="Ciência Aberta & Reprodutibilidade"
        icon="fa-chart-column"
      />

      <BenchmarkPmevContent data={data} estudoHrc={estudoHrc} />
    </div>
  );
}
