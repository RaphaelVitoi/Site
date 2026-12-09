/**
 * @jest-environment node
 */
jest.mock('server-only', () => ({}));
jest.mock('@/auth', () => ({ auth: jest.fn() }));
jest.mock('next-auth/jwt', () => ({ getToken: jest.fn() }));

import { auth } from '@/auth';
import { POST } from './route';

type MockAuthFn = jest.MockedFunction<() => Promise<{ user?: { email?: string | null } } | null>>;

describe('/api/sota/canonical', () => {
  const originalFetch = globalThis.fetch;
  const envOriginal = { ...process.env };
  const mockAuth = auth as unknown as MockAuthFn;

  beforeEach(() => {
    process.env['API_SECRET_TOKEN'] = 'token-canonical-teste';
    process.env['NEXUS_SERVER_URL'] = 'http://127.0.0.1:17042';
    mockAuth.mockResolvedValue({ user: { email: 'op@exemplo.com' } });
  });

  afterEach(() => {
    globalThis.fetch = originalFetch;
    process.env = { ...envOriginal };
    jest.clearAllMocks();
  });

  it('bloqueia quando sessao ausente com 401 e no-store', async () => {
    mockAuth.mockResolvedValue(null);
    globalThis.fetch = jest.fn();

    const res = await POST(
      new Request('http://localhost:3000/api/sota/canonical', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ solver: 'matrix-free', payload: {} }),
      }),
    );

    expect(res.status).toBe(401);
    expect(res.headers.get('cache-control')).toBe('no-store');
    expect(globalThis.fetch).not.toHaveBeenCalled();
  });

  it('retorna 400 para JSON invalido ou solver desconhecido', async () => {
    globalThis.fetch = jest.fn();

    const badJsonRes = await POST(
      new Request('http://localhost:3000/api/sota/canonical', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: '{bad',
      }),
    );
    expect(badJsonRes.status).toBe(400);

    const badSolverRes = await POST(
      new Request('http://localhost:3000/api/sota/canonical', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ solver: 'inexistente', payload: {} }),
      }),
    );
    expect(badSolverRes.status).toBe(400);
    expect(globalThis.fetch).not.toHaveBeenCalled();
  });

  it.each([
    ['matrix-free', '/api/v1/game-theory/matrix-free/solve'],
    ['mfg-1d', '/api/v1/pmev/mfg-1d/solve'],
    ['kkt-implicit', '/api/v1/pmev/kkt-implicit/calibrate'],
    ['egraph', '/api/v1/pmev/egraph/optimize'],
    ['solver-portfolio', '/api/v1/pmev/solver-portfolio/probe'],
    ['deepstack-resolve', '/api/v1/game-theory/deepstack/resolve'],
    ['rebel-pbs', '/api/v1/game-theory/rebel/pbs/evaluate'],
    ['claudico-translate', '/api/v1/game-theory/claudico/translate-action'],
  ])('encaminha solver "%s" para "%s"', async (solverKey, expectedPath) => {
    const fetchMock = jest.fn().mockResolvedValue(
      new Response(JSON.stringify({ status: 'SUCCESS', solverKey }), {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      }),
    );
    globalThis.fetch = fetchMock as unknown as typeof fetch;

    const res = await POST(
      new Request('http://localhost:3000/api/sota/canonical', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ solver: solverKey, payload: { sample: 1 } }),
      }),
    );

    expect(res.status).toBe(200);
    expect(fetchMock).toHaveBeenCalledTimes(1);
    const [targetUrl] = fetchMock.mock.calls[0] as [string, RequestInit];
    expect(targetUrl).toBe(`http://127.0.0.1:17042${expectedPath}`);
  });
});
