/**
 * @file route.ts
 * @path frontend/src/app/api/sota/s1/batch/route.ts
 * @role Proxy server-side para POST /api/v1/s1/batch do backend Nexus (:17042).
 *
 * Executa decide_s1 em lote (ate 100 itens) com resumo p50/p95 por engine.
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
  return encaminharAoNexus(request, '/api/v1/s1/batch', {
    obterSessao: auth,
    rotulo: 'S1 batch',
    timeoutMs: UPSTREAM_TIMEOUT_MS,
  });
}
