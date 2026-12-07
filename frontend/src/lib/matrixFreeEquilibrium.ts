/**
 * Matrix-Free Last-Iterate Equilibrium Engine (OGDA & Chambolle-Pock PDHG).
 * Zero-Any contract with exact cross-runtime parity against wasm-equity/equilibrium.rs
 * and engine/matrix_free_equilibrium.py.
 */

const ZERO_TOL = 1e-14;
const SPECTRAL_ITERS = 25;

export type EquilibriumAlgorithm = 'ogda' | 'pdhg';
export type EquilibriumRuntimeId = 'wasm' | 'typescript';

export interface MatrixGameInput {
  readonly payoffs: readonly number[];
  readonly rows: number;
  readonly cols: number;
  readonly algorithm?: EquilibriumAlgorithm;
  readonly maxIters?: number;
  readonly tol?: number;
  readonly stepScale?: number;
  readonly theta?: number;
}

export interface SparseMatrixGameInput {
  readonly rowPtr: readonly number[];
  readonly colIdx: readonly number[];
  readonly values: readonly number[];
  readonly rows: number;
  readonly cols: number;
  readonly maxIters?: number;
  readonly tol?: number;
  readonly theta?: number;
}

export interface EquilibriumSolveResult {
  readonly algorithm: EquilibriumAlgorithm;
  readonly gameValue: number;
  readonly dualityGap: number;
  readonly converged: boolean;
  readonly iterationsRun: number;
  readonly spectralNorm: number;
  readonly heroStrategy: readonly number[];
  readonly villainStrategy: readonly number[];
}

export interface EquilibriumExecutionAttempt {
  readonly runtime: EquilibriumRuntimeId;
  readonly status: 'succeeded' | 'failed';
  readonly reason?: string;
}

export const EQUILIBRIUM_IMPLEMENTATION_LEVEL = 'analytic' as const;
export const EQUILIBRIUM_ASSUMPTIONS: readonly string[] = [
  'zero-sum-bilinear-saddle-point',
  'probability-simplex-constraints',
  'normalized-payoff-matrix',
];
export const EQUILIBRIUM_LIMITATIONS: readonly string[] = [
  'normal-form-or-depth-limited-subgame-only',
  'requires-explicit-payoff-matrix-or-csr-weights',
];

export interface EquilibriumExecutionEnvelope {
  readonly engineId: 'matrix-free-equilibrium-solver';
  readonly implementationLevel: typeof EQUILIBRIUM_IMPLEMENTATION_LEVEL;
  readonly runtimeUsed: EquilibriumRuntimeId;
  readonly fallbackUsed: boolean;
  readonly attempts: readonly EquilibriumExecutionAttempt[];
  readonly assumptions: readonly string[];
  readonly limitations: readonly string[];
  readonly result: EquilibriumSolveResult;
}

export interface SparsePdhgWasmParams {
  readonly rowPtr: Uint32Array;
  readonly colIdx: Uint32Array;
  readonly values: Float64Array;
  readonly rows: number;
  readonly cols: number;
  readonly maxIters: number;
  readonly tol: number;
  readonly theta: number;
}

export interface EquilibriumWasmExecutor {
  readonly solveOgda: (
    payoffs: Float64Array,
    rows: number,
    cols: number,
    maxIters: number,
    tol: number,
    stepScale: number,
  ) => Float64Array;
  readonly solvePdhg: (
    payoffs: Float64Array,
    rows: number,
    cols: number,
    maxIters: number,
    tol: number,
    theta: number,
  ) => Float64Array;
  readonly solveSparsePdhg: (params: SparsePdhgWasmParams) => Float64Array;
}

export interface EquilibriumGatewayOptions {
  readonly preferredRuntimes?: readonly EquilibriumRuntimeId[];
  readonly wasm?: EquilibriumWasmExecutor | null;
}

interface PayoffOperator {
  readonly rows: number;
  readonly cols: number;
  matvec: (y: Float64Array, out: Float64Array) => void;
  rmatvec: (x: Float64Array, out: Float64Array) => void;
  frobeniusNorm: () => number;
}

export function projectSimplex(values: Float64Array): void {
  const n = values.length;
  if (n === 0) return;
  if (n === 1) {
    values[0] = 1;
    return;
  }

  const sorted = Array.from(values).sort((a, b) => b - a);
  let cumsum = 0;
  let theta = 0;
  for (let idx = 0; idx < n; idx++) {
    const val = sorted[idx] ?? 0;
    cumsum += val;
    const candidateTheta = (cumsum - 1) / (idx + 1);
    if (val - candidateTheta > 0) {
      theta = candidateTheta;
    }
  }

  let sum = 0;
  for (let i = 0; i < n; i++) {
    const proj = Math.max(0, (values[i] ?? 0) - theta);
    values[i] = proj;
    sum += proj;
  }

  if (sum > 0) {
    const inv = 1 / sum;
    for (let i = 0; i < n; i++) {
      values[i] = (values[i] ?? 0) * inv;
    }
  } else {
    values.fill(1 / n);
  }
}

function l2Norm(v: Float64Array): number {
  let acc = 0;
  for (const x of v) {
    acc += x * x;
  }
  return Math.sqrt(acc);
}

function powerIterateSeed(op: PayoffOperator, v: Float64Array): number {
  const m = op.rows;
  const n = op.cols;
  const normV0 = l2Norm(v);
  if (normV0 <= ZERO_TOL) return 0;
  for (let j = 0; j < n; j++) {
    v[j] = (v[j] ?? 0) / normV0;
  }

  const u = new Float64Array(m);
  const w = new Float64Array(n);
  op.matvec(v, u);
  let sigma = l2Norm(u);
  if (sigma <= ZERO_TOL) return 0;

  for (let k = 0; k < SPECTRAL_ITERS; k++) {
    op.matvec(v, u);
    const nu = l2Norm(u);
    if (nu <= ZERO_TOL) break;
    sigma = nu;
    const invU = 1 / nu;
    for (let i = 0; i < m; i++) {
      u[i] = (u[i] ?? 0) * invU;
    }
    op.rmatvec(u, w);
    const nw = l2Norm(w);
    if (nw <= ZERO_TOL) break;
    const invW = 1 / nw;
    for (let j = 0; j < n; j++) {
      v[j] = (w[j] ?? 0) * invW;
    }
  }
  return sigma;
}

function estimateSpectralNorm(op: PayoffOperator): number {
  const frob = op.frobeniusNorm();
  if (frob <= ZERO_TOL) return 0;

  const n = op.cols;
  const v1 = new Float64Array(n);
  for (let j = 0; j < n; j++) {
    v1[j] = 1.0 + 0.31 * (j + 1);
  }
  const s1 = powerIterateSeed(op, v1);

  let s2 = 0;
  if (n >= 2) {
    const v2 = new Float64Array(n);
    for (let j = 0; j < n; j++) {
      const sign = j % 2 === 0 ? 1.0 : -1.0;
      v2[j] = sign * (1.0 + 0.17 * (j + 1));
    }
    s2 = powerIterateSeed(op, v2);
  }

  const sigma = Math.max(s1, s2);
  if (sigma <= ZERO_TOL) return frob;
  return Math.min(sigma * 1.02, frob);
}

function evaluateSaddlePointFromProducts(
  op: PayoffOperator,
  x: Float64Array,
  ay: Float64Array,
  atx: Float64Array,
): { value: number; gap: number } {
  let value = 0;
  let bestHero = Number.NEGATIVE_INFINITY;
  for (let i = 0; i < op.rows; i++) {
    const xi = x[i] ?? 0;
    const ayi = ay[i] ?? 0;
    value += xi * ayi;
    if (ayi > bestHero) bestHero = ayi;
  }
  let bestVillainCounter = Number.POSITIVE_INFINITY;
  for (let j = 0; j < op.cols; j++) {
    const atxj = atx[j] ?? 0;
    if (atxj < bestVillainCounter) bestVillainCounter = atxj;
  }
  return { value, gap: Math.max(0, bestHero - bestVillainCounter) };
}

function evaluateSaddlePoint(
  op: PayoffOperator,
  x: Float64Array,
  y: Float64Array,
  ay: Float64Array,
  atx: Float64Array,
): { value: number; gap: number } {
  op.matvec(y, ay);
  op.rmatvec(x, atx);
  return evaluateSaddlePointFromProducts(op, x, ay, atx);
}

function makeDenseOp(payoffs: readonly number[], rows: number, cols: number): PayoffOperator {
  if (!Number.isInteger(rows) || !Number.isInteger(cols) || rows <= 0 || cols <= 0) {
    throw new Error('rows and cols must be positive');
  }
  if (payoffs.length !== rows * cols) {
    throw new Error('payoffs length must equal rows * cols');
  }
  for (const payoff of payoffs) {
    if (!Number.isFinite(payoff)) {
      throw new TypeError('payoffs must contain only finite numbers');
    }
  }
  return {
    rows,
    cols,
    matvec: (y, out) => {
      for (let i = 0; i < rows; i++) {
        let acc = 0;
        const base = i * cols;
        for (let j = 0; j < cols; j++) {
          acc += (payoffs[base + j] ?? 0) * (y[j] ?? 0);
        }
        out[i] = acc;
      }
    },
    rmatvec: (x, out) => {
      out.fill(0);
      for (let i = 0; i < rows; i++) {
        const xi = x[i] ?? 0;
        if (xi === 0) continue;
        const base = i * cols;
        for (let j = 0; j < cols; j++) {
          out[j] = (out[j] ?? 0) + xi * (payoffs[base + j] ?? 0);
        }
      }
    },
    frobeniusNorm: () => {
      let acc = 0;
      for (const v of payoffs) {
        acc += v * v;
      }
      return Math.sqrt(acc);
    },
  };
}

function makeCsrOp(input: SparseMatrixGameInput): PayoffOperator {
  const { rowPtr, colIdx, values, rows, cols } = input;
  if (!Number.isInteger(rows) || !Number.isInteger(cols) || rows <= 0 || cols <= 0) {
    throw new Error('rows and cols must be positive');
  }
  if (rowPtr.length !== rows + 1) {
    throw new Error('row_ptr length must equal rows + 1');
  }
  if (colIdx.length !== values.length) {
    throw new Error('col_idx and values lengths must match');
  }
  if ((rowPtr[0] ?? -1) !== 0) {
    throw new Error('row_ptr[0] must be 0');
  }
  for (let i = 0; i < rows; i++) {
    const a = rowPtr[i] ?? -1;
    const b = rowPtr[i + 1] ?? -1;
    if (!Number.isInteger(a) || !Number.isInteger(b) || b < a) {
      throw new Error('row_ptr must be non-decreasing');
    }
  }
  if ((rowPtr[rows] ?? -1) !== values.length) {
    throw new Error('row_ptr[rows] must equal values length');
  }
  for (const c of colIdx) {
    if (!Number.isInteger(c) || c < 0 || c >= cols) {
      throw new Error('col_idx out of bounds');
    }
  }
  for (const v of values) {
    if (!Number.isFinite(v)) {
      throw new TypeError('values must contain only finite numbers');
    }
  }
  return {
    rows,
    cols,
    matvec: (y, out) => {
      for (let i = 0; i < rows; i++) {
        const start = rowPtr[i] ?? 0;
        const end = rowPtr[i + 1] ?? 0;
        let acc = 0;
        for (let k = start; k < end; k++) {
          acc += (values[k] ?? 0) * (y[colIdx[k] ?? 0] ?? 0);
        }
        out[i] = acc;
      }
    },
    rmatvec: (x, out) => {
      out.fill(0);
      for (let i = 0; i < rows; i++) {
        const xi = x[i] ?? 0;
        if (xi === 0) continue;
        const start = rowPtr[i] ?? 0;
        const end = rowPtr[i + 1] ?? 0;
        for (let k = start; k < end; k++) {
          const c = colIdx[k] ?? 0;
          out[c] = (out[c] ?? 0) + xi * (values[k] ?? 0);
        }
      }
    },
    frobeniusNorm: () => {
      let acc = 0;
      for (const v of values) {
        acc += v * v;
      }
      return Math.sqrt(acc);
    },
  };
}

function validateCommonParams(maxIters: number, tol: number): void {
  if (!Number.isInteger(maxIters) || maxIters <= 0) {
    throw new Error('max_iters must be positive');
  }
  if (!Number.isFinite(tol) || tol <= 0) {
    throw new Error('tol must be finite and positive');
  }
}

function validateStepScale(stepScale: number): void {
  if (!Number.isFinite(stepScale) || stepScale <= 0 || stepScale > 0.49) {
    throw new Error('step_scale must be finite and in (0, 0.49]');
  }
}

function validateTheta(theta: number): void {
  if (!Number.isFinite(theta) || theta < 0 || theta > 1) {
    throw new Error('theta must be finite and in [0, 1]');
  }
}

function runOgdaOp(
  op: PayoffOperator,
  maxIters: number,
  tol: number,
  stepScale: number,
): EquilibriumSolveResult {
  validateCommonParams(maxIters, tol);
  validateStepScale(stepScale);
  const m = op.rows;
  const n = op.cols;
  const x = new Float64Array(m).fill(1 / m);
  const y = new Float64Array(n).fill(1 / n);
  const spectralNorm = estimateSpectralNorm(op);
  if (spectralNorm === 0) {
    return {
      algorithm: 'ogda',
      gameValue: 0,
      dualityGap: 0,
      converged: true,
      iterationsRun: 0,
      spectralNorm: 0,
      heroStrategy: Array.from(x),
      villainStrategy: Array.from(y),
    };
  }

  const eta = stepScale / spectralNorm;
  let gx = new Float64Array(m);
  let gy = new Float64Array(n);
  op.matvec(y, gx);
  op.rmatvec(x, gy);
  let prevGx = new Float64Array(gx);
  let prevGy = new Float64Array(gy);
  const xNext = new Float64Array(m);
  const yNext = new Float64Array(n);

  let iterationsRun = maxIters;
  let finalValue = 0;
  let finalGap = 0;

  for (let iter = 1; iter <= maxIters; iter++) {
    for (let i = 0; i < m; i++) {
      xNext[i] = (x[i] ?? 0) + eta * (2 * (gx[i] ?? 0) - (prevGx[i] ?? 0));
    }
    projectSimplex(xNext);

    for (let j = 0; j < n; j++) {
      yNext[j] = (y[j] ?? 0) - eta * (2 * (gy[j] ?? 0) - (prevGy[j] ?? 0));
    }
    projectSimplex(yNext);

    const tmpGx = prevGx;
    prevGx = gx;
    gx = tmpGx;

    const tmpGy = prevGy;
    prevGy = gy;
    gy = tmpGy;

    x.set(xNext);
    y.set(yNext);

    op.matvec(y, gx);
    op.rmatvec(x, gy);

    if (iter % 10 === 0 || iter === maxIters) {
      const { value, gap } = evaluateSaddlePointFromProducts(op, x, gx, gy);
      finalValue = value;
      finalGap = gap;
      if (gap <= tol) {
        iterationsRun = iter;
        break;
      }
    }
  }

  return {
    algorithm: 'ogda',
    gameValue: finalValue,
    dualityGap: finalGap,
    converged: finalGap <= tol,
    iterationsRun,
    spectralNorm,
    heroStrategy: Array.from(x),
    villainStrategy: Array.from(y),
  };
}

function runPdhgOp(
  op: PayoffOperator,
  maxIters: number,
  tol: number,
  theta: number,
): EquilibriumSolveResult {
  validateCommonParams(maxIters, tol);
  validateTheta(theta);
  const m = op.rows;
  const n = op.cols;
  const x = new Float64Array(m).fill(1 / m);
  const y = new Float64Array(n).fill(1 / n);
  const spectralNorm = estimateSpectralNorm(op);
  if (spectralNorm === 0) {
    return {
      algorithm: 'pdhg',
      gameValue: 0,
      dualityGap: 0,
      converged: true,
      iterationsRun: 0,
      spectralNorm: 0,
      heroStrategy: Array.from(x),
      villainStrategy: Array.from(y),
    };
  }

  const step = 0.9 / spectralNorm;
  const xBar = new Float64Array(x);
  const xNext = new Float64Array(m);
  const ay = new Float64Array(m);
  const atxBar = new Float64Array(n);

  let iterationsRun = maxIters;
  let finalValue = 0;
  let finalGap = 0;

  for (let iter = 1; iter <= maxIters; iter++) {
    op.matvec(y, ay);
    for (let i = 0; i < m; i++) {
      xNext[i] = (x[i] ?? 0) + step * (ay[i] ?? 0);
    }
    projectSimplex(xNext);

    for (let i = 0; i < m; i++) {
      xBar[i] = (xNext[i] ?? 0) + theta * ((xNext[i] ?? 0) - (x[i] ?? 0));
    }
    x.set(xNext);

    op.rmatvec(xBar, atxBar);
    for (let j = 0; j < n; j++) {
      y[j] = (y[j] ?? 0) - step * (atxBar[j] ?? 0);
    }
    projectSimplex(y);

    if (iter % 10 === 0 || iter === maxIters) {
      const { value, gap } = evaluateSaddlePoint(op, x, y, ay, atxBar);
      finalValue = value;
      finalGap = gap;
      if (gap <= tol) {
        iterationsRun = iter;
        break;
      }
    }
  }

  return {
    algorithm: 'pdhg',
    gameValue: finalValue,
    dualityGap: finalGap,
    converged: finalGap <= tol,
    iterationsRun,
    spectralNorm,
    heroStrategy: Array.from(x),
    villainStrategy: Array.from(y),
  };
}

export function solveMatrixGameOgda(input: MatrixGameInput): EquilibriumSolveResult {
  const op = makeDenseOp(input.payoffs, input.rows, input.cols);
  return runOgdaOp(op, input.maxIters ?? 2000, input.tol ?? 1e-6, input.stepScale ?? 0.45);
}

export function solveMatrixGamePdhg(input: MatrixGameInput): EquilibriumSolveResult {
  const op = makeDenseOp(input.payoffs, input.rows, input.cols);
  return runPdhgOp(op, input.maxIters ?? 2000, input.tol ?? 1e-6, input.theta ?? 1.0);
}

export function solveSparseGamePdhg(input: SparseMatrixGameInput): EquilibriumSolveResult {
  const op = makeCsrOp(input);
  return runPdhgOp(op, input.maxIters ?? 2000, input.tol ?? 1e-6, input.theta ?? 1.0);
}

export function unpackEquilibriumWasmOutput(
  raw: Float64Array,
  rows: number,
  cols: number,
  algorithm: EquilibriumAlgorithm,
  tol: number,
): EquilibriumSolveResult {
  if (raw.length !== 4 + rows + cols) {
    throw new Error(`Unexpected WASM equilibrium buffer length: ${raw.length}`);
  }
  const gameValue = raw[0] ?? 0;
  const dualityGap = raw[1] ?? 0;
  const iterationsRun = Math.round(raw[2] ?? 0);
  const spectralNorm = raw[3] ?? 0;
  const heroStrategy = Array.from(raw.subarray(4, 4 + rows));
  const villainStrategy = Array.from(raw.subarray(4 + rows, 4 + rows + cols));
  return {
    algorithm,
    gameValue,
    dualityGap,
    converged: dualityGap <= tol,
    iterationsRun,
    spectralNorm,
    heroStrategy,
    villainStrategy,
  };
}

function buildEquilibriumEnvelope(
  runtimeUsed: EquilibriumRuntimeId,
  attempts: readonly EquilibriumExecutionAttempt[],
  result: EquilibriumSolveResult,
): EquilibriumExecutionEnvelope {
  return {
    engineId: 'matrix-free-equilibrium-solver',
    implementationLevel: EQUILIBRIUM_IMPLEMENTATION_LEVEL,
    runtimeUsed,
    fallbackUsed: attempts.some((a) => a.status === 'failed'),
    attempts,
    assumptions: EQUILIBRIUM_ASSUMPTIONS,
    limitations: EQUILIBRIUM_LIMITATIONS,
    result,
  };
}

function tryExecuteWasmRuntime(
  wasm: EquilibriumWasmExecutor | null | undefined,
  executeWasm: (wasm: EquilibriumWasmExecutor) => EquilibriumSolveResult,
  attempts: EquilibriumExecutionAttempt[],
): { envelope?: EquilibriumExecutionEnvelope; error?: Error } {
  if (!wasm) {
    const msg = 'WASM executor unavailable in current environment';
    attempts.push({ runtime: 'wasm', status: 'failed', reason: msg });
    return { error: new Error(msg) };
  }
  try {
    const result = executeWasm(wasm);
    attempts.push({ runtime: 'wasm', status: 'succeeded' });
    return { envelope: buildEquilibriumEnvelope('wasm', attempts, result) };
  } catch (err) {
    const msg = err instanceof Error ? err.message : String(err);
    attempts.push({ runtime: 'wasm', status: 'failed', reason: msg });
    return { error: new Error(msg) };
  }
}

function tryExecuteTsRuntime(
  executeTs: () => EquilibriumSolveResult,
  attempts: EquilibriumExecutionAttempt[],
): { envelope?: EquilibriumExecutionEnvelope; error?: Error } {
  try {
    const result = executeTs();
    attempts.push({ runtime: 'typescript', status: 'succeeded' });
    return { envelope: buildEquilibriumEnvelope('typescript', attempts, result) };
  } catch (err) {
    const msg = err instanceof Error ? err.message : String(err);
    attempts.push({ runtime: 'typescript', status: 'failed', reason: msg });
    return { error: new Error(msg) };
  }
}

function runEquilibriumGateway(
  options: EquilibriumGatewayOptions,
  executeWasm: (wasm: EquilibriumWasmExecutor) => EquilibriumSolveResult,
  executeTs: () => EquilibriumSolveResult,
): EquilibriumExecutionEnvelope {
  const order = options.preferredRuntimes ?? (options.wasm ? ['wasm', 'typescript'] : ['typescript']);
  const attempts: EquilibriumExecutionAttempt[] = [];
  let lastError: Error | undefined;

  for (const runtime of order) {
    const outcome =
      runtime === 'wasm'
        ? tryExecuteWasmRuntime(options.wasm, executeWasm, attempts)
        : tryExecuteTsRuntime(executeTs, attempts);
    if (outcome.envelope) {
      return outcome.envelope;
    }
    lastError = outcome.error;
  }

  throw Object.assign(lastError ?? new Error('No equilibrium runtime succeeded'), { attempts });
}

export function executeMatrixFreeEquilibrium(
  input: MatrixGameInput,
  options: EquilibriumGatewayOptions = {},
): EquilibriumExecutionEnvelope {
  const algorithm: EquilibriumAlgorithm = input.algorithm ?? 'pdhg';
  const maxIters = input.maxIters ?? 2000;
  const tol = input.tol ?? 1e-6;
  const stepScale = input.stepScale ?? 0.45;
  const theta = input.theta ?? 1.0;

  // Validate upfront before crossing WASM ABI
  makeDenseOp(input.payoffs, input.rows, input.cols);
  validateCommonParams(maxIters, tol);
  if (algorithm === 'ogda') {
    validateStepScale(stepScale);
  } else {
    validateTheta(theta);
  }

  return runEquilibriumGateway(
    options,
    (wasm) => {
      const buf = new Float64Array(input.payoffs);
      const raw =
        algorithm === 'ogda'
          ? wasm.solveOgda(buf, input.rows, input.cols, maxIters, tol, stepScale)
          : wasm.solvePdhg(buf, input.rows, input.cols, maxIters, tol, theta);
      return unpackEquilibriumWasmOutput(raw, input.rows, input.cols, algorithm, tol);
    },
    () =>
      algorithm === 'ogda'
        ? solveMatrixGameOgda({ ...input, maxIters, tol, stepScale })
        : solveMatrixGamePdhg({ ...input, maxIters, tol, theta }),
  );
}

export function executeSparseMatrixFreeEquilibrium(
  input: SparseMatrixGameInput,
  options: EquilibriumGatewayOptions = {},
): EquilibriumExecutionEnvelope {
  const maxIters = input.maxIters ?? 2000;
  const tol = input.tol ?? 1e-6;
  const theta = input.theta ?? 1.0;

  makeCsrOp(input);
  validateCommonParams(maxIters, tol);
  validateTheta(theta);

  return runEquilibriumGateway(
    options,
    (wasm) => {
      const raw = wasm.solveSparsePdhg({
        rowPtr: new Uint32Array(input.rowPtr),
        colIdx: new Uint32Array(input.colIdx),
        values: new Float64Array(input.values),
        rows: input.rows,
        cols: input.cols,
        maxIters,
        tol,
        theta,
      });
      return unpackEquilibriumWasmOutput(raw, input.rows, input.cols, 'pdhg', tol);
    },
    () => solveSparseGamePdhg({ ...input, maxIters, tol, theta }),
  );
}
