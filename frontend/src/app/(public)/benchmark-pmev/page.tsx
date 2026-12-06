import type { Metadata } from 'next';
import { BenchmarkPmevContent } from '@/components/benchmark/BenchmarkPmevContent';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { getBenchmarkHubData } from '@/lib/pmev-benchmark-hub';

export const metadata: Metadata = {
  title: 'Benchmark Público PMev (PT/EN) — Paper Vivo & H1–H12',
  description:
    'Paper vivo falsificável da Perspectiva Matemática (PT/EN): 15.459 estados reais ICM × ChipEV, matriz de sensibilidade PMev vs ICMev, Ledger H1–H12 e exportação JSON/CSV.',
};

export default function BenchmarkPmevPage() {
  const data = getBenchmarkHubData();

  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Benchmark Público PMev"
        subtitle="Paper vivo falsificável (PT/EN): 15.459 estados reais, matriz de sensibilidade PMev vs ICMev e Ledger das 12 Hipóteses H1–H12 com exportação JSON/CSV."
        category="Ciência Aberta & Reprodutibilidade"
        icon="fa-chart-column"
      />

      <BenchmarkPmevContent data={data} />
    </div>
  );
}
