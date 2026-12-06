import initWasm, {
  solve_matrix_game_ogda_wasm,
  solve_matrix_game_pdhg_wasm,
  solve_sparse_game_pdhg_wasm,
} from '@/lib/engine/generated/vitoi_equity_engine';
import type { EquilibriumWasmExecutor } from '@/lib/matrixFreeEquilibrium';

let browserInitPromise: Promise<void> | undefined;

export async function createEquilibriumBrowserWasmExecutor(): Promise<EquilibriumWasmExecutor> {
  if (!browserInitPromise) {
    browserInitPromise = initWasm({ module_or_path: '/wasm/vitoi_equity_engine_bg.wasm' })
      .then(() => undefined)
      .catch((err: unknown) => {
        browserInitPromise = undefined;
        throw err;
      });
  }
  await browserInitPromise;
  return {
    solveOgda: (payoffs, rows, cols, maxIters, tol, stepScale) =>
      solve_matrix_game_ogda_wasm(payoffs, rows, cols, maxIters, tol, stepScale),
    solvePdhg: (payoffs, rows, cols, maxIters, tol, theta) =>
      solve_matrix_game_pdhg_wasm(payoffs, rows, cols, maxIters, tol, theta),
    solveSparsePdhg: (rowPtr, colIdx, values, rows, cols, maxIters, tol, theta) =>
      solve_sparse_game_pdhg_wasm(rowPtr, colIdx, values, rows, cols, maxIters, tol, theta),
  };
}
