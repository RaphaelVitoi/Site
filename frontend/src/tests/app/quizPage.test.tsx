jest.mock('server-only', () => ({}));
jest.mock('@/lib/prisma', () => ({
  __esModule: true,
  default: { icmQuiz: { findMany: jest.fn() } },
}));
jest.mock('../../app/(lab)/quiz/QuizShell', () => ({
  __esModule: true,
  default: ({ questions }: { questions: { id: string }[] }) => (
    <div data-testid="quiz-shell" data-question-ids={questions.map((q) => q.id).join(',')} />
  ),
}));

import { render, screen } from '@testing-library/react';
import prisma from '@/lib/prisma';
import QuizPage from '../../app/(lab)/quiz/page';

const findManyMock = prisma.icmQuiz.findMany as jest.Mock;

describe('QuizPage (server) — fusão banco + fixture', () => {
  beforeEach(() => {
    findManyMock.mockReset();
  });

  it('questões do banco abrem a lista fundida', async () => {
    findManyMock.mockResolvedValue([
      {
        id: 'db1',
        question: 'Pergunta publicada no banco?',
        explanation: 'exp',
        options: JSON.stringify([
          { id: '1', text: 'A', isCorrect: true },
          { id: '2', text: 'B', isCorrect: false },
        ]),
      },
    ]);
    render(await QuizPage());
    const ids = screen.getByTestId('quiz-shell').getAttribute('data-question-ids') ?? '';
    expect(ids.split(',')[0]).toBe('db1');
    expect(ids.split(',').length).toBeGreaterThan(1);
  });

  it('banco offline degrada para o fixture sem lançar', async () => {
    findManyMock.mockRejectedValue(new Error('ECONNREFUSED'));
    const warn = jest.spyOn(console, 'warn').mockImplementation(() => {});
    render(await QuizPage());
    const ids = screen.getByTestId('quiz-shell').getAttribute('data-question-ids') ?? '';
    expect(ids.split(',')[0]).toBe('q1');
    warn.mockRestore();
  });
});
