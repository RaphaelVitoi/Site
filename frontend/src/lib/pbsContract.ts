/**
 * Unified Public Belief State (PBS) contract + bridge into depth-limited Matrix-Free solving.
 * Zero-Any Zod v4 contract aligned with engine/game_theory_solvers.py::PublicBeliefState.
 */

import { z } from 'zod';
import {
  executeMatrixFreeEquilibrium,
  type EquilibriumAlgorithm,
  type EquilibriumExecutionAttempt,
  type EquilibriumRuntimeId,
  type EquilibriumWasmExecutor,
} from '@/lib/matrixFreeEquilibrium';

const EPSILON = 1e-12;
const CARD_RE = /^[2-9TJQKA][cdhs]$/;

export const CardStringSchema = z.string().regex(CARD_RE, 'Invalid card notation (expected e.g. Ah, Kd, 2c)');

export const PbsRangeBeliefSchema = z
  .record(z.string().min(1), z.number().finite().nonnegative())
  .refine((range) => Object.values(range).reduce((acc, w) => acc + w, 0) > EPSILON, {
    message: 'Range belief distribution must have positive total probability mass',
  });

export const PublicBeliefStateSchema = z
  .object({
    board: z
      .array(CardStringSchema)
      .max(5)
      .refine((cards) => new Set(cards).size === cards.length, {
        message: 'Board cards must be unique',
      }),
    pot: z.number().finite().positive(),
    effectiveStack: z.number().finite().nonnegative(),
    heroRange: PbsRangeBeliefSchema,
    villainRange: PbsRangeBeliefSchema,
    heroRangeEntropyBits: z.number().finite().nonnegative(),
    villainRangeEntropyBits: z.number().finite().nonnegative(),
    isTerminal: z.boolean(),
  })
  .strict();

export type PublicBeliefState = z.infer<typeof PublicBeliefStateSchema>;

export const PbsCreateInputSchema = z
  .object({
    board: z
      .array(CardStringSchema)
      .max(5)
      .refine((cards) => new Set(cards).size === cards.length, {
        message: 'Board cards must be unique',
      }),
    pot: z.number().finite().positive(),
    effectiveStack: z.number().finite().nonnegative(),
    heroRange: PbsRangeBeliefSchema,
    villainRange: PbsRangeBeliefSchema,
    isTerminal: z.boolean().optional(),
  })
  .strict();

export type PbsCreateInput = z.infer<typeof PbsCreateInputSchema>;

export const PbsActionSchema = z.string().min(1).max(32);

export const PbsSubgamePayoffSchema = z
  .object({
    heroActions: z
      .array(PbsActionSchema)
      .min(1)
      .refine((actions) => new Set(actions).size === actions.length, {
        message: 'heroActions must contain unique labels',
      }),
    villainActions: z
      .array(PbsActionSchema)
      .min(1)
      .refine((actions) => new Set(actions).size === actions.length, {
        message: 'villainActions must contain unique labels',
      }),
    payoffMatrix: z.array(z.number().finite()).min(1),
    algorithm: z.enum(['ogda', 'pdhg']).optional(),
    maxIters: z.number().int().positive().max(20000).optional(),
    tol: z.number().finite().positive().optional(),
  })
  .strict()
  .refine((spec) => spec.payoffMatrix.length === spec.heroActions.length * spec.villainActions.length, {
    message: 'payoffMatrix length must equal heroActions.length * villainActions.length',
  });

export type PbsSubgamePayoffSpec = z.infer<typeof PbsSubgamePayoffSchema>;

export interface PbsSolveResult {
  readonly engineId: 'rebel-pbs-adapter';
  readonly solverEngineId: 'matrix-free-equilibrium-solver';
  readonly runtimeUsed: EquilibriumRuntimeId;
  readonly fallbackUsed: boolean;
  readonly attempts: readonly EquilibriumExecutionAttempt[];
  readonly pbs: PublicBeliefState;
  readonly algorithm: EquilibriumAlgorithm;
  readonly gameValue: number;
  readonly dualityGap: number;
  readonly converged: boolean;
  readonly iterationsRun: number;
  readonly heroPolicy: Readonly<Record<string, number>>;
  readonly villainPolicy: Readonly<Record<string, number>>;
  readonly assumptions: readonly string[];
  readonly limitations: readonly string[];
}

export function computeRangeEntropyBits(range: Readonly<Record<string, number>>): number {
  const weights = Object.values(range);
  let total = 0;
  for (const w of weights) {
    if (w > 0) total += w;
  }
  if (total <= EPSILON) return 0;

  let entropy = 0;
  for (const w of weights) {
    if (w > 0) {
      const p = w / total;
      entropy -= p * Math.log2(p + EPSILON);
    }
  }
  return Math.max(0, entropy);
}

export function createPublicBeliefState(rawInput: PbsCreateInput): PublicBeliefState {
  const parsed = PbsCreateInputSchema.parse(rawInput);
  return PublicBeliefStateSchema.parse({
    board: parsed.board,
    pot: parsed.pot,
    effectiveStack: parsed.effectiveStack,
    heroRange: parsed.heroRange,
    villainRange: parsed.villainRange,
    heroRangeEntropyBits: computeRangeEntropyBits(parsed.heroRange),
    villainRangeEntropyBits: computeRangeEntropyBits(parsed.villainRange),
    isTerminal: parsed.isTerminal ?? false,
  });
}

function zipPolicy(
  actions: readonly string[],
  probs: readonly number[],
): Readonly<Record<string, number>> {
  const policy: Record<string, number> = {};
  for (let i = 0; i < actions.length; i++) {
    const label = actions[i];
    if (label !== undefined) {
      policy[label] = probs[i] ?? 0;
    }
  }
  return policy;
}

export function solvePbsDepthLimitedSubgame(
  pbsInput: PublicBeliefState,
  payoffSpecInput: PbsSubgamePayoffSpec,
  options: {
    readonly preferredRuntimes?: readonly EquilibriumRuntimeId[];
    readonly wasm?: EquilibriumWasmExecutor | null;
  } = {},
): PbsSolveResult {
  const pbs = PublicBeliefStateSchema.parse(pbsInput);
  if (pbs.isTerminal) {
    throw new Error('Cannot solve depth-limited subgame on a terminal PBS');
  }
  const spec = PbsSubgamePayoffSchema.parse(payoffSpecInput);
  const envelope = executeMatrixFreeEquilibrium(
    {
      payoffs: spec.payoffMatrix,
      rows: spec.heroActions.length,
      cols: spec.villainActions.length,
      ...(spec.algorithm !== undefined ? { algorithm: spec.algorithm } : {}),
      ...(spec.maxIters !== undefined ? { maxIters: spec.maxIters } : {}),
      ...(spec.tol !== undefined ? { tol: spec.tol } : {}),
    },
    options,
  );

  return {
    engineId: 'rebel-pbs-adapter',
    solverEngineId: envelope.engineId,
    runtimeUsed: envelope.runtimeUsed,
    fallbackUsed: envelope.fallbackUsed,
    attempts: envelope.attempts,
    pbs,
    algorithm: envelope.result.algorithm,
    gameValue: envelope.result.gameValue,
    dualityGap: envelope.result.dualityGap,
    converged: envelope.result.converged,
    iterationsRun: envelope.result.iterationsRun,
    heroPolicy: zipPolicy(spec.heroActions, envelope.result.heroStrategy),
    villainPolicy: zipPolicy(spec.villainActions, envelope.result.villainStrategy),
    assumptions: ['zero-sum-matrix-subgame-payoff', 'normalized-input-ranges'],
    limitations: ['no-trained-pbs-value-network', 'no-self-play-rl'],
  };
}
