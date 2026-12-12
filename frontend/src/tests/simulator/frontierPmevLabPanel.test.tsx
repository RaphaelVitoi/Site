import { render, screen } from '@testing-library/react';
import { FrontierPmevLabPanel } from '../../components/simulator/FrontierPmevLabPanel';

describe('FrontierPmevLabPanel — motores de fronteira integrados', () => {
  const originalFetch = globalThis.fetch;

  beforeEach(() => {
    globalThis.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 503,
      json: async () => ({ error: 'backend offline (mock)' }),
    }) as unknown as typeof fetch;
  });

  afterEach(() => {
    globalThis.fetch = originalFetch;
  });

  it('expõe DeepStack, Rebel-PBS e Claudico além dos cinco solvers originais', () => {
    render(<FrontierPmevLabPanel />);
    expect(screen.getByText(/DeepStack Continual Resolving/i)).toBeTruthy();
    expect(screen.getByText(/Rebel PBS/i)).toBeTruthy();
    expect(screen.getAllByText(/Claudico/i).length).toBeGreaterThan(0);
  });

  it('oferece runtime WASM opt-in para o Matrix-Free local', () => {
    render(<FrontierPmevLabPanel />);
    expect(screen.getByLabelText(/Runtime local Matrix-Free/i)).toBeTruthy();
  });
});
