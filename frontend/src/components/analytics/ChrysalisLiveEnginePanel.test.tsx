import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { ChrysalisLiveEnginePanel } from './ChrysalisLiveEnginePanel';

const fetchJsonMock = jest.fn();

jest.mock('@/lib/client-fetch', () => ({
  fetchJson: (...args: unknown[]) => fetchJsonMock(...args),
  isAbortError: (e: unknown) => e instanceof Error && (e.name === 'AbortError' || e.name === 'TimeoutError'),
}));

const HEALTH_ONLINE = {
  status: 'ONLINE',
  apps_count: 2,
  base_url: 'http://127.0.0.1:8788',
  provenia: { fallback_used: false },
};

describe('ChrysalisLiveEnginePanel', () => {
  beforeEach(() => {
    fetchJsonMock.mockReset();
    fetchJsonMock.mockImplementation(async (_url: string, init?: RequestInit) => {
      if (init?.method === 'POST') {
        return {
          status: 'SUCCESS',
          path: 'docs/plano.md',
          revision: 'rev-abc123',
          undo_id: 'undo-1',
          provenia: { fallback_used: false },
        };
      }
      return HEALTH_ONLINE;
    });
  });

  it('exibe saúde e o formulário de validação de plano', async () => {
    render(<ChrysalisLiveEnginePanel />);
    await waitFor(() => expect(screen.getByText(/Online - 2 apps/)).toBeTruthy());
    expect(screen.getByLabelText(/Caminho no workspace/i)).toBeTruthy();
    expect(screen.getByLabelText(/Novo conteúdo/i)).toBeTruthy();
    expect(screen.getByRole('button', { name: /Validar plano/i })).toBeTruthy();
  });

  it('submeter valida pelo POST e exibe revisão + undo_id', async () => {
    render(<ChrysalisLiveEnginePanel />);
    await waitFor(() => expect(screen.getByLabelText(/Novo conteúdo/i)).toBeTruthy());

    fireEvent.change(screen.getByLabelText(/Caminho no workspace/i), {
      target: { value: 'docs/plano.md' },
    });
    fireEvent.change(screen.getByLabelText(/Novo conteúdo/i), {
      target: { value: '# Plano\n\nPasso 1' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Validar plano/i }));

    await waitFor(() => expect(screen.getByText(/rev-abc123/)).toBeTruthy());
    expect(screen.getByText(/undo-1/)).toBeTruthy();

    const postCall = fetchJsonMock.mock.calls.find((c) => (c[1] as RequestInit)?.method === 'POST');
    expect(postCall).toBeTruthy();
    const body = JSON.parse(String((postCall as unknown[])[1] && (postCall![1] as RequestInit).body)) as Record<
      string,
      unknown
    >;
    expect(body.workspace_path).toBe('docs/plano.md');
    expect(body.new_content).toContain('Passo 1');
    expect(body.mode).toBe('plan');
  });
});
