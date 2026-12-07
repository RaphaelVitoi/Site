/**
 * IDENTITY: Simulador Mestre ICM SOTA v7.0 GOLD
 * PATH: src/app/(lab)/simulador/page.tsx
 * ROLE: Shell mínimo que monta o MasterSimulator como app full-height.
 * DESIGN: Zero overhead — o MasterSimulator já contém toda a navegação interna.
 */

import type { Metadata } from 'next';
import { ErrorBoundary } from '@/components/analytics/ErrorBoundary';
import { SotaHubNavbar } from '@/components/simulator/SotaHubNavbar';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import MasterSimulatorLoader from './MasterSimulatorLoader';

export const metadata: Metadata = {
  title: 'Simulador Mestre ICM',
  description:
    'Laboratório completo de Perspectiva Matemática (PMev), Risk Premium, Bubble Factor, Downward Drift e execução WASM.',
};

export default function MotorPage() {
  return (
    <div
      className="simulator-immersive bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pt-3"
      style={{ contain: 'layout paint' }}
    >
      {/* Hero no padrão integral do ContentPageHeader (O6.6): breadcrumb + chip + título hero + subtítulo. */}
      <ContentPageHeader
        title="Simulador Mestre ICM"
        subtitle="ICM pós-flop e PMev para mesas finais — escolha um cenário do Atlas, ajuste stacks e prêmios, e compare equidade, pressão e frequências entre ChipEV e ICMev."
        category="Laboratório ICM"
        categoryHref="/simulador"
        icon="fa-calculator"
      />

      {/* Hub de laboratórios abaixo do hero, no padrão do Templo (O6.5) */}
      <SotaHubNavbar />

      {/* O Simulador Mestre ICM Unificado (full-width) */}
      <ErrorBoundary>
        <MasterSimulatorLoader />
      </ErrorBoundary>
    </div>
  );
}
