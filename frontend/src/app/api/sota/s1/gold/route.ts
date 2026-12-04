/**
 * @file route.ts
 * @path frontend/src/app/api/sota/s1/gold/route.ts
 * @role Proxy server-side para POST /api/v1/s1/gold do backend Nexus (:17042).
 *
 * Grava gold labels aprovados na bancada em data/vegaml_gold_<pack>.jsonl.
 *
 * @format
 */

import { auth } from '@/auth';
import { encaminharAoNexus } from '@/lib/server/nexus-proxy';

export const dynamic = 'force-dynamic';
export const runtime = 'nodejs';

export async function POST(request: Request): Promise<Response> {
  return encaminharAoNexus(request, '/api/v1/s1/gold', {
    obterSessao: auth,
    rotulo: 'S1 gold',
  });
}
