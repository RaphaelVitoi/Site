/**
 * @file route.ts
 * @path frontend/src/app/api/sota/s1/packs/route.ts
 * @role Proxy server-side para /api/v1/s1/packs do backend Nexus (:17042).
 *
 * Catalogo de packs S1 + telemetria da cascata + cache + bandas de revisao.
 * `encaminharAoNexus` encaminha apenas POST; o backend aceita POST e GET nesta rota.
 *
 * @format
 */

import { auth } from '@/auth';
import { encaminharAoNexus } from '@/lib/server/nexus-proxy';

export const dynamic = 'force-dynamic';
export const runtime = 'nodejs';

export async function POST(request: Request): Promise<Response> {
  return encaminharAoNexus(request, '/api/v1/s1/packs', {
    obterSessao: auth,
    rotulo: 'S1 packs',
  });
}
