import type {
  ChipEvFreqs,
  Scenario,
  ScenarioCategory,
  ScenarioQuiz,
  SprStage,
  StreetChipEvFreqs,
} from '@/components/simulator/solver/types';

/**
 * IDENTITY: Mapper Prisma `IcmScenario` → `Scenario` do simulador
 * PATH: src/lib/dbScenarioMapper.ts
 * ROLE: Cenários publicados no banco entram no Atlas do MasterSimulator
 * ao lado dos fixtures TS (`solver/scenarios.ts`) — banco primeiro.
 * Falha fechada por linha: JSON malformado ou frequências incompletas
 * descartam o cenário (nunca lançam sobre a página do simulador).
 */

export interface CenarioBancoRow {
  slug: string;
  name: string;
  category: string;
  narrativeTitle: string | null;
  narrativeSubtitle: string | null;
  theory: string | null;
  exploit: string | null;
  verdict: string | null;
  stacks: string;
  prizes: string;
  ipPos: string;
  oopPos: string;
  ipRp: number;
  oopRp: number;
  ipMorph: string | null;
  oopMorph: string | null;
  sprData: string | null;
  defaultStreetFreqs: string | null;
  quizzes?: readonly { question: string; explanation: string | null; options: string }[];
}

const CATEGORIAS: ReadonlySet<string> = new Set(['clinical', 'baseline', 'toyGame']);
const FREQ_KEYS = ['ip_check', 'ip_bet_small', 'ip_bet_large', 'oop_call', 'oop_fold', 'oop_raise'] as const;

function parseJson(raw: string | null): unknown {
  if (!raw) return null;
  try {
    return JSON.parse(raw) as unknown;
  } catch {
    return undefined;
  }
}

function numeroArray(raw: string): number[] | null {
  const parsed = parseJson(raw);
  if (!Array.isArray(parsed) || parsed.length === 0) return null;
  if (!parsed.every((v) => typeof v === 'number' && Number.isFinite(v))) return null;
  return parsed as number[];
}

function stringArray(raw: string | null): string[] {
  const parsed = parseJson(raw);
  if (!Array.isArray(parsed)) return [];
  return parsed.filter((v): v is string => typeof v === 'string');
}

function chipEvFreqs(raw: unknown): ChipEvFreqs | null {
  if (!raw || typeof raw !== 'object') return null;
  const rec = raw as Record<string, unknown>;
  const out = {} as Record<(typeof FREQ_KEYS)[number], number>;
  for (const key of FREQ_KEYS) {
    const v = rec[key];
    if (typeof v !== 'number' || !Number.isFinite(v)) return null;
    out[key] = v;
  }
  return out;
}

function streetFreqs(raw: string | null): StreetChipEvFreqs | null {
  const parsed = parseJson(raw);
  if (!parsed || typeof parsed !== 'object') return null;
  const rec = parsed as Record<string, unknown>;
  const flop = chipEvFreqs(rec['flop']);
  const turn = chipEvFreqs(rec['turn']);
  const river = chipEvFreqs(rec['river']);
  if (!flop || !turn || !river) return null;
  return { flop, turn, river };
}

function sprStages(raw: string | null): SprStage[] {
  const parsed = parseJson(raw);
  if (!Array.isArray(parsed)) return [];
  const out: SprStage[] = [];
  for (const item of parsed) {
    if (!item || typeof item !== 'object') continue;
    const rec = item as Record<string, unknown>;
    if (typeof rec['name'] === 'string' && typeof rec['potSize'] === 'number' && typeof rec['rpValue'] === 'number') {
      out.push({ name: rec['name'], potSize: rec['potSize'], rpValue: rec['rpValue'] });
    }
  }
  return out;
}

function textoDaOpcao(rec: Record<string, unknown>): string | null {
  if (typeof rec['text'] === 'string') return rec['text'];
  return typeof rec['label'] === 'string' ? rec['label'] : null;
}

function opcaoDoBanco(item: unknown, indice: number): ScenarioQuiz['options'][number] | null {
  if (!item || typeof item !== 'object') return null;
  const rec = item as Record<string, unknown>;
  const text = textoDaOpcao(rec);
  if (!text) return null;
  return {
    id: typeof rec['id'] === 'string' ? rec['id'] : String(indice + 1),
    text,
    isCorrect: rec['isCorrect'] === true,
  };
}

function quizDoBanco(row: CenarioBancoRow): ScenarioQuiz {
  const first = row.quizzes?.[0];
  if (!first) return { question: '', options: [], explanation: '' };
  const parsed = parseJson(first.options);
  const options: ScenarioQuiz['options'] = [];
  if (Array.isArray(parsed)) {
    for (const [i, item] of parsed.entries()) {
      const opcao = opcaoDoBanco(item, i);
      if (opcao) options.push(opcao);
    }
  }
  return { question: first.question, options, explanation: first.explanation ?? '' };
}

export function mapearCenarioDoBanco(row: CenarioBancoRow): Scenario | null {
  const stacks = numeroArray(row.stacks);
  const prizes = numeroArray(row.prizes);
  const freqs = streetFreqs(row.defaultStreetFreqs);
  if (!stacks || !prizes || !freqs) return null;

  return {
    id: row.slug,
    name: row.name,
    category: (CATEGORIAS.has(row.category) ? row.category : 'clinical') as ScenarioCategory,
    stacks,
    prizes,
    ipRp: row.ipRp,
    oopRp: row.oopRp,
    ipPos: row.ipPos,
    ipMorph: row.ipMorph ?? undefined,
    oopPos: row.oopPos,
    oopMorph: row.oopMorph ?? undefined,
    verdict: row.verdict ?? '',
    narrativeTitle: row.narrativeTitle ?? row.name,
    narrativeSubtitle: row.narrativeSubtitle ?? '',
    icon: 'fa-database',
    color: 'sky',
    theory: row.theory ?? '',
    exploit: stringArray(row.exploit),
    sprData: sprStages(row.sprData),
    defaultStreetFreqs: freqs,
    quiz: quizDoBanco(row),
  };
}
