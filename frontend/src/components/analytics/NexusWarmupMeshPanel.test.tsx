import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { NexusWarmupMeshPanel } from './NexusWarmupMeshPanel';

const fetchJsonMock = jest.fn();

jest.mock('@/lib/client-fetch', () => ({
  fetchJson: (...args: unknown[]) => fetchJsonMock(...args),
  isAbortError: (e: unknown) => e instanceof Error && (e.name === 'AbortError' || e.name === 'TimeoutError'),
}));

const MESH = {
  timestamp: '2026-12-09T00:00:00.000Z',
  scanLatencyMs: 42,
  totalNodes: 1,
  activeNodes: 1,
  homeostasisRate: 100,
  nodes: [
    {
      id: 'ollama',
      name: 'Ollama Local',
      role: 'LLM edge',
      port: 11434,
      protocol: 'http',
      status: 'ACTIVE',
      latencyMs: 7,
      details: '20 modelos',
      category: 'llm',
      actionAvailable: true,
      actionLabel: 'Aquecer VRAM',
      actionType: 'warmup_ollama',
      vramDetails: null,
    },
  ],
};

describe('NexusWarmupMeshPanel', () => {
  beforeEach(() => {
    fetchJsonMock.mockReset();
    fetchJsonMock.mockImplementation(async (_url: string, init?: RequestInit) => {
      if (init?.method === 'POST') {
        return { success: true, message: 'VRAM aquecida' };
      }
      return MESH;
    });
  });

  it('renderiza o nó escaneado com seu status', async () => {
    render(<NexusWarmupMeshPanel />);
    await waitFor(() => expect(screen.getByText(/Ollama Local/)).toBeTruthy());
    expect(screen.getByText('Ativo')).toBeTruthy();
  });

  it('ação de warmup posta para a malha e exibe o feedback', async () => {
    render(<NexusWarmupMeshPanel />);
    await waitFor(() => expect(screen.getByRole('button', { name: /Aquecer VRAM/ })).toBeTruthy());

    fireEvent.click(screen.getByRole('button', { name: /Aquecer VRAM/ }));

    await waitFor(() => expect(screen.getByText(/VRAM aquecida/)).toBeTruthy());
    const postCall = fetchJsonMock.mock.calls.find((c) => (c[1] as RequestInit)?.method === 'POST');
    expect(postCall).toBeTruthy();
    const body = JSON.parse(String((postCall![1] as RequestInit).body)) as Record<string, unknown>;
    expect(body.action).toBe('warmup_ollama');
  });
});
