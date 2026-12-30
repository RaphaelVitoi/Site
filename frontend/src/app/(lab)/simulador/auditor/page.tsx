import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { LiveAuditorContent } from '@/components/simulator/LiveAuditorContent';
import { SotaHubNavbar } from '@/components/simulator/SotaHubNavbar';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'PMev Live Auditor | Poker Racional',
  description:
    'Auditoria causal Zero-PII de Hand Histories (PokerStars, GGPoker, HRC): descubra os Top 10 vazamentos de PMev/ICM em menos de 60 segundos.',
};

export default function LiveAuditorPage() {
  return (
    <div className="simulator-auditor min-h-screen overflow-x-hidden bg-bg-base pb-24 font-body text-text-bright">
      <ContentPageHeader
        title="PMev Live Auditor"
        subtitle="Envie seu histórico PokerStars, GGPoker ou HRC e receba o diagnóstico causal dos Top 10 vazamentos de PMev/ICM em menos de 60 segundos — sanitização 100% local e zero nomes de jogadores enviados."
        category="Laboratório ICM"
        icon="fa-magnifying-glass"
      />

      <SotaHubNavbar />

      <LiveAuditorContent />
    </div>
  );
}
