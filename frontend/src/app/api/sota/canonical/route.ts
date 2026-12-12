import { NextResponse } from 'next/server';
import { auth } from '@/auth';
import { encaminharAoNexus } from '@/lib/server/nexus-proxy';

export const runtime = 'nodejs';

const SOLVER_ENDPOINTS: Record<string, string> = {
  akq: '/api/v1/canonical/akq/solve',
  clairvoyance: '/api/v1/canonical/clairvoyance/solve',
  'janda-mdf': '/api/v1/canonical/janda/mdf',
  'janda-geometric': '/api/v1/canonical/janda/geometric-sizing',
  'janda-bluff-ratios': '/api/v1/canonical/janda/bluff-ratios',
  'matrix-free': '/api/v1/game-theory/matrix-free/solve',
  'mfg-1d': '/api/v1/pmev/mfg-1d/solve',
  'kkt-implicit': '/api/v1/pmev/kkt-implicit/calibrate',
  egraph: '/api/v1/pmev/egraph/optimize',
  'solver-portfolio': '/api/v1/pmev/solver-portfolio/probe',
  'deepstack-resolve': '/api/v1/game-theory/deepstack/resolve',
  'rebel-pbs': '/api/v1/game-theory/rebel/pbs/evaluate',
  'claudico-translate': '/api/v1/game-theory/claudico/translate-action',
};

const NO_STORE_HEADERS = { 'Cache-Control': 'no-store' };

export async function POST(req: Request) {
  let raw: unknown;
  try {
    raw = await req.json();
  } catch {
    return NextResponse.json(
      { status: 'ERROR', error: 'Canonical: JSON inválido.' },
      { status: 400, headers: NO_STORE_HEADERS },
    );
  }

  const record = raw && typeof raw === 'object' ? (raw as Record<string, unknown>) : {};
  const solverKey = typeof record['solver'] === 'string' ? record['solver'] : '';
  const endpoint = Object.hasOwn(SOLVER_ENDPOINTS, solverKey) ? SOLVER_ENDPOINTS[solverKey] : undefined;

  if (!endpoint) {
    return NextResponse.json(
      { status: 'ERROR', error: 'Solver canônico inválido.' },
      { status: 400, headers: NO_STORE_HEADERS },
    );
  }

  const payload = record['payload'] && typeof record['payload'] === 'object' ? record['payload'] : {};

  const forwardHeaders = new Headers({ 'Content-Type': 'application/json' });
  const cookieHeader = req.headers.get('cookie');
  if (cookieHeader) forwardHeaders.set('cookie', cookieHeader);
  const requestId = req.headers.get('x-request-id');
  if (requestId) forwardHeaders.set('x-request-id', requestId);

  const forwardedReq = new Request(req.url, {
    method: 'POST',
    headers: forwardHeaders,
    body: JSON.stringify(payload),
  });

  return encaminharAoNexus(forwardedReq, endpoint, {
    obterSessao: auth,
    rotulo: `Canonical (${solverKey})`,
  });
}
