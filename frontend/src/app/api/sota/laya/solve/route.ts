/**
 * @file route.ts
 * @path frontend/src/app/api/sota/laya/solve/route.ts
 * @role Rota Next.js App Router para Solver Bridge System-1 (Laya Multilingual).
 *
 * Expõe a modulação paramétrica S1 de solvers analíticos e frameworks
 * (CFR+, Monte Carlo, TimesFM 2.5/3.0, Google Dream-RSI, Pluribus, DeepStack)
 * diretamente para componentes React e Web Workers no frontend.
 *
 * @format
 */

import { NextResponse } from 'next/server';
import {
  CANONICAL_LAYA_MODEL,
  adaptForSolverClient,
  simularPredicaoHeuristica,
  type LayaPredictionPayload,
  type LayaSolverBridgePayload,
} from '@/lib/laya';
import { CorpoExcedeLimiteError, lerCorpoComLimite } from '@/lib/server/limited-body';
import { requireOperatorSession } from '@/lib/server/operator-gateway';

const MAX_LAYA_BODY_BYTES = 65_536;

export interface LayaSolveRequest {
  solver_name?: string;
  state?: string | Record<string, unknown>;
  base_parameters?: Record<string, unknown>;
  questions?: Record<string, { type: 'choice' | 'score' | 'noul'; instructions?: string; criteria?: unknown }>;
  prediction?: LayaPredictionPayload;
  model?: string;
}

export interface LayaSolveResponse {
  status: 'SUCCESS' | 'ERROR';
  bridge_result?: LayaSolverBridgePayload;
  /** true quando o bridge_result derivou da simulação TS (upstream :8192 indisponível). */
  simulation?: boolean;
  error?: string;
}

const LAYA_SERVICE_BASE = process.env['LAYA_SERVICE_URL'] || 'http://127.0.0.1:8192';
// Predict real no :8192 mede ~30s no cold (carga das heads) e ~1.7s warm
// (medido 2026-12-15); 800ms derrubava todo solve real para o fallback TS.
const UPSTREAM_TIMEOUT_MS = Number(process.env['LAYA_UPSTREAM_TIMEOUT_MS']) || 60_000;

async function tryFetchUpstreamSolve(
  solverName: string,
  state: string | Record<string, unknown>,
  baseParameters?: Record<string, unknown>,
  model?: string,
): Promise<LayaSolverBridgePayload | null> {
  try {
    const res = await fetch(`${LAYA_SERVICE_BASE}/solve`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        solver_name: solverName,
        state: typeof state === 'string' ? state : JSON.stringify(state),
        base_parameters: baseParameters,
        model: model || CANONICAL_LAYA_MODEL,
      }),
      signal: AbortSignal.timeout(UPSTREAM_TIMEOUT_MS),
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const json = await res.json().catch(() => null);
    if (json?.status === 'SUCCESS' && json.bridge_result) {
      return json.bridge_result as LayaSolverBridgePayload;
    }
    if (json?.status === 'SUCCESS' && json.solver_bridge) {
      return json.solver_bridge as LayaSolverBridgePayload;
    }
    return null;
  } catch {
    return null;
  }
}

export async function POST(request: Request): Promise<NextResponse<LayaSolveResponse>> {
  const guard = await requireOperatorSession(undefined, request);
  if (!guard.ok) return guard.response as NextResponse<LayaSolveResponse>;

  let rawBody: string;
  try {
    rawBody = await lerCorpoComLimite(request, MAX_LAYA_BODY_BYTES);
  } catch (error) {
    if (error instanceof CorpoExcedeLimiteError) {
      return NextResponse.json(
        { status: 'ERROR', error: 'Payload excede o limite permitido.' },
        { status: 413 },
      );
    }
    return NextResponse.json(
      { status: 'ERROR', error: 'Corpo da requisição inválido.' },
      { status: 400 },
    );
  }

  let body: LayaSolveRequest;
  try {
    body = JSON.parse(rawBody) as LayaSolveRequest;
  } catch {
    return NextResponse.json(
      { status: 'ERROR', error: 'JSON inválido na requisição.' },
      { status: 400 },
    );
  }

  try {
    const solverName = body.solver_name || 'cfr-plus';
    const state = body.state || '';

    if (!state && !body.prediction) {
      return NextResponse.json(
        {
          status: 'ERROR',
          error: 'Parâmetro `state` ou `prediction` é obrigatório na requisição de modulação.',
        },
        { status: 400 },
      );
    }

    // 1. Se já fornecida predição direta (ex: testes ou worker), utiliza diretamente
    if (body.prediction) {
      const bridgeResult = adaptForSolverClient(solverName, body.prediction, body.base_parameters);
      return NextResponse.json({
        status: 'SUCCESS',
        bridge_result: bridgeResult,
      });
    }

    // 2. Tenta inferência com pesos reais no microserviço FastAPI/CUDA (Porta 8192)
    const upstreamResult = await tryFetchUpstreamSolve(solverName, state, body.base_parameters, body.model);
    if (upstreamResult) {
      return NextResponse.json({
        status: 'SUCCESS',
        bridge_result: upstreamResult,
        simulation: false,
      });
    }

    // 3. Fallback Heurístico S1 Determinístico (Garantia de Disponibilidade)
    const prediction = simularPredicaoHeuristica(state, body.questions, body.model);
    const bridgeResult = adaptForSolverClient(solverName, prediction, body.base_parameters);

    return NextResponse.json({
      status: 'SUCCESS',
      bridge_result: bridgeResult,
      simulation: true,
    });
  } catch (error) {
    console.error('[API /api/sota/laya/solve] erro interno:', error);
    return NextResponse.json(
      {
        status: 'ERROR',
        error: 'Erro interno na rota Laya Solve.',
      },
      { status: 500 },
    );
  }
}
