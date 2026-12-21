/**
 * @file route.ts
 * @path frontend/src/app/api/sota/laya/predict/route.ts
 * @role Rota Next.js App Router para Predição System-1 Laya Multilingual (Fase 4 SOTA).
 *
 * Expõe a inferência não-autorregressiva com contrato estrito de proveniência §4,
 * alinhado com data/engine_capabilities.json e laya-multilingual (mmBERT-base, 322M).
 *
 * @format
 */

import { NextResponse } from 'next/server';
import { CANONICAL_LAYA_MODEL, simularPredicaoHeuristica, type LayaPredictionPayload } from '@/lib/laya';
import { CorpoExcedeLimiteError, lerCorpoComLimite } from '@/lib/server/limited-body';
import { requireOperatorSession } from '@/lib/server/operator-gateway';

const MAX_LAYA_BODY_BYTES = 65_536;

export interface LayaPredictRequest {
  state?: string | Record<string, unknown>;
  questions?: Record<string, { type: 'choice' | 'score' | 'noul'; instructions?: string; criteria?: unknown }>;
  model?: string;
  max_len?: number;
}

export interface LayaPredictResponse {
  status: 'SUCCESS' | 'ERROR';
  prediction?: LayaPredictionPayload;
  /** true quando a predição veio da simulação TS (upstream :8192 indisponível). */
  simulation?: boolean;
  error?: string;
}

const LAYA_SERVICE_BASE = process.env['LAYA_SERVICE_URL'] || 'http://127.0.0.1:8192';
// Predict real no :8192 mede ~30s no cold (carga das heads) e ~1.7s warm
// (medido 2026-12-15); 800ms derrubava todo predict real para o fallback TS.
const UPSTREAM_TIMEOUT_MS = Number(process.env['LAYA_UPSTREAM_TIMEOUT_MS']) || 60_000;

async function tryFetchUpstreamPredict(
  state: string | Record<string, unknown>,
  questions?: Record<string, unknown>,
  model?: string,
): Promise<LayaPredictionPayload | null> {
  try {
    const res = await fetch(`${LAYA_SERVICE_BASE}/predict`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        state: typeof state === 'string' ? state : JSON.stringify(state),
        questions,
        model: model || CANONICAL_LAYA_MODEL,
      }),
      signal: AbortSignal.timeout(UPSTREAM_TIMEOUT_MS),
      cache: 'no-store',
    });
    if (!res.ok) return null;
    const json = await res.json().catch(() => null);
    if (json?.status === 'SUCCESS' && json.prediction) {
      return json.prediction as LayaPredictionPayload;
    }
    return null;
  } catch {
    return null;
  }
}

export async function POST(request: Request): Promise<NextResponse<LayaPredictResponse>> {
  const guard = await requireOperatorSession(undefined, request);
  if (!guard.ok) return guard.response as NextResponse<LayaPredictResponse>;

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

  let body: LayaPredictRequest;
  try {
    body = JSON.parse(rawBody) as LayaPredictRequest;
  } catch {
    return NextResponse.json(
      { status: 'ERROR', error: 'JSON inválido na requisição.' },
      { status: 400 },
    );
  }

  try {
    const state = body.state || '';

    if (!state && (!body.questions || Object.keys(body.questions).length === 0)) {
      return NextResponse.json(
        {
          status: 'ERROR',
          error: 'Parâmetro `state` ou `questions` ausente na requisição.',
        },
        { status: 400 },
      );
    }

    // 1. Tenta inferência no microserviço com pesos reais carregados
    const upstreamPrediction = await tryFetchUpstreamPredict(state, body.questions, body.model);
    if (upstreamPrediction) {
      return NextResponse.json({
        status: 'SUCCESS',
        prediction: upstreamPrediction,
        simulation: false,
      });
    }

    // 2. Simulação SOTA em TypeScript com proveniência §4 garantida (Fallback Heurístico)
    const prediction = simularPredicaoHeuristica(state, body.questions, body.model);

    return NextResponse.json({
      status: 'SUCCESS',
      prediction,
      simulation: true,
    });
  } catch (error) {
    console.error('[API /api/sota/laya/predict] erro interno:', error);
    return NextResponse.json(
      {
        status: 'ERROR',
        error: 'Erro interno na rota Laya Predict.',
      },
      { status: 500 },
    );
  }
}
