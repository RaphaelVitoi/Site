'use client';

import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import { SotaHubNavbar } from '@/components/simulator/SotaHubNavbar';
import { QuizEngine } from '@/components/quiz/QuizEngine';
import type { QuizQuestion } from '@/components/quiz/types';

/**
 * Casca cliente do `/quiz`: recebe as questões já fundidas (banco + fixture)
 * da página server e monta o motor. A telemetria de respostas continua
 * nascendo aqui (`QuizEngine` → `/api/v1/telemetry`).
 */
export default function QuizShell({ questions }: Readonly<{ questions: QuizQuestion[] }>) {
  return (
    <div className="bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pb-24">
      <ContentPageHeader
        title="Templo de Aprendizado"
        subtitle="Teste seus reflexos neurais, meça seu índice de absorção de risco e assimile as Leis Invariáveis da Perspectiva Matemática."
        category="Laboratório Cognitivo"
        icon="fa-brain"
      />
      <SotaHubNavbar />
      <div className="sota-container mt-10 md:mt-14">
        <QuizEngine questions={questions} />
      </div>
    </div>
  );
}
