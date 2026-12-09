/**
 * IDENTITY: Claudico Action Translator (pseudo-harmonic mapping)
 * PATH: src/lib/claudicoTranslate.ts
 * ROLE: Mapeia aposta contínua fora da árvore para os nós discretos vizinhos
 * com a relação harmônica do Claudico/Libratus — gêmeo TS de
 * `engine/game_theory_solvers.py::ClaudicoActionTranslator.pseudo_harmonic_mapping`,
 * usado como fallback local rotulado do painel de fronteira quando o
 * backend Python está offline.
 *
 * $$w_1 = \frac{B_2 - B}{B_2 - B_1} \cdot \frac{B_1 + \text{Pot}}{B + \text{Pot}}$$
 */

export interface ClaudicoTranslateInput {
  readonly actualBet: number;
  readonly allowedBets: readonly number[];
  readonly potSize: number;
}

export function pseudoHarmonicMapping(input: ClaudicoTranslateInput): Record<number, number> {
  const { actualBet, potSize } = input;
  const sortedBets = [...input.allowedBets].sort((a, b) => a - b);

  if (sortedBets.length === 0) return { [actualBet]: 1 };
  const first = sortedBets[0] as number;
  const last = sortedBets[sortedBets.length - 1] as number;
  if (actualBet <= first) return { [first]: 1 };
  if (actualBet >= last) return { [last]: 1 };

  let b1 = first;
  let b2 = last;
  for (let i = 0; i < sortedBets.length - 1; i++) {
    const lo = sortedBets[i] as number;
    const hi = sortedBets[i + 1] as number;
    if (lo <= actualBet && actualBet <= hi) {
      b1 = lo;
      b2 = hi;
      break;
    }
  }

  if (Math.abs(b1 - b2) < 1e-12) return { [b1]: 1 };

  const frac = (b2 - actualBet) / (b2 - b1);
  const potAdj = (b1 + potSize) / (actualBet + potSize);
  const weightB1 = Math.max(0, Math.min(1, frac * potAdj));
  return { [b1]: weightB1, [b2]: 1 - weightB1 };
}
