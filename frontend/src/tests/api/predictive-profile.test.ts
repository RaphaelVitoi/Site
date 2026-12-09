/**
 * @jest-environment node
 */
jest.mock('server-only', () => ({}));

import { buscarPerfilPreditivoDoOperador, normalizarPerfilPreditivo } from '@/lib/server/predictive-profile';

describe('normalizarPerfilPreditivo — fonte única do mapa ASCII→UTF-8', () => {
  it('traduz as chaves ASCII do backend e mantém as demais', () => {
    expect(
      normalizarPerfilPreditivo({
        Aversao: undefined,
        'Aversao ao Risco': 0.85,
        'Excesso de Agressao': 0.4,
        'Pot Entrapment': 0.3,
      }),
    ).toEqual({
      'Aversão ao Risco': 0.85,
      'Excesso de Agressão': 0.4,
      'Pot Entrapment': 0.3,
    });
  });

  it('descarta não-finitos, não-números e chaves de poluição de protótipo', () => {
    const bruto = JSON.parse('{"Valido":0.5,"Infinito":1e999,"Texto":"x","__proto__":0.9,"constructor":0.9}') as Record<
      string,
      unknown
    >;
    expect(normalizarPerfilPreditivo(bruto)).toEqual({ Valido: 0.5 });
  });

  it('não-objeto ou vazio → null (sem perfil inventado)', () => {
    expect(normalizarPerfilPreditivo(null)).toBeNull();
    expect(normalizarPerfilPreditivo('texto')).toBeNull();
    expect(normalizarPerfilPreditivo({})).toBeNull();
    expect(normalizarPerfilPreditivo({ A: 'x' })).toBeNull();
  });
});

describe('buscarPerfilPreditivoDoOperador', () => {
  const originalFetch = globalThis.fetch;
  const originalToken = process.env['API_SECRET_TOKEN'];

  afterEach(() => {
    globalThis.fetch = originalFetch;
    if (originalToken === undefined) delete process.env['API_SECRET_TOKEN'];
    else process.env['API_SECRET_TOKEN'] = originalToken;
  });

  it('busca /predictive-profile no Nexus com a credencial do ambiente e normaliza', async () => {
    process.env['API_SECRET_TOKEN'] = 'token-teste';
    const fetchMock = jest.fn().mockResolvedValue({
      ok: true,
      json: async () => ({ profile: { 'Aversao ao Risco': 0.7 } }),
    });
    globalThis.fetch = fetchMock as unknown as typeof fetch;

    const perfil = await buscarPerfilPreditivoDoOperador('req-1');
    expect(perfil).toEqual({ 'Aversão ao Risco': 0.7 });
    const [url, init] = fetchMock.mock.calls[0] as [string, RequestInit];
    expect(String(url)).toContain('/predictive-profile');
    expect((init.headers as Record<string, string>)['Authorization']).toBe('Bearer token-teste');
  });

  it('backend inalcançável → null (nunca lança)', async () => {
    globalThis.fetch = jest.fn().mockRejectedValue(new Error('ECONNREFUSED')) as unknown as typeof fetch;
    await expect(buscarPerfilPreditivoDoOperador('req-2')).resolves.toBeNull();
  });
});
