import React from 'react';
import { render, screen, waitFor, fireEvent } from '@testing-library/react';
import '@testing-library/jest-dom';
import FilesDashboardPage from '@/app/(user)/dashboard/files/page';

jest.mock('@/components/ui/layout/SotaMarkdown', () => ({
  SotaMarkdown: ({ content }: { content: string }) => <div>{content}</div>,
}));

jest.mock('@/lib/client-fetch', () => ({
  fetchJson: jest.fn((url: string) => {
    if (url.includes('/api/vitoi/files/list')) {
      return Promise.resolve({
        status: 'SUCCESS',
        tree: [
          {
            source: 'Ecosystem (.gemini)',
            kind: 'ecosystem',
            path: 'C:/Users/rapha/.gemini',
            files: [
              {
                name: 'root.md',
                path: 'C:/Users/rapha/.gemini/root.md',
                relative_path: 'root.md',
                category: 'text',
                ext: '.md',
                size: 10,
              },
              {
                name: 'a.md',
                path: 'C:/Users/rapha/.gemini/docs/a.md',
                relative_path: 'docs/a.md',
                category: 'text',
                ext: '.md',
                size: 10,
              },
              {
                name: 'b.md',
                path: 'C:/Users/rapha/.gemini/docs/sub/b.md',
                relative_path: 'docs/sub/b.md',
                category: 'text',
                ext: '.md',
                size: 10,
              },
            ],
          },
        ],
      });
    }
    return Promise.resolve({ type: 'text', content: '# ok' });
  }),
  isAbortError: (e: unknown) => e instanceof Error && e.name === 'AbortError',
}));

describe('FilesDashboardPage — explorador em árvore', () => {
  beforeEach(() => {
    window.localStorage.clear();
  });

  it('expande e recolhe nós de pasta', async () => {
    render(<FilesDashboardPage />);

    const folderButton = await screen.findByRole('button', { name: /^docs/ });
    // Estado inicial: pasta colapsada — filhos não visíveis
    expect(screen.queryByText('a.md')).not.toBeInTheDocument();

    fireEvent.click(folderButton);
    await waitFor(() => expect(screen.getByText('a.md')).toBeInTheDocument());
    // Subpasta também colapsada
    expect(screen.queryByText('b.md')).not.toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /^sub/ }));
    await waitFor(() => expect(screen.getByText('b.md')).toBeInTheDocument());

    // Recolher a subpasta
    fireEvent.click(screen.getByRole('button', { name: /^sub/ }));
    await waitFor(() => expect(screen.queryByText('b.md')).not.toBeInTheDocument());

    // Recolher a pasta raiz
    fireEvent.click(screen.getByRole('button', { name: /^docs/ }));
    await waitFor(() => expect(screen.queryByText('a.md')).not.toBeInTheDocument());
  });

  it('permite recolher pasta mesmo com busca ativa (forceExpand não trava)', async () => {
    render(<FilesDashboardPage />);

    const searchInput = await screen.findByPlaceholderText(/Buscar por nome ou caminho/);
    fireEvent.change(searchInput, { target: { value: 'a.md' } });

    // Com busca ativa, pastas expandem por padrão para revelar matches
    await waitFor(() => expect(screen.getByText('a.md')).toBeInTheDocument());

    // Mas o usuário ainda pode recolher manualmente
    fireEvent.click(screen.getByRole('button', { name: /^docs/ }));
    await waitFor(() => expect(screen.queryByText('a.md')).not.toBeInTheDocument());
  });
});
