import type { Metadata } from 'next';
import { CanonicalLabContent } from '@/components/simulator/CanonicalLabContent';
import { SotaHubNavbar } from '@/components/simulator/SotaHubNavbar';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';

export const metadata: Metadata = {
  title: 'Laboratório Canônico & Heatmap PMev',
  description:
    'Motores analíticos de Chen & Ankenman (AKQ, Clairvoyance), Matthew Janda (MDF, Sizing Geométrico, Bluff Ratios) e Matriz Comparativa 13×13 ChipEV vs PMev.',
};

export default function CanonicalLabPage() {
  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Laboratório Canônico & Heatmap PMev"
        subtitle="Motores analíticos de Chen & Ankenman (AKQ, Clairvoyance), Matthew Janda (MDF, Geometric Sizing, Bluff Ratios) e Matriz Comparativa 13×13 ChipEV vs PMev."
        category="Teoria dos Jogos Canônica"
        icon="fa-flask-vial"
      />

      <SotaHubNavbar />

      <CanonicalLabContent />
    </div>
  );
}
