/// <reference types="jest" />

import { TextDecoder, TextEncoder } from 'node:util';
import {
  executeMatrixFreeEquilibrium,
  executeSparseMatrixFreeEquilibrium,
  solveMatrixGameOgda,
  solveMatrixGamePdhg,
  solveSparseGamePdhg,
} from '../../lib/matrixFreeEquilibrium';
import { createPublicBeliefState, solvePbsDepthLimitedSubgame } from '../../lib/pbsContract';

Object.assign(globalThis, { TextDecoder, TextEncoder });

async function nodeWasmExecutor() {
  const { createEquilibriumNodeWasmExecutor } = await import('../../lib/equilibriumWasmRuntime.node');
  return createEquilibriumNodeWasmExecutor();
}

describe('Matrix-Free Equilibrium WASM & PBS parity', () => {
  it('converges Matching Pennies and Rock-Paper-Scissors with WASM == TS parity', async () => {
    const wasm = await nodeWasmExecutor();

    // Matching Pennies
    const mpPayoffs = [1, -1, -1, 1];
    const mpWasm = executeMatrixFreeEquilibrium(
      { payoffs: mpPayoffs, rows: 2, cols: 2, algorithm: 'ogda', maxIters: 2000, tol: 1e-7 },
      { wasm, preferredRuntimes: ['wasm', 'typescript'] },
    );
    const mpTs = solveMatrixGameOgda({ payoffs: mpPayoffs, rows: 2, cols: 2, maxIters: 2000, tol: 1e-7 });

    expect(mpWasm.runtimeUsed).toBe('wasm');
    expect(mpWasm.fallbackUsed).toBe(false);
    expect(mpWasm.result.dualityGap).toBeLessThan(1e-5);
    expect(Math.abs(mpWasm.result.gameValue - mpTs.gameValue)).toBeLessThan(1e-12);
    expect(mpWasm.result.heroStrategy[0]).toBeCloseTo(0.5, 4);
    expect(mpWasm.result.villainStrategy[0]).toBeCloseTo(0.5, 4);

    // Rock-Paper-Scissors
    const rpsPayoffs = [0, -1, 1, 1, 0, -1, -1, 1, 0];
    const rpsWasm = executeMatrixFreeEquilibrium(
      { payoffs: rpsPayoffs, rows: 3, cols: 3, algorithm: 'pdhg', maxIters: 2000, tol: 1e-7 },
      { wasm, preferredRuntimes: ['wasm'] },
    );
    const rpsTs = solveMatrixGamePdhg({ payoffs: rpsPayoffs, rows: 3, cols: 3, maxIters: 2000, tol: 1e-7 });
    expect(Math.abs(rpsWasm.result.gameValue - rpsTs.gameValue)).toBeLessThan(1e-12);
    for (const p of [...rpsWasm.result.heroStrategy, ...rpsWasm.result.villainStrategy]) {
      expect(p).toBeCloseTo(1 / 3, 4);
    }
  });

  it('solves asymmetric Clairvoyance River Game (P=1, B=2) to exact 1/3 vs 2/3 Nash', async () => {
    const wasm = await nodeWasmExecutor();
    const payoffs = [1.5, 0.5, 0.5, 1.0];
    const envelope = executeMatrixFreeEquilibrium(
      { payoffs, rows: 2, cols: 2, algorithm: 'pdhg', maxIters: 4000, tol: 1e-7 },
      { wasm, preferredRuntimes: ['wasm'] },
    );

    expect(envelope.result.dualityGap).toBeLessThan(1e-5);
    expect(envelope.result.gameValue).toBeCloseTo(5 / 6, 4);
    expect(envelope.result.heroStrategy[0]).toBeCloseTo(1 / 3, 4);
    expect(envelope.result.heroStrategy[1]).toBeCloseTo(2 / 3, 4);
    expect(envelope.result.villainStrategy[0]).toBeCloseTo(1 / 3, 4);
    expect(envelope.result.villainStrategy[1]).toBeCloseTo(2 / 3, 4);
  });

  it('maintains sparse CSR PDHG parity via executeSparseMatrixFreeEquilibrium with provenance', async () => {
    const wasm = await nodeWasmExecutor();
    const rowPtr = [0, 1, 3, 5];
    const colIdx = [1, 0, 2, 0, 1];
    const values = [2.0, -1.0, 1.5, 0.5, -2.0];

    const envelope = executeSparseMatrixFreeEquilibrium(
      { rowPtr, colIdx, values, rows: 3, cols: 3, maxIters: 1500, tol: 1e-7, theta: 1.0 },
      { wasm, preferredRuntimes: ['wasm', 'typescript'] },
    );
    const tsRes = solveSparseGamePdhg({ rowPtr, colIdx, values, rows: 3, cols: 3, maxIters: 1500, tol: 1e-7 });

    expect(envelope.runtimeUsed).toBe('wasm');
    expect(envelope.fallbackUsed).toBe(false);
    expect(envelope.implementationLevel).toBe('analytic');
    expect(envelope.assumptions.length).toBeGreaterThan(0);
    expect(envelope.limitations.length).toBeGreaterThan(0);

    const wasmRes = envelope.result;
    expect(wasmRes.iterationsRun).toBe(tsRes.iterationsRun);
    expect(Math.abs(wasmRes.gameValue - tsRes.gameValue)).toBeLessThan(1e-12);
    for (let i = 0; i < 3; i++) {
      expect(Math.abs((wasmRes.heroStrategy[i] ?? 0) - (tsRes.heroStrategy[i] ?? 0))).toBeLessThan(1e-12);
      expect(Math.abs((wasmRes.villainStrategy[i] ?? 0) - (tsRes.villainStrategy[i] ?? 0))).toBeLessThan(1e-12);
    }
  });

  it('bridges validated PublicBeliefState into depth-limited WASM subgame solving', async () => {
    const wasm = await nodeWasmExecutor();
    const pbs = createPublicBeliefState({
      board: ['Ah', 'Kd', '2c'],
      pot: 1,
      effectiveStack: 2,
      heroRange: { AsAc: 0.5, '7d2s': 0.5 },
      villainRange: { KhQs: 0.5, JsTs: 0.5 },
    });

    expect(pbs.heroRangeEntropyBits).toBeCloseTo(1.0, 5);
    expect(pbs.villainRangeEntropyBits).toBeCloseTo(1.0, 5);

    const solved = solvePbsDepthLimitedSubgame(
      pbs,
      {
        heroActions: ['CheckBluff', 'BetBluff'],
        villainActions: ['Call', 'Fold'],
        payoffMatrix: [1.5, 0.5, 0.5, 1.0],
        algorithm: 'pdhg',
        maxIters: 4000,
        tol: 1e-7,
      },
      { wasm, preferredRuntimes: ['wasm', 'typescript'] },
    );

    expect(solved.runtimeUsed).toBe('wasm');
    expect(solved.fallbackUsed).toBe(false);
    expect(solved.heroPolicy['BetBluff']).toBeCloseTo(2 / 3, 4);
    expect(solved.villainPolicy['Call']).toBeCloseTo(1 / 3, 4);
  });

  it('fails closed on invalid PBS or payoff inputs without silent coercion', () => {
    expect(() =>
      createPublicBeliefState({
        board: ['Ah', 'Ah'],
        pot: 1,
        effectiveStack: 10,
        heroRange: { AsAc: 1 },
        villainRange: { KhKd: 1 },
      }),
    ).toThrow('Board cards must be unique');

    expect(() =>
      executeMatrixFreeEquilibrium({ payoffs: [Number.NaN, 0, 0, 1], rows: 2, cols: 2 }),
    ).toThrow('payoffs must contain only finite numbers');
  });

  it('rejects invalid stepScale/theta upfront before invoking WASM and rejects duplicate PBS action labels', () => {
    const wasmSpy = {
      solveOgda: jest.fn(() => new Float64Array(0)),
      solvePdhg: jest.fn(() => new Float64Array(0)),
      solveSparsePdhg: jest.fn(() => new Float64Array(0)),
    };

    expect(() =>
      executeMatrixFreeEquilibrium(
        { payoffs: [1, -1, -1, 1], rows: 2, cols: 2, algorithm: 'ogda', stepScale: 0.9 },
        { wasm: wasmSpy, preferredRuntimes: ['wasm', 'typescript'] },
      ),
    ).toThrow('step_scale');

    expect(() =>
      executeMatrixFreeEquilibrium(
        { payoffs: [1, -1, -1, 1], rows: 2, cols: 2, algorithm: 'pdhg', theta: 1.5 },
        { wasm: wasmSpy, preferredRuntimes: ['wasm', 'typescript'] },
      ),
    ).toThrow('theta');

    expect(wasmSpy.solveOgda).not.toHaveBeenCalled();
    expect(wasmSpy.solvePdhg).not.toHaveBeenCalled();
    expect(wasmSpy.solveSparsePdhg).not.toHaveBeenCalled();

    const pbs = createPublicBeliefState({
      board: ['Ah', 'Kd', '2c'],
      pot: 1,
      effectiveStack: 2,
      heroRange: { AsAc: 1 },
      villainRange: { KhQs: 1 },
    });

    expect(() =>
      solvePbsDepthLimitedSubgame(pbs, {
        heroActions: ['Bet', 'Bet'],
        villainActions: ['Call', 'Fold'],
        payoffMatrix: [1, 0, 0, 1],
      }),
    ).toThrow('heroActions must contain unique labels');

    expect(() =>
      solvePbsDepthLimitedSubgame(pbs, {
        heroActions: ['Check', 'Bet'],
        villainActions: ['Call', 'Call'],
        payoffMatrix: [1, 0, 0, 1],
      }),
    ).toThrow('villainActions must contain unique labels');
  });
});
