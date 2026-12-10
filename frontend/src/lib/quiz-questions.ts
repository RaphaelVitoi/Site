import type { QuizQuestion } from '@/components/quiz/types';

/**
 * IDENTITY: Fusão quiz banco + fixture
 * PATH: src/lib/quiz-questions.ts
 * ROLE: Converte linhas `IcmQuiz` do Prisma (`options` JSON com
 * text/isCorrect) para `QuizQuestion` e funde com o fixture editorial:
 * questões do banco abrem a lista; as do fixture entram deduplicadas por
 * texto (case-insensitive). Linha malformada é descartada, nunca lançada —
 * a página de quiz degrada para o fixture, não para erro.
 */

export interface QuizRowBanco {
  id: string;
  question: string;
  explanation: string | null;
  options: string;
}

interface OpcaoBanco {
  id?: unknown;
  text?: unknown;
  label?: unknown;
  isCorrect?: unknown;
}

function rotuloDaOpcao(o: OpcaoBanco): string | null {
  if (typeof o.text === 'string') return o.text;
  return typeof o.label === 'string' ? o.label : null;
}

function mapearOpcoes(raw: string): { options: QuizQuestion['options']; correctOptionId: string } | null {
  let parsed: unknown;
  try {
    parsed = JSON.parse(raw);
  } catch {
    return null;
  }
  if (!Array.isArray(parsed) || parsed.length < 2) return null;

  const options: QuizQuestion['options'] = [];
  let correctOptionId: string | null = null;
  for (const [i, item] of parsed.entries()) {
    const o = item as OpcaoBanco;
    const id = typeof o.id === 'string' && o.id ? o.id : String(i + 1);
    const label = rotuloDaOpcao(o);
    if (!label) return null;
    options.push({ id, label });
    if (o.isCorrect === true && correctOptionId === null) correctOptionId = id;
  }
  if (!correctOptionId) return null;
  return { options, correctOptionId };
}

export function mapearQuizDoBanco(rows: readonly QuizRowBanco[]): QuizQuestion[] {
  const out: QuizQuestion[] = [];
  for (const row of rows) {
    const mapped = mapearOpcoes(row.options);
    if (!mapped || !row.question.trim()) continue;
    out.push({
      id: row.id,
      text: row.question,
      options: mapped.options,
      correctOptionId: mapped.correctOptionId,
      explanation: row.explanation ?? '',
    });
  }
  return out;
}

function chaveTexto(texto: string): string {
  return texto.trim().toLowerCase();
}

export function mesclarQuestoesQuiz(
  fixture: readonly QuizQuestion[],
  doBanco: readonly QuizQuestion[],
): QuizQuestion[] {
  const vistos = new Set(doBanco.map((q) => chaveTexto(q.text)));
  const resto = fixture.filter((q) => !vistos.has(chaveTexto(q.text)));
  return [...doBanco, ...resto];
}
