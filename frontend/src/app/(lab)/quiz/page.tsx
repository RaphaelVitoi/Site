/**
 * IDENTITY: Templo de Quiz & Avaliação Cognitiva SOTA v8.0 GOLD
 * PATH: src/app/(lab)/quiz/page.tsx
 * ROLE: Página server do quiz — questões publicadas no Prisma (`IcmQuiz`)
 * primeiro, fixture editorial deduplicada depois (`lib/quiz-questions.ts`).
 * Banco offline/vazio degrada para o fixture com aviso em log (a página
 * educacional não pode cair por causa da fonte secundária).
 */

import prisma from '@/lib/prisma';
import { SOTA_QUIZ_QUESTIONS } from '@/lib/quiz-fixture';
import { mapearQuizDoBanco, mesclarQuestoesQuiz } from '@/lib/quiz-questions';
import QuizShell from './QuizShell';

export default async function QuizPage() {
  let doBanco: ReturnType<typeof mapearQuizDoBanco> = [];
  try {
    const rows = await prisma.icmQuiz.findMany({
      orderBy: { createdAt: 'asc' },
      select: { id: true, question: true, explanation: true, options: true },
    });
    doBanco = mapearQuizDoBanco(rows);
  } catch (error) {
    console.warn('[QUIZ] Banco indisponível — servindo apenas o fixture editorial:', error);
  }

  return <QuizShell questions={mesclarQuestoesQuiz(SOTA_QUIZ_QUESTIONS, doBanco)} />;
}
