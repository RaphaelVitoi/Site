import { existsSync, readFileSync } from 'node:fs';
import path from 'node:path';
import initWasm, {
  initSync,
  solve_matrix_game_ogda_wasm,
  solve_matrix_game_pdhg_wasm,
  solve_sparse_game_pdhg_wasm,
} from '@/lib/engine/generated/vitoi_equity_engine';
import type { EquilibriumWasmExecutor } from '@/lib/matrixFreeEquilibrium';

let initialization: Promise<void> | undefined;

function initializeEquilibriumWasm(): Promise<void> {
  if (initialization) return initialization;
  initialization = (async () => {
    const cwd = process.cwd();
    const candidates = [
      path.resolve(__dirname, 'engine/generated/vitoi_equity_engine_bg.wasm'),
      path.resolve(cwd, 'src/lib/engine/generated/vitoi_equity_engine_bg.wasm'),
      path.resolve(cwd, 'frontend/src/lib/engine/generated/vitoi_equity_engine_bg.wasm'),
      path.resolve(cwd, 'public/wasm/vitoi_equity_engine_bg.wasm'),
      path.resolve(cwd, 'frontend/public/wasm/vitoi_equity_engine_bg.wasm'),
    ];
    const wasmPath = candidates.find(existsSync);
    if (!wasmPath) {
      await initWasm();
      return;
    }
    const wasmBytes = readFileSync(wasmPath);
    try {
      initSync({ module: new WebAssembly.Module(wasmBytes) });
    } catch {
      await initWasm(wasmBytes.buffer);
    }
  })().catch((err: unknown) => {
    initialization = undefined;
    throw err;
  });
  return initialization;
}

export async function createEquilibriumNodeWasmExecutor(): Promise<EquilibriumWasmExecutor> {
  await initializeEquilibriumWasm();
  return {
    solveOgda: (payoffs, rows, cols, maxIters, tol, stepScale) =>
      solve_matrix_game_ogda_wasm(payoffs, rows, cols, maxIters, tol, stepScale),
    solvePdhg: (payoffs, rows, cols, maxIters, tol, theta) =>
      solve_matrix_game_pdhg_wasm(payoffs, rows, cols, maxIters, tol, theta),
    solveSparsePdhg: ({ rowPtr, colIdx, values, rows, cols, maxIters, tol, theta }) =>
      solve_sparse_game_pdhg_wasm(rowPtr, colIdx, values, rows, cols, maxIters, tol, theta),
  };
}
