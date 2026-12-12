import { render, screen, waitFor } from '@testing-library/react';
import PredictiveProfilePanel from '../../components/simulator/panels/PredictiveProfilePanel';

const fetchJsonMock = jest.fn();

jest.mock('@/lib/client-fetch', () => ({
  fetchJson: (...args: unknown[]) => fetchJsonMock(...args),
  isAbortError: (e: unknown) => e instanceof Error && (e.name === 'AbortError' || e.name === 'TimeoutError'),
}));

describe('PredictiveProfilePanel — estados explícitos', () => {
  beforeEach(() => {
    fetchJsonMock.mockReset();
  });

  it('sem perfil individual (source sem-modelo-individual), declara o motivo em vez de sumir', async () => {
    fetchJsonMock.mockResolvedValue({ profile: null, telemetry: [], source: 'sem-modelo-individual' });
    render(<PredictiveProfilePanel />);
    await waitFor(() => expect(screen.getByText(/sem modelo individual/i)).toBeTruthy());
    expect(screen.getByText(/modelo preditivo global/i)).toBeTruthy();
  });

  it('sem sessão, declara ausência de sessão', async () => {
    fetchJsonMock.mockResolvedValue({ profile: null, telemetry: [], source: 'sem-sessao' });
    render(<PredictiveProfilePanel />);
    await waitFor(() => expect(screen.getByText(/sem sessão/i)).toBeTruthy());
  });

  it('com perfil, renderiza as métricas como antes', async () => {
    fetchJsonMock.mockResolvedValue({
      profile: { 'Aversão ao Risco': 0.42 },
      telemetry: [],
      source: 'nexus-operador',
    });
    render(<PredictiveProfilePanel />);
    await waitFor(() => expect(screen.getByText(/Aversão ao Risco/)).toBeTruthy());
    expect(screen.getByText(/42%/)).toBeTruthy();
  });
});
