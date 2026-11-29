/**
 * @file route.ts
 * @path frontend/src/app/api/sota/s1/probe/route.ts
 * @role Proxy server-side para POST /api/v1/s1/probe do backend Nexus (:17042).
 *
 * Bancada A/B dos motores System-1: cascata decide_s1 (laya -> vegaml ->
 * gemini-decision-1), teacher local OpenAI-compatible e gemini-3.5-flash-lite.
 * Delega a encaminharAoNexus: sessao obrigatoria, Bearer API_SECRET_TOKEN e
 * X-User-Token (mesmo contrato das demais rotas /api/sota/*).
 *
 * @format
 */

import { auth } from '@/auth';
import { encaminharAoNexus } from '@/lib/server/nexus-proxy';

export const dynamic = 'force-dynamic';
export const runtime = 'nodejs';
export const maxDuration = 180;

const UPSTREAM_TIMEOUT_MS = Number(process.env['S1_PROBE_UPSTREAM_TIMEOUT_MS']) || 150_000;

export async function POST(request: Request): Promise<Response> {
  return encaminharAoNexus(request, '/api/v1/s1/probe', {
    obterSessao: auth,
    rotulo: 'S1 probe',
    timeoutMs: UPSTREAM_TIMEOUT_MS,
  });
}
