import '@testing-library/jest-dom';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import { UniversalDocumentViewer, formatFileSize, type FileItem, type FileContent } from './UniversalDocumentViewer';

const mockRender = jest.fn(() => ({
  promise: Promise.resolve(),
  cancel: jest.fn(),
}));
const mockGetPage = jest.fn(() =>
  Promise.resolve({
    getViewport: ({ scale }: { scale: number }) => ({
      width: 600 * scale,
      height: 800 * scale,
    }),
    render: mockRender,
  }),
);
const mockGetDocument = jest.fn(() => ({
  promise: Promise.resolve({
    numPages: 3,
    getPage: mockGetPage,
    cleanup: jest.fn(() => Promise.resolve()),
  }),
  destroy: jest.fn(() => Promise.resolve()),
}));

jest.mock('pdfjs-dist', () => ({
  GlobalWorkerOptions: { workerSrc: '' },
  getDocument: mockGetDocument,
}));

// CodeMirror 6 não roda em jsdom; stub expõe o valor para asserções de conteúdo.
jest.mock('@/components/files/CodeMirrorPane', () => ({
  __esModule: true,
  default: ({ value }: { value: string }) => <div data-testid="codemirror-pane">{value}</div>,
}));

// next/dynamic + import() não resolvem no runtime vm do jest; resolve síncrono.
jest.mock('next/dynamic', () => {
  const React = jest.requireActual<typeof import('react')>('react');
  return {
    __esModule: true,
    default: () => {
      // eslint-disable-next-line @typescript-eslint/no-require-imports
      const Pane = require('@/components/files/CodeMirrorPane').default as React.ComponentType<Record<string, unknown>>;
      return function DynamicStub(props: Record<string, unknown>) {
        return React.createElement(Pane, props);
      };
    },
  };
});

// Mock do SotaMarkdown para isolamento de teste e suporte a links relativos
jest.mock('@/components/ui/layout/SotaMarkdown', () => ({
  SotaMarkdown: ({
    content,
    onRelativeLinkClick,
  }: {
    content: string;
    onRelativeLinkClick?: (href: string) => void;
  }) => (
    <div data-testid="sota-markdown">
      {content}
      {onRelativeLinkClick && (
        <button type="button" onClick={() => onRelativeLinkClick('../CLAUDE.md')}>
          Link Relativo Mock
        </button>
      )}
    </div>
  ),
}));

describe('UniversalDocumentViewer (SOTA Core)', () => {
  const basePdfFile: FileItem = {
    name: 'documento_tecnico.pdf',
    path: 'docs/documento_tecnico.pdf',
    relative_path: 'docs/documento_tecnico.pdf',
    category: 'pdf',
    size: 204800,
  };

  const baseMdFile: FileItem = {
    name: 'guia_arquitetura.md',
    path: 'docs/guia_arquitetura.md',
    relative_path: 'docs/guia_arquitetura.md',
    category: 'text',
    size: 1024,
  };

  const baseDocxFile: FileItem = {
    name: 'tratado_didatico.docx',
    path: 'docs/tratado_didatico.docx',
    relative_path: 'docs/tratado_didatico.docx',
    category: 'text',
    size: 45000,
  };

  const baseCodeFile: FileItem = {
    name: 'solver_engine.py',
    path: 'scripts/solver_engine.py',
    relative_path: 'scripts/solver_engine.py',
    category: 'text',
    size: 512,
  };

  const baseSheetFile: FileItem = {
    name: 'simulacoes.csv',
    path: 'data/simulacoes.csv',
    relative_path: 'data/simulacoes.csv',
    category: 'spreadsheet',
    size: 3072,
  };

  it('calcula formatação de tamanho de arquivo com precisão e bordas seguras', () => {
    expect(formatFileSize(-5)).toBe('0 B');
    expect(formatFileSize(0)).toBe('0 B');
    expect(formatFileSize(1024)).toBe('1 KB');
    expect(formatFileSize(1048576)).toBe('1 MB');
    expect(formatFileSize(1024 ** 4)).toBe('1 TB');
  });

  it('exibe indicador de loading quando loadingContent for true em documentos não-PDF', () => {
    render(<UniversalDocumentViewer selectedFile={baseDocxFile} fileContent={null} loadingContent={true} />);
    expect(screen.getByText(/Carregando e decodificando documento/i)).toBeInTheDocument();
  });

  it('renderiza visualizador PDF imediatamente mesmo enquanto Texto RAG carrega em background', async () => {
    render(<UniversalDocumentViewer selectedFile={basePdfFile} fileContent={null} loadingContent={true} />);
    expect(screen.getByRole('button', { name: /Visualizador PDF/i })).toBeInTheDocument();
    expect(screen.getByLabelText('documento_tecnico.pdf')).toBeInTheDocument();
    await waitFor(() => {
      expect(screen.getByText(/Página 1 \/ 3/i)).toBeInTheDocument();
    });
    expect(mockGetDocument).toHaveBeenCalledWith({
      url: '/api/vitoi/files/view?path=docs%2Fdocumento_tecnico.pdf&raw=true',
      withCredentials: true,
    });
    fireEvent.click(screen.getByRole('button', { name: /Próxima página/i }));
    await waitFor(() => {
      expect(screen.getByText(/Página 2 \/ 3/i)).toBeInTheDocument();
    });
  });

  it('exibe estado de erro formatado quando fileContent contiver erro', () => {
    render(
      <UniversalDocumentViewer
        selectedFile={basePdfFile}
        fileContent={{ type: 'text', error: 'Arquivo corrompido' }}
        loadingContent={false}
      />,
    );
    expect(screen.getByText(/Não foi possível visualizar este arquivo/i)).toBeInTheDocument();
    expect(screen.getByText(/Arquivo corrompido/i)).toBeInTheDocument();
  });

  it('renderiza PDF com abas de visualização nativa e texto RAG', async () => {
    const pdfContent: FileContent = {
      type: 'document',
      content: 'Texto extraído do PDF via motor RAG com 200 palavras.',
      words: 200,
      chars: 1200,
    };

    render(<UniversalDocumentViewer selectedFile={basePdfFile} fileContent={pdfContent} loadingContent={false} />);

    // Botões de abas
    expect(screen.getByRole('button', { name: /Visualizador PDF/i })).toBeInTheDocument();
    await waitFor(() => {
      expect(screen.getByText(/Página 1 \/ 3/i)).toBeInTheDocument();
    });
    const ragButtons = screen.getAllByRole('button', { name: /Texto RAG/i });
    expect(ragButtons.length).toBeGreaterThanOrEqual(1);

    // Alternar para Texto RAG
    fireEvent.click(ragButtons[0]);
    expect(screen.getByText(/Motor RAG Nexus/i)).toBeInTheDocument();
    expect(screen.getByText(/Texto extraído do PDF via motor RAG/i)).toBeInTheDocument();
  });

  it('usa o contrato global de attachment com o nome original no download', async () => {
    render(
      <UniversalDocumentViewer
        selectedFile={basePdfFile}
        fileContent={{ type: 'document', content: 'PDF' }}
        loadingContent={false}
      />,
    );

    await waitFor(() => {
      expect(screen.getByText(/Página 1 \/ 3/i)).toBeInTheDocument();
    });
    const download = screen.getByRole('link', { name: /Baixar/i });
    expect(download).toHaveAttribute(
      'href',
      '/api/vitoi/files/view?path=docs%2Fdocumento_tecnico.pdf&raw=true&download=true',
    );
    expect(download).toHaveAttribute('download', 'documento_tecnico.pdf');
  });

  it('renderiza Markdown com modo formatado e código fonte', () => {
    const mdContent: FileContent = {
      type: 'text',
      content: '# Título Markdown\n\nTexto descritivo com $EV = 1.5$.',
    };

    render(<UniversalDocumentViewer selectedFile={baseMdFile} fileContent={mdContent} loadingContent={false} />);

    expect(screen.getByTestId('sota-markdown')).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Código Fonte/i })).toBeInTheDocument();

    // Alternar para código fonte
    fireEvent.click(screen.getByRole('button', { name: /Código Fonte/i }));
    expect(screen.getByText(/Código Fonte Markdown/i)).toBeInTheDocument();
  });

  it('renderiza Documento Office (DOCX) no Modo Leitor Editorial', () => {
    const docxContent: FileContent = {
      type: 'document',
      content: 'Conteúdo editorial do documento Word.',
      words: 150,
      chars: 900,
    };

    render(<UniversalDocumentViewer selectedFile={baseDocxFile} fileContent={docxContent} loadingContent={false} />);

    expect(screen.getByText(/Modo Leitor Editorial Nexus/i)).toBeInTheDocument();
    expect(screen.getByText(/Conteúdo editorial do documento Word/i)).toBeInTheDocument();
    expect(screen.getByPlaceholderText(/Pesquisar no texto/i)).toBeInTheDocument();
  });

  it('renderiza código com régua de numeração lateral de linhas', () => {
    const codeContent: FileContent = {
      type: 'text',
      content: 'import sys\n\ndef main():\n    print("SOTA")',
    };

    render(<UniversalDocumentViewer selectedFile={baseCodeFile} fileContent={codeContent} loadingContent={false} />);

    expect(screen.getByText(/4 linhas/i)).toBeInTheDocument();
    // CodeMirror 6 renderiza a régua de linhas nativamente no gutter;
    // o stub de teste expõe o conteúdo integral do documento.
    const pane = screen.getByTestId('codemirror-pane');
    expect(pane).toHaveTextContent('import sys');
    expect(pane).toHaveTextContent('def main():');
    expect(pane).toHaveTextContent('print("SOTA")');
  });

  it('renderiza planilha tabular e permite filtro de busca', () => {
    const sheetContent: FileContent = {
      type: 'spreadsheet',
      data: {
        headers: ['Rodada', 'Jogador', 'EV'],
        rows: [
          ['1', 'Vitoi', '+12.5'],
          ['2', 'Oponente', '-8.2'],
        ],
      },
    };

    render(<UniversalDocumentViewer selectedFile={baseSheetFile} fileContent={sheetContent} loadingContent={false} />);

    expect(screen.getByText(/Planilha tabular carregada/i)).toBeInTheDocument();
    expect(screen.getByText('Vitoi')).toBeInTheDocument();
    expect(screen.getByText('Oponente')).toBeInTheDocument();

    // Filtrar dados
    const input = screen.getByPlaceholderText(/Filtrar dados da planilha/i);
    fireEvent.change(input, { target: { value: 'Vitoi' } });

    expect(screen.getByText('Vitoi')).toBeInTheDocument();
    expect(screen.queryByText('Oponente')).toBeNull();
  });

  it('copia conteúdo de texto com feedback', async () => {
    const writeTextMock = jest.fn().mockResolvedValue(undefined);
    Object.assign(navigator, {
      clipboard: {
        writeText: writeTextMock,
      },
    });

    const textContent: FileContent = {
      type: 'text',
      content: 'conteudo para copiar',
    };

    render(<UniversalDocumentViewer selectedFile={baseCodeFile} fileContent={textContent} loadingContent={false} />);

    const copyBtn = screen.getByRole('button', { name: /Copiar/i });
    fireEvent.click(copyBtn);

    expect(writeTextMock).toHaveBeenCalledWith('conteudo para copiar');
    await waitFor(() => {
      expect(screen.getByText(/Copiado!/i)).toBeInTheDocument();
    });
  });

  it('exibe índice (TOC) no Markdown e propaga clique em link relativo', () => {
    const onNav = jest.fn();
    const mdContent: FileContent = {
      type: 'text',
      content: '# Visão Geral\n\nTexto inicial.\n\n## Arquitetura\n\nDetalhes.',
    };

    render(
      <UniversalDocumentViewer
        selectedFile={baseMdFile}
        fileContent={mdContent}
        loadingContent={false}
        onNavigateRelativeLink={onNav}
      />,
    );

    const tocBtn = screen.getByRole('button', { name: /Índice \(2\)/i });
    fireEvent.click(tocBtn);
    expect(screen.getByRole('navigation', { name: /Índice do documento/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: 'Arquitetura' })).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: 'Link Relativo Mock' }));
    expect(onNav).toHaveBeenCalledWith('../CLAUDE.md');
  });

  it('renderiza imagem grande via rawUrl mesmo sem payload base64', () => {
    const imgFile: FileItem = {
      name: 'diagrama.png',
      path: 'docs/diagrama.png',
      relative_path: 'docs/diagrama.png',
      category: 'image',
      size: 2_500_000,
    };

    render(
      <UniversalDocumentViewer
        selectedFile={imgFile}
        fileContent={{
          type: 'image',
          data: {
            headers: [],
            rows: [],
            format: 'PNG',
            size: '1920x1080',
            base64: '',
          },
        }}
        loadingContent={false}
      />,
    );

    const img = screen.getByRole('img', { name: 'diagrama.png' });
    expect(img).toHaveAttribute('src', '/api/vitoi/files/view?path=docs%2Fdiagrama.png&raw=true');
  });
});
