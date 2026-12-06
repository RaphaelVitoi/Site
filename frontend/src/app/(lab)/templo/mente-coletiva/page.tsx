import type { Metadata } from 'next';
import { MenteColetivaPanel } from '@/components/analytics/MenteColetivaPanel';
import { TemploHubNavbar } from '@/components/analytics/TemploHubNavbar';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';

export const metadata: Metadata = {
  title: 'Mente Coletiva (RAG) & Laya Predict',
  description:
    'Oráculo RAG multipersona (Oráculo Chico, Vilão, IA Dealer e Psicólogo) e inferência direta System-1 Laya Multilingual com proveniência §4.',
};

export default function MenteColetivaPage() {
  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Mente Coletiva & Laya S1"
        subtitle="Oráculo RAG multipersona (Chico, Vilão, IA Dealer e Psicólogo) e inferência direta System-1 Laya Multilingual com proveniência §4."
        category="Inteligência & Inferência"
        icon="fa-brain"
      />

      <TemploHubNavbar />

      <MenteColetivaPanel />
    </div>
  );
}
