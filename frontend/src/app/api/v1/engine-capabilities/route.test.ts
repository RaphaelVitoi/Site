/**
 * @jest-environment node
 */
jest.mock('server-only', () => ({}));

const authMock = jest.fn();
jest.mock('@/auth', () => ({ auth: () => authMock() }));

import { GET } from './route';

const ORIGINAL_ENV = { ...process.env };

function sessao(email: string) {
  return { user: { id: 'u1', email }, expires: '' };
}

beforeEach(() => {
  authMock.mockReset();
  process.env['NEXUS_OPERATOR_EMAILS'] = 'operador@exemplo.com';
  delete process.env['API_SECRET_TOKEN'];
});

afterAll(() => {
  process.env = ORIGINAL_ENV;
});

describe('GET /api/v1/engine-capabilities — escopo de operador', () => {
  it('sem sessão → 401', async () => {
    authMock.mockResolvedValue(null);
    const res = await GET();
    expect(res.status).toBe(401);
  });

  it('autenticado não-operador → 403 (manifesto de engines é dado do operador)', async () => {
    authMock.mockResolvedValue(sessao('leitor@exemplo.com'));
    const res = await GET();
    expect(res.status).toBe(403);
  });

  it('operador sem credencial do gateway → 503 (passa do gate, falha no wiring)', async () => {
    authMock.mockResolvedValue(sessao('operador@exemplo.com'));
    const res = await GET();
    expect(res.status).toBe(503);
  });
});
