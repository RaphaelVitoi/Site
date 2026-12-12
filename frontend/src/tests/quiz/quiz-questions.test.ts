import { mapearQuizDoBanco, mesclarQuestoesQuiz } from '../../lib/quiz-questions';
import type { QuizQuestion } from '../../components/quiz/types';

const FIXTURE: QuizQuestion[] = [
  {
    id: 'q1',
    text: 'Pergunta do fixture?',
    options: [
      { id: 'opt1', label: 'A' },
      { id: 'opt2', label: 'B' },
    ],
    correctOptionId: 'opt1',
    explanation: 'exp',
  },
];

describe('mapearQuizDoBanco', () => {
  it('mapeia options JSON do banco (text/isCorrect) para QuizQuestion', () => {
    const rows = [
      {
        id: 'db1',
        question: 'Pergunta do banco?',
        explanation: 'Porque sim.',
        options: JSON.stringify([
          { id: '1', text: 'A posição não altera', isCorrect: true },
          { id: '2', text: 'OOP sempre vence', isCorrect: false },
        ]),
      },
    ];
    expect(mapearQuizDoBanco(rows)).toEqual([
      {
        id: 'db1',
        text: 'Pergunta do banco?',
        options: [
          { id: '1', label: 'A posição não altera' },
          { id: '2', label: 'OOP sempre vence' },
        ],
        correctOptionId: '1',
        explanation: 'Porque sim.',
      },
    ]);
  });

  it('descarta linhas malformadas sem lançar', () => {
    const rows = [
      { id: 'x1', question: 'Q?', explanation: '', options: 'não-json' },
      {
        id: 'x2',
        question: 'Q2?',
        explanation: '',
        options: JSON.stringify([{ id: '1', text: 'só uma', isCorrect: true }]),
      },
      {
        id: 'x3',
        question: 'Q3?',
        explanation: '',
        options: JSON.stringify([
          { id: '1', text: 'A', isCorrect: false },
          { id: '2', text: 'B', isCorrect: false },
        ]),
      },
    ];
    expect(mapearQuizDoBanco(rows)).toEqual([]);
  });
});

describe('mesclarQuestoesQuiz — banco primeiro, fixture deduplicada', () => {
  const db = mapearQuizDoBanco([
    {
      id: 'db1',
      question: 'pergunta DO FIXTURE?',
      explanation: 'versão do banco',
      options: JSON.stringify([
        { id: '1', text: 'A', isCorrect: true },
        { id: '2', text: 'B', isCorrect: false },
      ]),
    },
    {
      id: 'db2',
      question: 'Pergunta nova do banco?',
      explanation: '',
      options: JSON.stringify([
        { id: '1', text: 'A', isCorrect: true },
        { id: '2', text: 'B', isCorrect: false },
      ]),
    },
  ]);

  it('banco abre a lista e o fixture duplicado (case-insensitive) sai', () => {
    const merged = mesclarQuestoesQuiz(FIXTURE, db);
    expect(merged.map((q) => q.id)).toEqual(['db1', 'db2']);
  });

  it('sem banco, sobra o fixture intacto', () => {
    expect(mesclarQuestoesQuiz(FIXTURE, [])).toEqual(FIXTURE);
  });
});
