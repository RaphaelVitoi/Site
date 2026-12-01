'use client';

import type { PDFDocumentProxy, RenderTask } from 'pdfjs-dist';
import dynamic from 'next/dynamic';
import { useState, useMemo, useRef, useEffect } from 'react';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import CodeMirrorPaneClient, { type CodeMirrorPaneHandle } from './CodeMirrorPane';

const CodeMirrorPane = dynamic(() => import('./CodeMirrorPane'), { ssr: false });

export type FileCategory = 'text' | 'archive' | 'image' | 'media' | 'spreadsheet' | 'pdf';
type FileContentType = 'text' | 'document' | 'spreadsheet' | 'image' | 'archive' | 'media';
export type ReaderFontSize = 'sm' | 'base' | 'lg';
export type PdfTabMode = 'visual' | 'text';
export type MarkdownTabMode = 'formatted' | 'raw';

export interface FileItem {
  readonly name: string;
  readonly path: string;
  readonly relative_path: string;
  readonly category: FileCategory;
  readonly size: number;
  readonly ext?: string;
  readonly mtime?: number;
}

export interface DocxBlock {
  readonly type: 'title' | 'heading' | 'paragraph' | 'item' | 'table';
  readonly level?: number;
  readonly text?: string;
  readonly rows?: string[][];
}

export interface PptxSlide {
  readonly title: string;
  readonly bullets: string[];
}

export interface StructuredDocument {
  readonly kind: 'docx' | 'pptx';
  readonly blocks?: DocxBlock[];
  readonly slides?: PptxSlide[];
}

export interface FileContent {
  type: FileContentType;
  content?: string;
  structured?: StructuredDocument;
  message?: string;
  error?: string;
  format?: string;
  lines?: number;
  words?: number;
  chars?: number;
  data?: {
    headers: string[];
    rows: unknown[][];
    sheets?: string[];
    active_sheet?: string | null;
    format?: string;
    size?: string;
    exif?: Record<string, string>;
    base64?: string;
  };
  files?: {
    name: string;
    size: number;
    is_dir: boolean;
  }[];
}

export interface ChartDataPoint {
  name: string;
  [key: string]: number | string;
}

export function formatFileSize(bytes: number): string {
  if (!Number.isFinite(bytes) || bytes <= 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
  const i = Math.min(Math.floor(Math.log(bytes) / Math.log(k)), sizes.length - 1);
  return `${Number.parseFloat((bytes / Math.pow(k, i)).toFixed(1))} ${sizes[i]}`;
}

function formatCellValue(val: unknown): string {
  if (val === null || val === undefined) return '';
  if (typeof val === 'string') return val;
  if (typeof val === 'number' || typeof val === 'boolean' || typeof val === 'bigint' || typeof val === 'symbol') {
    return val.toString();
  }
  return JSON.stringify(val);
}

const FONT_SIZE_TEXT_CLASS: Record<ReaderFontSize, string> = {
  sm: 'text-xs',
  base: 'text-sm',
  lg: 'text-base',
};

const MAX_HIGHLIGHT_MATCHES = 400;

/// Extensoes que o backend recusa sobrescrever como texto (espelho de
/// `_WRITE_BLOCKED_EXTS` em api/v1/handlers_files.py — manter em sincronia).
const NON_EDITABLE_EXTS = new Set([
  '.png',
  '.jpg',
  '.jpeg',
  '.gif',
  '.webp',
  '.svg',
  '.mp4',
  '.avi',
  '.mkv',
  '.mov',
  '.webm',
  '.mp3',
  '.wav',
  '.ogg',
  '.flac',
  '.m4a',
  '.zip',
  '.rar',
  '.7z',
  '.pdf',
  '.docx',
  '.odt',
  '.doc',
  '.xlsx',
  '.xls',
  '.ods',
  '.pptx',
  '.epub',
  '.db',
  '.sqlite',
  '.sqlite3',
  '.woff',
  '.woff2',
  '.ttf',
  '.otf',
  '.ico',
  '.bin',
  '.exe',
  '.dll',
  '.so',
  '.dylib',
  '.pyc',
  '.class',
  '.jar',
  '.wasm',
  '.node',
]);

function getFileExtension(name: string): string {
  const idx = name.lastIndexOf('.');
  return idx > 0 ? name.slice(idx).toLowerCase() : '';
}

function renderHighlightedText(content: string | undefined, search: string, emptyFallback: string) {
  if (!content) {
    return <span className="text-text-muted italic">{emptyFallback}</span>;
  }
  const trimmed = search.trim();
  if (!trimmed) {
    return content;
  }
  const escaped = trimmed.replace(/[-/\\^$*+?.()|[\]{}]/g, String.raw`\$&`);
  const parts = content.split(new RegExp(`(${escaped})`, 'gi'));
  let highlightedCount = 0;
  return parts.map((part, i) => {
    if (part.toLowerCase() === trimmed.toLowerCase() && highlightedCount < MAX_HIGHLIGHT_MATCHES) {
      highlightedCount += 1;
      return (
        <mark key={`highlight-${i}-${part}`} className="rounded bg-amber-400/30 px-0.5 text-amber-200">
          {part}
        </mark>
      );
    }
    return part;
  });
}

export interface UniversalDocumentViewerProps {
  readonly selectedFile: FileItem;
  readonly fileContent: FileContent | null;
  readonly loadingContent: boolean;
  readonly rawUrl?: string;
  readonly onClose?: () => void;
  readonly onNavigateRelativeLink?: (href: string) => void;
  readonly onSelectSheet?: (sheet: string) => void;
  readonly onSaveContent?: (content: string) => Promise<{ ok: boolean; error?: string }>;
}

function computeCsvChartData(fileContent: FileContent | null): ChartDataPoint[] | null {
  if (!fileContent?.data?.headers || !fileContent.data.rows) return null;
  const { headers, rows } = fileContent.data;
  if (rows.length === 0) return null;
  const numIndices: number[] = [];

  headers.forEach((_: string, idx: number) => {
    let numericCount = 0;
    let nonEmptyCount = 0;
    for (let i = 0; i < Math.min(rows.length, 25); i++) {
      const rowVal = rows[i]?.[idx];
      if (
        rowVal === null ||
        rowVal === undefined ||
        (typeof rowVal !== 'string' && typeof rowVal !== 'number' && typeof rowVal !== 'boolean') ||
        String(rowVal).trim() === ''
      ) {
        continue;
      }
      nonEmptyCount += 1;
      const val = Number(rowVal);
      if (Number.isFinite(val)) {
        numericCount += 1;
      }
    }
    if (nonEmptyCount > 0 && numericCount >= Math.min(2, nonEmptyCount) && numericCount / nonEmptyCount >= 0.7) {
      numIndices.push(idx);
    }
  });

  if (numIndices.length === 0) return null;

  return rows.slice(0, 30).map((row: unknown[], rIdx: number) => {
    const point: ChartDataPoint = { name: `R${rIdx + 1}` };
    numIndices.forEach((idx) => {
      const key = headers[idx];
      const rowVal = row[idx];
      if (key) {
        const parsed = Number(rowVal);
        point[key] = Number.isFinite(parsed) ? parsed : 0;
      }
    });
    return point;
  });
}

interface ViewerLoadingStateProps {
  readonly fileName: string;
}

function ViewerLoadingState({ fileName }: Readonly<ViewerLoadingStateProps>) {
  return (
    <div className="flex grow flex-col items-center justify-center space-y-4 py-24">
      <div className="relative flex items-center justify-center">
        <i className="fa-solid fa-circle-notch fa-spin text-accent-indigo text-4xl"></i>
        <i className="fa-solid fa-file text-accent-indigo/60 absolute text-sm"></i>
      </div>
      <div className="text-center">
        <p className="text-xs font-semibold text-white">Carregando e decodificando documento...</p>
        <p className="text-text-muted mt-1 text-[11px]">{fileName}</p>
      </div>
    </div>
  );
}

interface ViewerErrorStateProps {
  readonly error: string;
  readonly rawUrl: string;
  readonly downloadUrl: string;
  readonly fileName: string;
}

function ViewerErrorState({ error, rawUrl, downloadUrl, fileName }: Readonly<ViewerErrorStateProps>) {
  return (
    <div className="flex grow flex-col items-center justify-center py-20 text-center text-xs">
      <div className="mb-3 flex h-12 w-12 items-center justify-center rounded-full bg-rose-500/10 text-rose-400">
        <i className="fa-solid fa-triangle-exclamation text-2xl"></i>
      </div>
      <p className="font-semibold text-rose-300">Não foi possível visualizar este arquivo</p>
      <p className="mt-2 max-w-md rounded-lg border border-rose-900/50 bg-black/40 p-3 font-mono text-[11px] text-rose-200">
        {error}
      </p>
      <div className="mt-4 flex space-x-3">
        <a
          href={rawUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="flex items-center space-x-1.5 rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 text-xs text-white hover:bg-white/10"
        >
          <i className="fa-solid fa-arrow-up-right-from-square"></i>
          <span>Tentar Abrir Raw</span>
        </a>
        <a
          href={downloadUrl}
          download={fileName}
          className="bg-accent-indigo-surface hover:bg-accent-indigo/80 flex items-center space-x-1.5 rounded-lg px-3 py-1.5 text-xs font-semibold text-white"
        >
          <i className="fa-solid fa-download"></i>
          <span>Baixar Arquivo</span>
        </a>
      </div>
    </div>
  );
}

interface ViewerHeaderToolbarProps {
  readonly fileExt: string;
  readonly selectedFile: FileItem;
  readonly pdfTab: PdfTabMode;
  readonly setPdfTab: (tab: PdfTabMode) => void;
  readonly isMarkdown: boolean;
  readonly mdTab: MarkdownTabMode;
  readonly setMdTab: (tab: MarkdownTabMode) => void;
  readonly fileContent: FileContent | null;
  readonly copied: boolean;
  readonly copyToClipboard: (text: string) => void;
  readonly rawUrl: string;
  readonly downloadUrl: string;
  readonly onClose: (() => void) | undefined;
  readonly onStartEdit?: () => void;
}

function ViewerHeaderToolbar({
  fileExt,
  selectedFile,
  pdfTab,
  setPdfTab,
  isMarkdown,
  mdTab,
  setMdTab,
  fileContent,
  copied,
  copyToClipboard,
  rawUrl,
  downloadUrl,
  onClose,
  onStartEdit,
}: Readonly<ViewerHeaderToolbarProps>) {
  return (
    <div className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-white/5 bg-white/2 p-2.5">
      <div className="flex items-center space-x-2">
        <span className="bg-accent-indigo/20 text-accent-indigo-light rounded px-2 py-0.5 text-[10px] font-bold tracking-wider uppercase">
          {fileExt}
        </span>
        <span className="text-text-muted text-xs">{formatFileSize(selectedFile.size)}</span>
      </div>

      <div className="flex items-center space-x-2">
        {selectedFile.category === 'pdf' && (
          <div className="flex items-center rounded-lg border border-white/10 bg-black/30 p-0.5">
            <button
              type="button"
              onClick={() => setPdfTab('visual')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                pdfTab === 'visual'
                  ? 'bg-accent-indigo-surface text-white shadow-sm'
                  : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-eye text-[11px]"></i>
              <span>Visualizador PDF</span>
            </button>
            <button
              type="button"
              onClick={() => setPdfTab('text')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                pdfTab === 'text' ? 'bg-accent-indigo-surface text-white shadow-sm' : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-file-lines text-[11px]"></i>
              <span>Texto RAG</span>
            </button>
          </div>
        )}

        {isMarkdown && (
          <div className="flex items-center rounded-lg border border-white/10 bg-black/30 p-0.5">
            <button
              type="button"
              onClick={() => setMdTab('formatted')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                mdTab === 'formatted'
                  ? 'bg-accent-indigo-surface text-white shadow-sm'
                  : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-book-open text-[11px]"></i>
              <span>Formatado</span>
            </button>
            <button
              type="button"
              onClick={() => setMdTab('raw')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                mdTab === 'raw' ? 'bg-accent-indigo-surface text-white shadow-sm' : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-code text-[11px]"></i>
              <span>Código Fonte</span>
            </button>
          </div>
        )}

        {onStartEdit && (
          <button
            type="button"
            onClick={onStartEdit}
            className="text-text-muted flex items-center space-x-1.5 rounded-lg border border-white/10 bg-white/5 px-2.5 py-1 text-xs transition-colors hover:bg-white/10 hover:text-white"
            title="Editar documento"
          >
            <i className="fa-solid fa-file-pen text-[11px]"></i>
            <span>Editar</span>
          </button>
        )}

        {fileContent?.content && (
          <button
            type="button"
            onClick={() => copyToClipboard(fileContent.content || '')}
            className={`flex items-center space-x-1.5 rounded-lg border border-white/10 px-2.5 py-1 text-xs font-medium transition-all ${
              copied
                ? 'border-emerald-500/50 bg-emerald-500/20 text-emerald-300'
                : 'text-text-muted bg-white/5 hover:bg-white/10 hover:text-white'
            }`}
            title="Copiar conteúdo para a área de transferência"
          >
            <i className={`fa-solid ${copied ? 'fa-check text-emerald-400' : 'fa-copy'}`}></i>
            <span>{copied ? 'Copiado!' : 'Copiar'}</span>
          </button>
        )}

        <a
          href={rawUrl}
          target="_blank"
          rel="noopener noreferrer"
          className="text-text-muted flex items-center space-x-1.5 rounded-lg border border-white/10 bg-white/5 px-2.5 py-1 text-xs transition-colors hover:bg-white/10 hover:text-white"
          title="Abrir arquivo bruto em nova aba"
        >
          <i className="fa-solid fa-arrow-up-right-from-square text-[11px]"></i>
          <span className="hidden sm:inline">Abrir Raw</span>
        </a>

        <a
          href={downloadUrl}
          download={selectedFile.name}
          className="flex items-center space-x-1.5 rounded-lg bg-white/10 px-2.5 py-1 text-xs font-medium text-white transition-colors hover:bg-white/20"
          title="Baixar arquivo original"
        >
          <i className="fa-solid fa-download text-[11px]"></i>
          <span className="hidden sm:inline">Baixar</span>
        </a>

        {onClose && (
          <button
            type="button"
            onClick={onClose}
            className="text-text-muted ml-2 flex h-7 w-7 items-center justify-center rounded-lg hover:bg-white/10 hover:text-white"
          >
            <i className="fa-solid fa-xmark"></i>
          </button>
        )}
      </div>
    </div>
  );
}

interface PdfVisualViewerProps {
  readonly rawUrl: string;
  readonly fileName: string;
  readonly setPdfTab: (t: PdfTabMode) => void;
}

const PDF_ZOOM_MIN = 0.6;
const PDF_ZOOM_MAX = 2.5;
const PDF_ZOOM_STEP = 0.2;

function PdfVisualViewer({ rawUrl, fileName, setPdfTab }: Readonly<PdfVisualViewerProps>) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const [pdfDoc, setPdfDoc] = useState<PDFDocumentProxy | null>(null);
  const [numPages, setNumPages] = useState(0);
  const [pageNumber, setPageNumber] = useState(1);
  const [scale, setScale] = useState(1.1);
  const [loadingPdf, setLoadingPdf] = useState(true);
  const [renderingPage, setRenderingPage] = useState(false);
  const [renderError, setRenderError] = useState<string | null>(null);

  useEffect(() => {
    let active = true;
    let loadingTask: { promise: Promise<PDFDocumentProxy>; destroy: () => Promise<void> } | null = null;
    let loadedDoc: PDFDocumentProxy | null = null;

    setLoadingPdf(true);
    setRenderError(null);
    setPdfDoc(null);
    setNumPages(0);
    setPageNumber(1);

    async function loadPdf() {
      try {
        const pdfjsLib = await import('pdfjs-dist');
        pdfjsLib.GlobalWorkerOptions.workerSrc = '/pdf.worker.min.mjs';
        loadingTask = pdfjsLib.getDocument({ url: rawUrl, withCredentials: true });
        const doc = await loadingTask.promise;
        if (!active) {
          await doc.cleanup();
          return;
        }
        loadedDoc = doc;
        setPdfDoc(doc);
        setNumPages(doc.numPages);
      } catch (err: unknown) {
        if (!active) return;
        const message = err instanceof Error ? err.message : 'Falha ao carregar PDF.';
        if (!/abort|destroy|cancel/i.test(message)) {
          setRenderError(message);
        }
      } finally {
        if (active) {
          setLoadingPdf(false);
        }
      }
    }

    void loadPdf();

    return () => {
      active = false;
      if (loadedDoc) {
        void loadedDoc.cleanup().catch(() => {});
      }
      if (loadingTask) {
        void loadingTask.destroy().catch(() => {});
      }
    };
  }, [rawUrl]);

  useEffect(() => {
    if (!pdfDoc || !canvasRef.current) return;
    let active = true;
    let renderTask: RenderTask | null = null;
    const canvasEl = canvasRef.current;

    async function renderActivePage() {
      if (!pdfDoc) return;
      setRenderingPage(true);
      try {
        const page = await pdfDoc.getPage(pageNumber);
        if (!active) return;
        const dpr = typeof window !== 'undefined' ? Math.min(window.devicePixelRatio || 1, 2) : 1;
        const cssViewport = page.getViewport({ scale });
        const renderViewport = page.getViewport({ scale: scale * dpr });

        canvasEl.width = Math.max(1, Math.floor(renderViewport.width));
        canvasEl.height = Math.max(1, Math.floor(renderViewport.height));
        canvasEl.style.width = `${Math.max(1, Math.floor(cssViewport.width))}px`;
        canvasEl.style.height = `${Math.max(1, Math.floor(cssViewport.height))}px`;

        renderTask = page.render({ canvas: canvasEl, viewport: renderViewport });
        await renderTask.promise;
      } catch (err: unknown) {
        if (!active) return;
        const isCancelled =
          err instanceof Error && (err.name === 'RenderingCancelledException' || /cancel/i.test(err.message));
        if (!isCancelled) {
          setRenderError(err instanceof Error ? err.message : 'Erro ao renderizar página do PDF.');
        }
      } finally {
        if (active) {
          setRenderingPage(false);
        }
      }
    }

    void renderActivePage();

    return () => {
      active = false;
      if (renderTask) {
        renderTask.cancel();
      }
    };
  }, [pdfDoc, pageNumber, scale]);

  const zoomOut = () => setScale((s) => Math.max(PDF_ZOOM_MIN, Number((s - PDF_ZOOM_STEP).toFixed(2))));
  const zoomIn = () => setScale((s) => Math.min(PDF_ZOOM_MAX, Number((s + PDF_ZOOM_STEP).toFixed(2))));
  const zoomReset = () => setScale(1.0);

  return (
    <div className="relative flex min-h-0 flex-1 flex-col overflow-hidden rounded-xl border border-white/10 bg-black/40 shadow-2xl">
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-white/10 bg-white/3 px-3 py-2 text-xs">
        <div className="flex items-center space-x-1.5">
          <button
            type="button"
            disabled={pageNumber <= 1 || numPages === 0}
            onClick={() => setPageNumber((p) => Math.max(1, p - 1))}
            aria-label="Página anterior"
            className="text-text-muted flex h-7 w-7 items-center justify-center rounded-md border border-white/10 bg-black/40 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-40"
          >
            <i className="fa-solid fa-chevron-left text-[11px]"></i>
          </button>
          <span className="min-w-24 text-center font-mono text-[11px] text-neutral-200">
            Página {numPages > 0 ? pageNumber : 0} / {numPages}
          </span>
          <button
            type="button"
            disabled={pageNumber >= numPages || numPages === 0}
            onClick={() => setPageNumber((p) => Math.min(numPages, p + 1))}
            aria-label="Próxima página"
            className="text-text-muted flex h-7 w-7 items-center justify-center rounded-md border border-white/10 bg-black/40 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-40"
          >
            <i className="fa-solid fa-chevron-right text-[11px]"></i>
          </button>
        </div>

        <div className="flex items-center space-x-1.5">
          <button
            type="button"
            disabled={scale <= PDF_ZOOM_MIN}
            onClick={zoomOut}
            aria-label="Diminuir zoom"
            className="text-text-muted flex h-7 w-7 items-center justify-center rounded-md border border-white/10 bg-black/40 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-40"
          >
            <i className="fa-solid fa-minus text-[11px]"></i>
          </button>
          <button
            type="button"
            onClick={zoomReset}
            title="Restaurar zoom para 100%"
            className="rounded-md border border-white/10 bg-black/40 px-2.5 py-1 font-mono text-[11px] text-neutral-200 transition-colors hover:bg-white/10 hover:text-white"
          >
            {Math.round(scale * 100)}%
          </button>
          <button
            type="button"
            disabled={scale >= PDF_ZOOM_MAX}
            onClick={zoomIn}
            aria-label="Aumentar zoom"
            className="text-text-muted flex h-7 w-7 items-center justify-center rounded-md border border-white/10 bg-black/40 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-40"
          >
            <i className="fa-solid fa-plus text-[11px]"></i>
          </button>
        </div>
      </div>

      <div className="relative flex min-h-0 flex-1 items-start justify-center overflow-auto bg-slate-950/70 p-4">
        {(loadingPdf || renderingPage) && !renderError && (
          <div className="pointer-events-none absolute inset-0 z-10 flex flex-col items-center justify-center space-y-2 bg-black/45 backdrop-blur-xs">
            <i className="fa-solid fa-circle-notch fa-spin text-accent-indigo text-2xl"></i>
            <span className="text-text-muted text-[11px]">Renderizando PDF ({fileName})...</span>
          </div>
        )}

        {renderError ? (
          <div className="text-text-muted flex h-full flex-col items-center justify-center p-8 text-center text-xs">
            <i className="fa-solid fa-file-pdf mb-3 text-4xl text-rose-400"></i>
            <p className="font-semibold text-white">Visualização de PDF Integrada Indisponível</p>
            <p className="mt-1 max-w-sm text-rose-200/80">{renderError}</p>
            <div className="mt-4 flex space-x-3">
              <a
                href={rawUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="bg-accent-indigo-surface rounded-lg px-3 py-1.5 text-xs font-medium text-white shadow"
              >
                Abrir PDF em Nova Aba
              </a>
              <button
                type="button"
                onClick={() => setPdfTab('text')}
                className="rounded-lg border border-white/10 bg-white/5 px-3 py-1.5 text-xs text-white hover:bg-white/10"
              >
                Ver Texto RAG
              </button>
            </div>
          </div>
        ) : (
          <canvas ref={canvasRef} aria-label={fileName} className="rounded-lg shadow-2xl ring-1 ring-white/10" />
        )}
      </div>
    </div>
  );
}

interface EditorialReaderViewerProps {
  readonly category: string;
  readonly words: number | undefined;
  readonly content: string | undefined;
  readonly docSearch: string;
  readonly setDocSearch: (val: string) => void;
  readonly fontSize: ReaderFontSize;
  readonly setFontSize: (size: ReaderFontSize) => void;
}

function EditorialReaderViewer({
  category,
  words,
  content,
  docSearch,
  setDocSearch,
  fontSize,
  setFontSize,
}: Readonly<EditorialReaderViewerProps>) {
  return (
    <div className="flex grow flex-col space-y-3">
      <div className="border-accent-indigo/20 bg-accent-indigo-surface/5 flex flex-wrap items-center justify-between gap-2 rounded-lg border px-3 py-2 text-xs">
        <div className="flex items-center space-x-2">
          <i className="fa-solid fa-wand-magic-sparkles text-accent-indigo-light"></i>
          <span className="text-accent-indigo-light font-semibold">
            {category === 'pdf'
              ? 'Motor RAG Nexus (Extração Vetorial & Textual)'
              : 'Modo Leitor Editorial Nexus (Documento Office)'}
          </span>
          {words ? (
            <span className="text-text-muted text-[11px]">
              • {words.toLocaleString()} palavras (~{Math.max(1, Math.ceil(words / 200))} min de leitura)
            </span>
          ) : null}
        </div>

        <div className="flex items-center space-x-2">
          <div className="relative">
            <i className="fa-solid fa-magnifying-glass text-text-muted absolute top-2 left-2.5 text-[10px]"></i>
            <input
              type="text"
              placeholder="Pesquisar no texto..."
              value={docSearch}
              onChange={(e) => setDocSearch(e.target.value)}
              className="focus:border-accent-indigo w-36 rounded-md border border-white/10 bg-black/40 py-1 pr-2.5 pl-7 text-xs text-white placeholder-white/30 focus:outline-none sm:w-48"
            />
          </div>

          <div className="flex items-center rounded-md border border-white/10 bg-black/30 p-0.5">
            <button
              type="button"
              onClick={() => setFontSize('sm')}
              className={`rounded px-1.5 py-0.5 text-[10px] font-bold ${
                fontSize === 'sm' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
              }`}
              title="Fonte pequena"
            >
              A
            </button>
            <button
              type="button"
              onClick={() => setFontSize('base')}
              className={`rounded px-1.5 py-0.5 text-xs font-bold ${
                fontSize === 'base' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
              }`}
              title="Fonte média"
            >
              A+
            </button>
            <button
              type="button"
              onClick={() => setFontSize('lg')}
              className={`rounded px-1.5 py-0.5 text-sm font-bold ${
                fontSize === 'lg' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
              }`}
              title="Fonte grande"
            >
              A++
            </button>
          </div>
        </div>
      </div>

      <div
        className={`max-h-[68vh] grow overflow-y-auto rounded-xl border border-white/5 bg-black/30 p-6 leading-relaxed whitespace-pre-wrap ${
          FONT_SIZE_TEXT_CLASS[fontSize]
        } selection:bg-accent-indigo text-neutral-200 selection:text-white`}
      >
        {renderHighlightedText(content, docSearch, '[Sem texto legível extraído]')}
      </div>
    </div>
  );
}

interface MarkdownHeadingItem {
  readonly level: number;
  readonly text: string;
  readonly slug: string;
}

function stripFrontmatterAndNormalize(content: string | undefined): {
  body: string;
  frontmatterEntries: readonly [string, string][];
} {
  if (!content) return { body: '', frontmatterEntries: [] };
  const match = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/.exec(content);
  if (!match) return { body: content, frontmatterEntries: [] };

  const rawYaml = match[1] ?? '';
  const entries: [string, string][] = [];
  for (const line of rawYaml.split(/\r?\n/)) {
    const kv = /^([a-zA-Z0-9_-]+):(.+)$/.exec(line.trim());
    if (kv?.[1] && kv?.[2]) {
      const cleanedVal = kv[2].trim().replace(/^["']|["']$/g, '');
      if (cleanedVal) entries.push([kv[1], cleanedVal]);
    }
  }
  return {
    body: content.slice(match[0].length),
    frontmatterEntries: entries.slice(0, 8),
  };
}

function extractMarkdownToc(content: string | undefined): MarkdownHeadingItem[] {
  if (!content) return [];
  const lines = content.split('\n');
  const items: MarkdownHeadingItem[] = [];
  const slugCounts = new Map<string, number>();
  let inFence = false;

  for (const rawLine of lines) {
    const line = rawLine.trimEnd();
    if (/^ {0,3}(```|~~~)/.test(line)) {
      inFence = !inFence;
      continue;
    }
    if (inFence) continue;

    const heading = parseMarkdownHeading(line);
    if (!heading) continue;
    const { level, title: rawTitle } = heading;
    const cleanedText = stripMarkdownLinkTargets(rawTitle)
      .replace(/\$\\to\$|\$\\rightarrow\$/g, '→')
      .replace(/\$([^$]+)\$/g, '$1')
      .replace(/[`*_~]/g, '')
      .trim();
    if (!cleanedText) continue;

    const baseSlug = cleanedText
      .toLowerCase()
      .replace(/[^\p{L}\p{N}\s-]/gu, '')
      .trim()
      .replace(/\s+/g, '-');
    if (!baseSlug) continue;

    const count = slugCounts.get(baseSlug) ?? 0;
    slugCounts.set(baseSlug, count + 1);
    const slug = count === 0 ? baseSlug : `${baseSlug}-${count}`;
    items.push({ level, text: cleanedText, slug });
  }
  return items;
}

function parseMarkdownHeading(line: string): { level: number; title: string } | null {
  const leadingSpaces = line.length - line.trimStart().length;
  if (leadingSpaces > 3) return null;
  const trimmedLine = line.slice(leadingSpaces);
  let level = 0;
  while (trimmedLine[level] === '#' && level < 4) level += 1;
  if (level === 0 || level > 3 || !/\s/.test(trimmedLine[level] ?? '')) return null;

  let title = trimmedLine.slice(level).trim();
  let end = title.length;
  while (end > 0 && title[end - 1] === '#') end -= 1;
  if (end < title.length && end > 0 && /\s/.test(title[end - 1] ?? '')) {
    title = title.slice(0, end).trimEnd();
  }
  return title ? { level, title } : null;
}

function stripMarkdownLinkTargets(text: string): string {
  let result = '';
  let cursor = 0;
  while (cursor < text.length) {
    const labelStart = text.indexOf('[', cursor);
    if (labelStart < 0) return result + text.slice(cursor);
    const labelEnd = text.indexOf('](', labelStart + 1);
    const targetEnd = labelEnd < 0 ? -1 : text.indexOf(')', labelEnd + 2);
    if (labelEnd < 0 || targetEnd < 0) {
      result += text.slice(cursor, labelStart + 1);
      cursor = labelStart + 1;
      continue;
    }
    result += text.slice(cursor, labelStart) + text.slice(labelStart + 1, labelEnd);
    cursor = targetEnd + 1;
  }
  return result;
}

interface MarkdownViewerProps {
  readonly content: string | undefined;
  readonly mdTab: MarkdownTabMode;
  readonly wrapLines: boolean;
  readonly setWrapLines: (w: boolean) => void;
  readonly onNavigateRelativeLink?: (href: string) => void;
}

function MarkdownViewer({
  content,
  mdTab,
  wrapLines,
  setWrapLines,
  onNavigateRelativeLink,
}: Readonly<MarkdownViewerProps>) {
  const [showToc, setShowToc] = useState(false);
  const { body, frontmatterEntries } = useMemo(() => stripFrontmatterAndNormalize(content), [content]);
  const toc = useMemo(() => extractMarkdownToc(body), [body]);
  const stats = useMemo(() => {
    const text = content?.trim() || '';
    if (!text) return { words: 0, minutes: 0, lines: 0 };
    const words = text.split(/\s+/).length;
    return {
      words,
      minutes: Math.max(1, Math.ceil(words / 200)),
      lines: content ? content.split('\n').length : 0,
    };
  }, [content]);

  const scrollToHeading = (slug: string) => {
    const target = document.getElementById(slug);
    if (target) {
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  };

  return (
    <div className="flex grow flex-col space-y-2">
      {mdTab === 'formatted' ? (
        <>
          <div className="text-text-muted flex flex-wrap items-center justify-between gap-2 rounded-lg border border-white/5 bg-white/2 px-3 py-1.5 text-[11px]">
            <div className="flex items-center space-x-2">
              <i className="fa-solid fa-book-open text-accent-indigo-light"></i>
              <span>
                {stats.words.toLocaleString()} palavras • ~{stats.minutes} min de leitura
              </span>
            </div>
            {toc.length > 0 && (
              <button
                type="button"
                onClick={() => setShowToc((prev) => !prev)}
                className={`flex items-center space-x-1.5 rounded-md border px-2 py-0.5 text-[11px] transition-colors ${
                  showToc
                    ? 'border-accent-indigo/50 bg-accent-indigo/20 text-white'
                    : 'text-text-muted border-white/10 bg-black/30 hover:text-white'
                }`}
              >
                <i className="fa-solid fa-list-ul text-[10px]"></i>
                <span>Índice ({toc.length})</span>
              </button>
            )}
          </div>

          {showToc && toc.length > 0 && (
            <nav
              aria-label="Índice do documento"
              className="max-h-48 overflow-y-auto rounded-xl border border-white/10 bg-black/40 p-3 text-xs"
            >
              <ul className="space-y-1">
                {toc.map((item) => (
                  <li key={item.slug} style={{ paddingLeft: `${(item.level - 1) * 12}px` }}>
                    <button
                      type="button"
                      onClick={() => scrollToHeading(item.slug)}
                      className="text-text-muted hover:text-accent-indigo-light block w-full truncate text-left transition-colors"
                    >
                      {item.text}
                    </button>
                  </li>
                ))}
              </ul>
            </nav>
          )}

          <div className="max-h-[70vh] grow overflow-y-auto rounded-xl border border-white/5 bg-black/30 p-6">
            {frontmatterEntries.length > 0 && (
              <div className="mb-6 flex flex-wrap gap-2 rounded-xl border border-white/10 bg-white/3 p-3">
                {frontmatterEntries.map(([k, v], entryIdx) => (
                  <span
                    key={`${k}-${entryIdx}`}
                    className="inline-flex items-center space-x-1.5 rounded-md border border-white/10 bg-black/40 px-2.5 py-1 text-[11px]"
                  >
                    <span className="font-mono text-indigo-300/80 uppercase">{k}:</span>
                    <span className="text-neutral-200">{v}</span>
                  </span>
                ))}
              </div>
            )}
            <SotaMarkdown content={body} onRelativeLinkClick={onNavigateRelativeLink} />
          </div>
        </>
      ) : (
        <div className="flex flex-col space-y-2">
          <div className="text-text-muted flex items-center justify-between text-[11px]">
            <span>Código Fonte Markdown ({stats.lines} linhas)</span>
            <button type="button" onClick={() => setWrapLines(!wrapLines)} className="hover:text-white">
              Quebra de linha: {wrapLines ? 'Ativada' : 'Desativada'}
            </button>
          </div>
          <div
            className={`max-h-[68vh] grow overflow-auto rounded-xl border border-white/5 bg-black/40 p-4 font-mono text-xs text-indigo-200 ${
              wrapLines ? 'whitespace-pre-wrap' : 'whitespace-pre'
            }`}
          >
            {content || '[Arquivo Vazio]'}
          </div>
        </div>
      )}
    </div>
  );
}

// ---------------------------------------------------------------------------
// Editor API unificada (CodeMirror avançado / textarea simples) + toolbar Markdown
// ---------------------------------------------------------------------------

interface EditorApi {
  getSelection: () => { from: number; to: number; text: string };
  getLineBounds: () => { start: number; end: number };
  getRange: (from: number, to: number) => string;
  replaceRange: (from: number, to: number, text: string) => void;
}

interface MarkdownToolbarAction {
  readonly id: string;
  readonly icon?: string;
  readonly label?: string;
  readonly title: string;
  readonly apply: (api: EditorApi) => void;
}

function wrapSelection(api: EditorApi, before: string, after: string, placeholder = 'texto'): void {
  const sel = api.getSelection();
  const inner = sel.text || placeholder;
  api.replaceRange(sel.from, sel.to, `${before}${inner}${after}`);
}

function prefixLine(api: EditorApi, prefix: string): void {
  const sel = api.getSelection();
  if (sel.from !== sel.to) {
    const lines = sel.text.split('\n');
    const toggled = lines.map((l) => (l.startsWith(prefix) ? l.slice(prefix.length) : `${prefix}${l}`));
    api.replaceRange(sel.from, sel.to, toggled.join('\n'));
    return;
  }
  const { start, end } = api.getLineBounds();
  const lineText = api.getRange(start, end);
  const next = lineText.startsWith(prefix) ? lineText.slice(prefix.length) : `${prefix}${lineText}`;
  api.replaceRange(start, end, next);
}

const MARKDOWN_ACTIONS: readonly MarkdownToolbarAction[] = [
  {
    id: 'h1',
    label: 'H1',
    title: 'Título 1',
    apply: (api) => prefixLine(api, '# '),
  },
  {
    id: 'h2',
    label: 'H2',
    title: 'Título 2',
    apply: (api) => prefixLine(api, '## '),
  },
  {
    id: 'h3',
    label: 'H3',
    title: 'Título 3',
    apply: (api) => prefixLine(api, '### '),
  },
  {
    id: 'bold',
    icon: 'fa-bold',
    title: 'Negrito',
    apply: (api) => wrapSelection(api, '**', '**'),
  },
  {
    id: 'italic',
    icon: 'fa-italic',
    title: 'Itálico',
    apply: (api) => wrapSelection(api, '*', '*'),
  },
  {
    id: 'strike',
    icon: 'fa-strikethrough',
    title: 'Tachado',
    apply: (api) => wrapSelection(api, '~~', '~~'),
  },
  {
    id: 'code',
    icon: 'fa-code',
    title: 'Código inline',
    apply: (api) => wrapSelection(api, '`', '`', 'código'),
  },
  {
    id: 'codeblock',
    icon: 'fa-file-code',
    title: 'Bloco de código',
    apply: (api) => {
      const sel = api.getSelection();
      api.replaceRange(sel.from, sel.to, `\n\`\`\`\n${sel.text || 'código'}\n\`\`\`\n`);
    },
  },
  {
    id: 'link',
    icon: 'fa-link',
    title: 'Link',
    apply: (api) => {
      const sel = api.getSelection();
      api.replaceRange(sel.from, sel.to, `[${sel.text || 'texto'}](https://)`);
    },
  },
  {
    id: 'ul',
    icon: 'fa-list-ul',
    title: 'Lista',
    apply: (api) => prefixLine(api, '- '),
  },
  {
    id: 'ol',
    icon: 'fa-list-ol',
    title: 'Lista numerada',
    apply: (api) => prefixLine(api, '1. '),
  },
  {
    id: 'quote',
    icon: 'fa-quote-left',
    title: 'Citação',
    apply: (api) => prefixLine(api, '> '),
  },
  {
    id: 'table',
    icon: 'fa-table',
    title: 'Tabela',
    apply: (api) => {
      const sel = api.getSelection();
      const tpl = '\n| Coluna 1 | Coluna 2 | Coluna 3 |\n| --- | --- | --- |\n|  |  |  |\n';
      api.replaceRange(sel.from, sel.to, tpl);
    },
  },
  {
    id: 'hr',
    icon: 'fa-minus',
    title: 'Divisor',
    apply: (api) => {
      const sel = api.getSelection();
      api.replaceRange(sel.from, sel.to, '\n\n---\n\n');
    },
  },
];

function MarkdownFormatToolbar({ api }: { readonly api: EditorApi }) {
  return (
    <div className="flex flex-wrap items-center gap-0.5 rounded-lg border border-white/10 bg-black/30 p-1">
      {MARKDOWN_ACTIONS.map((action) => (
        <button
          key={action.id}
          type="button"
          onClick={() => action.apply(api)}
          title={action.title}
          aria-label={action.title}
          className="text-text-muted rounded-md px-2 py-1 text-[11px] transition-colors hover:bg-white/10 hover:text-white"
        >
          {action.label ? (
            <span className="font-bold">{action.label}</span>
          ) : (
            <i className={`fa-solid ${action.icon}`}></i>
          )}
        </button>
      ))}
    </div>
  );
}

interface FileEditorPanelProps {
  readonly filename: string;
  readonly value: string;
  readonly dirty: boolean;
  readonly engine: 'simple' | 'advanced';
  readonly saving: boolean;
  readonly feedback: { ok: boolean; msg: string } | null;
  readonly onEngineChange: (engine: 'simple' | 'advanced') => void;
  readonly onChange: (value: string) => void;
  readonly onSave: () => void;
  readonly onCancel: () => void;
}

function FileEditorPanel({
  filename,
  value,
  dirty,
  engine,
  saving,
  feedback,
  onEngineChange,
  onChange,
  onSave,
  onCancel,
}: Readonly<FileEditorPanelProps>) {
  const cmRef = useRef<CodeMirrorPaneHandle | null>(null);
  const taRef = useRef<HTMLTextAreaElement | null>(null);
  const isMarkdown = /\.(md|mdx|markdown)$/i.test(filename);

  const editorApi = useMemo<EditorApi>(() => {
    if (engine === 'advanced') {
      return {
        getSelection: () => cmRef.current?.getSelection() ?? { from: 0, to: 0, text: '' },
        getLineBounds: () => cmRef.current?.getLineBounds() ?? { start: 0, end: 0 },
        getRange: (f, t) => cmRef.current?.getRange(f, t) ?? '',
        replaceRange: (f, t, text) => cmRef.current?.replaceRange(f, t, text),
      };
    }
    return {
      getSelection: () => {
        const el = taRef.current;
        if (!el) return { from: 0, to: 0, text: '' };
        const from = el.selectionStart ?? 0;
        const to = el.selectionEnd ?? from;
        return { from, to, text: value.slice(from, to) };
      },
      getLineBounds: () => {
        const el = taRef.current;
        if (!el) return { start: 0, end: 0 };
        const pos = el.selectionStart ?? 0;
        const start = value.lastIndexOf('\n', Math.max(0, pos - 1)) + 1;
        const nl = value.indexOf('\n', pos);
        return { start, end: nl === -1 ? value.length : nl };
      },
      getRange: (f, t) => value.slice(f, t),
      replaceRange: (f, t, text) => {
        const el = taRef.current;
        const next = value.slice(0, f) + text + value.slice(t);
        const caret = f + text.length;
        onChange(next);
        requestAnimationFrame(() => {
          if (el) {
            el.focus();
            el.setSelectionRange(caret, caret);
          }
        });
      },
    };
  }, [engine, value, onChange]);

  return (
    <div className="flex min-h-0 grow flex-col space-y-2">
      <div className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-white/5 bg-white/2 p-2">
        <div className="flex items-center space-x-2">
          <div className="flex items-center rounded-lg border border-white/10 bg-black/30 p-0.5">
            <button
              type="button"
              onClick={() => onEngineChange('simple')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                engine === 'simple' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-pen text-[11px]"></i>
              <span>Simples</span>
            </button>
            <button
              type="button"
              onClick={() => onEngineChange('advanced')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                engine === 'advanced' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-code text-[11px]"></i>
              <span>Avançado</span>
            </button>
          </div>
          {dirty && <span className="text-[10px] font-semibold text-amber-300">● não salvo</span>}
          {isMarkdown && <MarkdownFormatToolbar api={editorApi} />}
        </div>
        <div className="flex items-center space-x-2">
          {feedback && !feedback.ok && <span className="text-[11px] text-rose-300">{feedback.msg}</span>}
          <button
            type="button"
            onClick={onCancel}
            className="text-text-muted rounded-lg border border-white/10 bg-white/5 px-2.5 py-1 text-xs transition-colors hover:bg-white/10 hover:text-white"
          >
            Cancelar
          </button>
          <button
            type="button"
            onClick={onSave}
            disabled={saving || !dirty}
            className="flex items-center space-x-1.5 rounded-lg bg-emerald-500/20 px-3 py-1 text-xs font-semibold text-emerald-200 transition-colors hover:bg-emerald-500/30 disabled:cursor-not-allowed disabled:opacity-40"
          >
            <i className={`fa-solid ${saving ? 'fa-circle-notch fa-spin' : 'fa-floppy-disk'}`}></i>
            <span>{saving ? 'Salvando...' : 'Salvar (Ctrl+S)'}</span>
          </button>
        </div>
      </div>

      <div className="min-h-0 grow overflow-hidden rounded-xl border border-white/10 bg-black/50">
        {engine === 'advanced' ? (
          <CodeMirrorPaneClient
            ref={cmRef}
            filename={filename}
            value={value}
            onChange={onChange}
            className="h-full min-h-72 w-full"
          />
        ) : (
          <textarea
            ref={taRef}
            value={value}
            onChange={(e) => onChange(e.target.value)}
            spellCheck={false}
            className="h-full min-h-72 w-full resize-none bg-transparent p-3 font-mono text-xs leading-relaxed text-indigo-100 focus:outline-none"
          />
        )}
      </div>
    </div>
  );
}

interface CodeTextViewerProps {
  readonly content: string | undefined;
  readonly filename: string;
  readonly wrapLines: boolean;
  readonly setWrapLines: (w: boolean) => void;
}

function CodeTextViewer({ content, filename, wrapLines, setWrapLines }: Readonly<CodeTextViewerProps>) {
  const lines = useMemo(() => (content ? content.split('\n') : []), [content]);

  return (
    <div className="flex grow flex-col space-y-2">
      <div className="text-text-muted flex flex-wrap items-center justify-between gap-2 text-[11px]">
        <div className="flex items-center space-x-2">
          <span className="text-accent-indigo-light font-mono">{content ? `${lines.length} linhas` : '0 linhas'}</span>
          <span>•</span>
          <span>{content ? `${content.length.toLocaleString()} caracteres` : '0 caracteres'}</span>
          <span className="text-text-muted/60">• Busca: Ctrl+F</span>
        </div>
        <button type="button" onClick={() => setWrapLines(!wrapLines)} className="hover:text-white">
          Quebra de linha: {wrapLines ? 'Ativada' : 'Desativada'}
        </button>
      </div>

      <div className="max-h-[68vh] grow overflow-hidden rounded-xl border border-white/5 bg-black/40">
        {content === undefined ? (
          <div className="text-text-muted p-4 text-xs italic">Sem conteúdo textual disponível.</div>
        ) : (
          <CodeMirrorPane
            filename={filename}
            value={content}
            readOnly
            lineWrap={wrapLines}
            className="h-full min-h-64 w-full"
          />
        )}
      </div>
    </div>
  );
}

// ---------------------------------------------------------------------------
// JSON Tree Viewer — estrutura colapsável com tipagem visual
// ---------------------------------------------------------------------------

type JsonValue = string | number | boolean | null | JsonValue[] | { [key: string]: JsonValue };

interface JsonTreeViewerProps {
  readonly content: string | undefined;
}

function createStableKeys<T>(items: readonly T[], identity: (item: T) => string): string[] {
  const occurrences = new Map<string, number>();
  return items.map((item) => {
    const value = identity(item);
    const occurrence = occurrences.get(value) ?? 0;
    occurrences.set(value, occurrence + 1);
    return `${value}:${occurrence}`;
  });
}

const JSON_PRIMITIVE_CLASS: Record<string, string> = {
  string: 'text-emerald-300',
  number: 'text-sky-300',
  boolean: 'text-amber-300',
  null: 'text-rose-300 italic',
};

function jsonTypeOf(value: JsonValue): string {
  if (value === null) return 'null';
  if (Array.isArray(value)) return 'array';
  return typeof value === 'object' ? 'object' : typeof value;
}

function JsonPrimitive({ value }: { readonly value: Exclude<JsonValue, object> }) {
  const type = jsonTypeOf(value);
  let rendered = String(value as string | number | boolean);
  if (type === 'string') rendered = `"${value}"`;
  if (type === 'null') rendered = 'null';
  return (
    <span className={`font-mono text-[11px] ${JSON_PRIMITIVE_CLASS[type] ?? 'text-neutral-200'}`}>{rendered}</span>
  );
}

function JsonNode({
  name,
  value,
  depth,
  defaultOpenDepth,
}: {
  readonly name?: string;
  readonly value: JsonValue;
  readonly depth: number;
  readonly defaultOpenDepth: number;
}) {
  const [open, setOpen] = useState(depth < defaultOpenDepth);
  const type = jsonTypeOf(value);
  const isContainer = type === 'object' || type === 'array';
  let entries: [string, JsonValue][] = [];
  if (Array.isArray(value)) {
    entries = value.map((item, index) => [String(index), item]);
  } else if (type === 'object' && value !== null) {
    entries = Object.entries(value);
  }
  const count = isContainer ? entries.length : 0;
  const openBrace = type === 'array' ? '[' : '{';
  const closeBrace = type === 'array' ? ']' : '}';

  if (!isContainer) {
    return (
      <div className="flex items-baseline gap-1.5 py-px" style={{ paddingLeft: `${depth * 14 + 8}px` }}>
        {name !== undefined && (
          <>
            <span className="font-mono text-[11px] text-indigo-300">"{name}"</span>
            <span className="text-text-muted text-[11px]">:</span>
          </>
        )}
        <JsonPrimitive value={value as Exclude<JsonValue, object>} />
      </div>
    );
  }

  return (
    <div>
      <button
        type="button"
        onClick={() => setOpen((o) => !o)}
        className="flex w-full items-center gap-1.5 rounded px-1 py-px text-left hover:bg-white/5"
        style={{ paddingLeft: `${depth * 14 + 8}px` }}
        aria-expanded={open}
      >
        <i
          className={`fa-solid fa-chevron-right text-text-muted text-[8px] transition-transform ${open ? 'rotate-90' : ''}`}
        ></i>
        {name !== undefined && (
          <>
            <span className="font-mono text-[11px] text-indigo-300">"{name}"</span>
            <span className="text-text-muted text-[11px]">:</span>
          </>
        )}
        <span className="font-mono text-[11px] text-amber-300/90">
          {openBrace}
          {!open && <span className="text-text-muted">…{closeBrace}</span>}
        </span>
        {open && <span className="font-mono text-[11px] text-amber-300/90">{closeBrace}</span>}
        <span className="text-text-muted ml-auto rounded bg-white/5 px-1.5 py-px font-mono text-[9px]">
          {count} {type === 'array' ? 'itens' : 'chaves'}
        </span>
      </button>
      {open && (
        <div className="border-l border-white/10">
          {entries.map(([k, v], i) => (
            <JsonNode
              key={`${depth}-${k}-${i}`}
              {...(!Array.isArray(value) ? { name: k } : {})}
              value={v}
              depth={depth + 1}
              defaultOpenDepth={defaultOpenDepth}
            />
          ))}
          {count === 0 && (
            <div className="text-text-muted py-px pl-4 font-mono text-[10px] italic">
              {openBrace}
              {closeBrace} vazio
            </div>
          )}
        </div>
      )}
    </div>
  );
}

function JsonTreeViewer({ content }: Readonly<JsonTreeViewerProps>) {
  const [view, setView] = useState<'tree' | 'source'>('tree');
  const [openDepth, setOpenDepth] = useState(2);

  const parsed = useMemo<{ ok: true; value: JsonValue } | { ok: false; error: string }>(() => {
    if (content === undefined) return { ok: false, error: 'Sem conteúdo.' };
    try {
      return { ok: true, value: JSON.parse(content) as JsonValue };
    } catch (err) {
      return { ok: false, error: err instanceof Error ? err.message : 'JSON inválido.' };
    }
  }, [content]);

  const stats = useMemo(() => {
    if (!parsed.ok) return null;
    let nodes = 0;
    const walk = (v: JsonValue): void => {
      nodes += 1;
      if (Array.isArray(v)) v.forEach(walk);
      else if (v !== null && typeof v === 'object') Object.values(v).forEach(walk);
    };
    walk(parsed.value);
    return nodes;
  }, [parsed]);

  return (
    <div className="flex min-h-0 grow flex-col space-y-2">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center space-x-2 text-[11px]">
          <div className="flex items-center rounded-lg border border-white/10 bg-black/30 p-0.5">
            <button
              type="button"
              onClick={() => setView('tree')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                view === 'tree' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-sitemap text-[10px]"></i>
              <span>Árvore</span>
            </button>
            <button
              type="button"
              onClick={() => setView('source')}
              className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                view === 'source' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
              }`}
            >
              <i className="fa-solid fa-code text-[10px]"></i>
              <span>Fonte</span>
            </button>
          </div>
          {view === 'tree' && parsed.ok && (
            <div className="text-text-muted flex items-center space-x-2">
              <span>{stats?.toLocaleString()} nós</span>
              <button
                type="button"
                onClick={() => setOpenDepth((d) => (d >= 8 ? 0 : d + 2))}
                className="text-accent-indigo-light hover:text-white"
                title="Alterna profundidade de expansão inicial"
              >
                Profundidade: {openDepth === 0 ? 'tudo' : openDepth}
              </button>
            </div>
          )}
        </div>
        <span className="text-text-muted/60 text-[10px]">JSON • UTF-8</span>
      </div>

      <JsonTreeContent view={view} parsed={parsed} content={content} openDepth={openDepth} />
    </div>
  );
}

type ParsedJson = { ok: true; value: JsonValue } | { ok: false; error: string };

function JsonTreeContent({
  view,
  parsed,
  content,
  openDepth,
}: {
  readonly view: 'tree' | 'source';
  readonly parsed: ParsedJson;
  readonly content: string | undefined;
  readonly openDepth: number;
}) {
  if (view === 'source') {
    return (
      <CodeMirrorPane
        filename="documento.json"
        value={content ?? ''}
        readOnly
        lineWrap={false}
        className="max-h-[68vh] min-h-64 w-full rounded-xl border border-white/5 bg-black/40"
      />
    );
  }
  if (!parsed.ok) {
    return (
      <div className="rounded-xl border border-amber-500/20 bg-amber-500/5 p-4">
        <p className="mb-2 flex items-center gap-2 text-xs font-semibold text-amber-300">
          <i aria-hidden="true" className="fa-solid fa-triangle-exclamation"></i>
          <span>JSON inválido — exibindo fonte</span>
        </p>
        <CodeMirrorPane
          filename="documento.json"
          value={content ?? ''}
          readOnly
          lineWrap={false}
          className="max-h-[60vh] min-h-48 w-full"
        />
        <p className="text-text-muted mt-2 font-mono text-[10px]">{parsed.error}</p>
      </div>
    );
  }
  return (
    <div className="max-h-[68vh] grow overflow-auto rounded-xl border border-white/5 bg-black/40 p-2">
      <JsonNode value={parsed.value} depth={0} defaultOpenDepth={openDepth} />
    </div>
  );
}

// ---------------------------------------------------------------------------
// HTML Preview — render sandboxed + alternância para código-fonte
// ---------------------------------------------------------------------------

function HtmlDocumentViewer({
  content,
  filename,
  wrapLines,
  setWrapLines,
}: {
  readonly content: string | undefined;
  readonly filename: string;
  readonly wrapLines: boolean;
  readonly setWrapLines: (w: boolean) => void;
}) {
  const [tab, setTab] = useState<'preview' | 'code'>('preview');
  const previewContent =
    content === undefined ? (
      <div className="text-text-muted rounded-xl border border-white/5 bg-black/40 p-4 text-xs italic">
        Sem conteúdo HTML disponível.
      </div>
    ) : (
      <div className="flex min-h-0 grow flex-col overflow-hidden rounded-xl border border-white/10 bg-white">
        <div className="flex items-center space-x-1.5 border-b border-black/10 bg-neutral-100 px-3 py-1.5">
          <span className="h-2.5 w-2.5 rounded-full bg-rose-400"></span>
          <span className="h-2.5 w-2.5 rounded-full bg-amber-400"></span>
          <span className="h-2.5 w-2.5 rounded-full bg-emerald-400"></span>
          <span className="text-text-muted ml-2 truncate font-mono text-[10px]">{filename}</span>
          <span className="text-text-muted/70 ml-auto text-[9px] uppercase">sandbox isolado</span>
        </div>
        <iframe
          title={`Preview de ${filename}`}
          sandbox=""
          srcDoc={content}
          className="min-h-96 w-full flex-1 bg-white"
        />
      </div>
    );
  const codeContent = (
    <CodeMirrorPane
      filename={filename}
      value={content ?? ''}
      readOnly
      lineWrap={wrapLines}
      className="max-h-[68vh] min-h-64 w-full rounded-xl border border-white/5 bg-black/40"
    />
  );

  return (
    <div className="flex min-h-0 grow flex-col space-y-2">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center rounded-lg border border-white/10 bg-black/30 p-0.5">
          <button
            type="button"
            onClick={() => setTab('preview')}
            className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
              tab === 'preview' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
            }`}
          >
            <i className="fa-solid fa-eye text-[10px]"></i>
            <span>Preview</span>
          </button>
          <button
            type="button"
            onClick={() => setTab('code')}
            className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
              tab === 'code' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
            }`}
          >
            <i className="fa-solid fa-code text-[10px]"></i>
            <span>Código</span>
          </button>
        </div>
        {tab === 'code' && (
          <button
            type="button"
            onClick={() => setWrapLines(!wrapLines)}
            className="text-text-muted text-[11px] hover:text-white"
          >
            Quebra de linha: {wrapLines ? 'Ativada' : 'Desativada'}
          </button>
        )}
      </div>

      {tab === 'preview' && previewContent}
      {tab === 'code' && codeContent}
    </div>
  );
}

// ---------------------------------------------------------------------------
// Structured Document Viewer — .docx (blocos semânticos) e .pptx (deck de slides)
// ---------------------------------------------------------------------------

function DocxBlocksView({ blocks }: { readonly blocks: readonly DocxBlock[] }) {
  const blockKeys = createStableKeys(blocks, (block) => JSON.stringify(block));
  return (
    <article className="mx-auto w-full max-w-3xl space-y-1 pb-6">
      {blocks.map((block, i) => {
        const key = blockKeys[i];
        switch (block.type) {
          case 'title':
            return (
              <h1 key={key} className="pt-4 pb-3 text-2xl leading-tight font-black tracking-tight text-white">
                {block.text}
              </h1>
            );
          case 'heading': {
            const level = Math.min(Math.max(block.level ?? 1, 1), 4);
            const Heading = `h${level}` as 'h1' | 'h2' | 'h3' | 'h4';
            const cls = [
              'pt-5 pb-1.5 font-bold text-white',
              level === 1 && 'border-accent-indigo/40 border-l-2 pl-3 text-xl',
              level === 2 && 'border-white/15 border-l-2 pl-3 text-lg',
              level === 3 && 'pl-1 text-base',
              level === 4 && 'pl-1 text-sm text-indigo-200',
            ]
              .filter(Boolean)
              .join(' ');
            return (
              <Heading key={key} className={cls}>
                {block.text}
              </Heading>
            );
          }
          case 'item':
            return (
              <div key={key} className="flex items-start gap-2 py-0.5 pl-4 text-sm leading-6 text-neutral-200">
                <i className="fa-solid fa-caret-right text-accent-indigo-light mt-1 shrink-0 text-[10px]"></i>
                <span>{block.text}</span>
              </div>
            );
          case 'table': {
            const rows = block.rows ?? [];
            if (rows.length === 0) return null;
            const [head, ...body] = rows;
            if (!head) return null;
            const headKeys = createStableKeys(head, (cell) => cell);
            const bodyKeys = createStableKeys(body, (row) => JSON.stringify(row));
            return (
              <div key={key} className="my-3 overflow-x-auto rounded-lg border border-white/10">
                <table className="w-full border-collapse text-left text-xs">
                  <thead>
                    <tr className="bg-white/5">
                      {head.map((cell, ci) => (
                        <th
                          key={headKeys[ci]}
                          className="border-b border-white/10 px-3 py-2 font-semibold text-indigo-200"
                        >
                          {cell}
                        </th>
                      ))}
                    </tr>
                  </thead>
                  <tbody>
                    {body.map((row, ri) => {
                      const cellKeys = createStableKeys(row, (cell) => cell);
                      return (
                        <tr key={bodyKeys[ri]} className="odd:bg-white/2 hover:bg-white/5">
                          {row.map((cell, ci) => (
                            <td key={cellKeys[ci]} className="border-b border-white/5 px-3 py-1.5 text-neutral-300">
                              {cell}
                            </td>
                          ))}
                        </tr>
                      );
                    })}
                  </tbody>
                </table>
              </div>
            );
          }
          default:
            return (
              <p key={key} className="py-1 text-sm leading-7 text-neutral-200">
                {block.text}
              </p>
            );
        }
      })}
    </article>
  );
}

function PptxDeckView({ slides }: { readonly slides: readonly PptxSlide[] }) {
  const [index, setIndex] = useState(0);
  const total = slides.length;
  const safeIndex = Math.min(index, Math.max(total - 1, 0));
  const slide = slides[safeIndex];
  const slideKeys = createStableKeys(slides, (item) => `${item.title}\u0000${item.bullets.join('\u0000')}`);
  const bulletKeys = slide ? createStableKeys(slide.bullets, (bullet) => bullet) : [];

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
        e.preventDefault();
        setIndex((i) => Math.min(i + 1, total - 1));
      } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
        e.preventDefault();
        setIndex((i) => Math.max(i - 1, 0));
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [total]);

  if (!slide) return null;

  return (
    <div className="flex min-h-0 grow flex-col items-center justify-center gap-3">
      <div className="w-full max-w-3xl">
        <div className="relative aspect-video w-full overflow-hidden rounded-xl border border-white/10 bg-linear-to-br from-[#101a33] via-[#0d1424] to-[#0a0f1e] shadow-2xl">
          <div className="absolute inset-x-0 top-0 h-1 bg-linear-to-r from-indigo-500/70 via-sky-400/50 to-transparent"></div>
          <div className="flex h-full flex-col justify-center gap-4 p-8 md:p-12">
            {slide.title && (
              <h2 className="text-xl leading-snug font-black tracking-tight text-white md:text-3xl">{slide.title}</h2>
            )}
            {slide.bullets.length > 0 && (
              <ul className="space-y-2.5">
                {slide.bullets.map((bullet, i) => (
                  <li
                    key={bulletKeys[i]}
                    className="flex items-start gap-3 text-sm leading-6 text-indigo-100/90 md:text-base"
                  >
                    <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-sky-400"></span>
                    <span>{bullet}</span>
                  </li>
                ))}
              </ul>
            )}
            {!slide.title && slide.bullets.length === 0 && (
              <p className="text-text-muted text-sm italic">Slide vazio.</p>
            )}
          </div>
          <span className="text-text-muted/50 absolute right-4 bottom-3 font-mono text-[10px]">
            {safeIndex + 1}/{total}
          </span>
        </div>
      </div>

      <div className="flex items-center gap-3">
        <button
          type="button"
          onClick={() => setIndex((i) => Math.max(i - 1, 0))}
          disabled={safeIndex === 0}
          aria-label="Slide anterior"
          className="text-text-muted flex h-8 w-8 items-center justify-center rounded-lg border border-white/10 bg-white/5 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-30"
        >
          <i className="fa-solid fa-chevron-left text-[11px]"></i>
        </button>
        <div className="flex items-center gap-1">
          {slides.map((_, i) => (
            <button
              key={slideKeys[i]}
              type="button"
              onClick={() => setIndex(i)}
              aria-label={`Ir para slide ${i + 1}`}
              className={`h-1.5 rounded-full transition-all ${
                i === safeIndex ? 'w-5 bg-indigo-400' : 'w-1.5 bg-white/20 hover:bg-white/40'
              }`}
            />
          ))}
        </div>
        <button
          type="button"
          onClick={() => setIndex((i) => Math.min(i + 1, total - 1))}
          disabled={safeIndex >= total - 1}
          aria-label="Próximo slide"
          className="text-text-muted flex h-8 w-8 items-center justify-center rounded-lg border border-white/10 bg-white/5 transition-colors hover:bg-white/10 hover:text-white disabled:cursor-not-allowed disabled:opacity-30"
        >
          <i className="fa-solid fa-chevron-right text-[11px]"></i>
        </button>
        <span className="text-text-muted ml-1 font-mono text-[10px]">
          {safeIndex + 1} / {total}
        </span>
      </div>
    </div>
  );
}

function StructuredDocumentViewer({ structured }: { readonly structured: StructuredDocument }) {
  if (structured.kind === 'pptx') {
    const slides = structured.slides ?? [];
    if (slides.length === 0) {
      return <p className="text-text-muted p-4 text-xs italic">Apresentação sem slides detectados.</p>;
    }
    return <PptxDeckView slides={slides} />;
  }
  const blocks = structured.blocks ?? [];
  if (blocks.length === 0) {
    return <p className="text-text-muted p-4 text-xs italic">Documento sem conteúdo estruturado.</p>;
  }
  return (
    <div className="max-h-[68vh] grow overflow-y-auto pr-1">
      <DocxBlocksView blocks={blocks} />
    </div>
  );
}

interface SpreadsheetViewerProps {
  readonly headers: string[];
  readonly rows: unknown[][];
  readonly sheets?: string[];
  readonly activeSheet?: string | null;
  readonly onSelectSheet?: (sheet: string) => void;
  readonly gridSearch: string;
  readonly setGridSearch: (val: string) => void;
  readonly chartData: ChartDataPoint[] | null;
}

function SpreadsheetViewer({
  headers,
  rows,
  sheets,
  activeSheet,
  onSelectSheet,
  gridSearch,
  setGridSearch,
  chartData,
}: Readonly<SpreadsheetViewerProps>) {
  const [selectedSeriesKey, setSelectedSeriesKey] = useState<string>('');
  const numericSeriesKeys = useMemo(() => {
    const firstPoint = chartData?.[0];
    if (!firstPoint) return [];
    return Object.keys(firstPoint).filter((k) => k !== 'name');
  }, [chartData]);

  const activeChartSeries = useMemo(() => {
    if (!chartData || numericSeriesKeys.length === 0) return null;
    const key =
      selectedSeriesKey && numericSeriesKeys.includes(selectedSeriesKey) ? selectedSeriesKey : numericSeriesKeys[0];
    if (!key) return null;
    const vals = chartData.map((p) => Number(p[key] || 0));
    const max = Math.max(...vals, 1);
    const min = Math.min(...vals, 0);
    return { key, min, max };
  }, [chartData, numericSeriesKeys, selectedSeriesKey]);

  const filteredRows = useMemo(() => {
    const q = gridSearch.trim().toLowerCase();
    if (!q) return rows;
    return rows.filter((row: unknown[]) => row.some((val) => formatCellValue(val).toLowerCase().includes(q)));
  }, [rows, gridSearch]);

  return (
    <div className="flex min-h-0 grow flex-col space-y-4">
      {sheets && sheets.length > 1 && onSelectSheet && (
        <div className="flex flex-wrap items-center gap-1.5 rounded-lg border border-white/5 bg-black/30 p-1.5">
          <span className="text-text-muted px-2 text-[10px] font-semibold uppercase">Abas:</span>
          {sheets.map((sheet) => {
            const isActive = sheet === activeSheet;
            return (
              <button
                key={sheet}
                type="button"
                onClick={() => onSelectSheet(sheet)}
                className={`rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
                  isActive
                    ? 'bg-accent-emerald/20 border border-emerald-500/40 text-emerald-300'
                    : 'text-text-muted border border-transparent hover:bg-white/5 hover:text-white'
                }`}
              >
                {sheet}
              </button>
            );
          })}
        </div>
      )}

      <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-center">
        <div className="flex items-center space-x-2">
          <div className="rounded border border-emerald-500/20 bg-emerald-500/10 px-2.5 py-1 text-[10px] font-semibold text-emerald-400">
            Planilha tabular carregada
          </div>
          <span className="text-text-muted text-[11px]">
            {filteredRows.length === rows.length
              ? `${rows.length} linhas analisadas`
              : `${filteredRows.length} de ${rows.length} linhas`}
          </span>
        </div>
        <div className="relative w-full sm:w-64">
          <i className="fa-solid fa-magnifying-glass text-text-muted absolute top-2.5 left-2.5 text-[11px]"></i>
          <input
            type="text"
            placeholder="Filtrar dados da planilha..."
            value={gridSearch}
            onChange={(e) => setGridSearch(e.target.value)}
            className="focus:border-accent-emerald w-full rounded-lg border border-white/10 bg-black/40 py-1.5 pr-3 pl-8 text-xs text-white transition-colors focus:outline-none"
          />
        </div>
      </div>

      <div className="max-h-120 grow overflow-auto rounded-xl border border-white/5 bg-black/20">
        <table className="w-full border-collapse text-left text-xs">
          <thead>
            <tr className="sticky top-0 border-b border-white/10 bg-neutral-900/90 font-bold text-white backdrop-blur-md">
              {headers.map((h: string, idx: number) => (
                <th key={`col-${idx}-${h}`} className="p-3 whitespace-nowrap">
                  {h}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {filteredRows.map((row: unknown[], rIdx: number) => {
              const rowKey = `row-${rIdx}-${formatCellValue(row[0])}`;
              return (
                <tr key={rowKey} className="border-b border-white/5 transition-colors hover:bg-white/5">
                  {row.map((val: unknown, cIdx: number) => {
                    const colKey = `cell-${rIdx}-${cIdx}-${headers[cIdx] || cIdx}`;
                    return (
                      <td key={colKey} className="text-text-muted max-w-xs truncate p-3 tabular-nums">
                        {formatCellValue(val)}
                      </td>
                    );
                  })}
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>

      {chartData && activeChartSeries && (
        <div className="rounded-xl border border-white/5 bg-white/2 p-4">
          <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
            <h4 className="flex items-center space-x-2 text-xs font-bold tracking-wide text-white uppercase">
              <i className="fa-solid fa-chart-column text-accent-emerald-light"></i>
              <span>Tendência Tabular Interativa ({activeChartSeries.key})</span>
              <span className="text-text-muted font-mono text-[10px] font-normal lowercase">
                min {activeChartSeries.min.toLocaleString()} • max {activeChartSeries.max.toLocaleString()}
              </span>
            </h4>
            {numericSeriesKeys.length > 1 && (
              <div className="flex flex-wrap items-center gap-1">
                {numericSeriesKeys.slice(0, 6).map((seriesKey) => (
                  <button
                    key={seriesKey}
                    type="button"
                    onClick={() => setSelectedSeriesKey(seriesKey)}
                    className={`rounded px-2 py-0.5 text-[10px] transition-colors ${
                      activeChartSeries.key === seriesKey
                        ? 'border border-emerald-500/40 bg-emerald-500/20 text-emerald-300'
                        : 'text-text-muted border border-white/10 bg-black/30 hover:text-white'
                    }`}
                  >
                    {seriesKey}
                  </button>
                ))}
              </div>
            )}
          </div>
          <div className="text-text-muted flex h-32 items-end justify-between border-b border-l border-white/10 px-2 pt-2 font-mono text-[9px]">
            {chartData.map((pt) => {
              const val = Number(pt[activeChartSeries.key] || 0);
              const { min, max } = activeChartSeries;
              const pct = max === min ? 50 : ((val - min) / (max - min)) * 100;

              return (
                <div
                  key={`chart-pt-${pt.name}`}
                  className="group relative flex h-full grow flex-col items-center justify-end"
                >
                  <div
                    style={{ height: `${Math.max(6, Math.min(pct, 100))}%` }}
                    className="w-3 rounded-t bg-emerald-400/60 transition-all group-hover:bg-emerald-400"
                  ></div>
                  <div className="pointer-events-none absolute -top-8 z-50 rounded border border-white/10 bg-black px-1.5 py-0.5 text-[8px] whitespace-nowrap text-white opacity-0 transition-opacity group-hover:opacity-100">
                    {activeChartSeries.key}: {val}
                  </div>
                  <span className="mt-1 shrink-0 text-[8px]">{pt.name}</span>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
}

interface MediaOrArchiveViewerProps {
  readonly selectedFile: FileItem;
  readonly fileContent: FileContent | null;
  readonly rawUrl: string;
}

const AUDIO_EXTS = ['.mp3', '.wav', '.ogg', '.flac', '.m4a'] as const;

function MediaOrArchiveViewer({ selectedFile, fileContent, rawUrl }: Readonly<MediaOrArchiveViewerProps>) {
  const [imgLoadFailed, setImgLoadFailed] = useState(false);

  if (fileContent?.type === 'image' && fileContent.data) {
    const imgSrc = fileContent.data.base64
      ? `data:image/${fileContent.data.format?.toLowerCase() || 'png'};base64,${fileContent.data.base64}`
      : rawUrl;

    return (
      <div className="grid min-h-0 grow grid-cols-1 gap-6 md:grid-cols-12">
        <div className="flex max-h-120 items-center justify-center rounded-xl border border-white/5 bg-black/40 p-4 md:col-span-8">
          {!imgLoadFailed ? (
            <img
              src={imgSrc}
              alt={selectedFile.name}
              width={800}
              height={600}
              loading="lazy"
              decoding="async"
              onError={() => setImgLoadFailed(true)}
              className="max-h-110 max-w-full rounded border border-white/10 object-contain shadow-2xl"
            />
          ) : (
            <div className="text-text-muted p-8 text-center text-xs">
              <i className="fa-solid fa-eye-slash mb-2 text-2xl"></i>
              <p>Não foi possível pré-visualizar a imagem inline.</p>
              <a
                href={rawUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="bg-accent-indigo-surface mt-3 inline-block rounded-lg px-3 py-1.5 text-xs text-white"
              >
                Abrir Imagem Completa
              </a>
            </div>
          )}
        </div>
        <div className="space-y-4 md:col-span-4">
          <div className="rounded-xl border border-white/5 bg-white/5 p-4">
            <h4 className="mb-2 text-xs font-bold tracking-wide text-white uppercase">Dimensões</h4>
            <p className="text-base font-black text-white">{fileContent.data.size}</p>
            <p className="text-text-muted mt-0.5 text-[10px] uppercase">Formato: {fileContent.data.format}</p>
          </div>
          {fileContent.data.exif && Object.keys(fileContent.data.exif).length > 0 && (
            <div className="max-h-75 overflow-y-auto rounded-xl border border-white/5 bg-white/5 p-4">
              <h4 className="mb-2 text-xs font-bold tracking-wide text-white uppercase">Metadados EXIF</h4>
              <div className="space-y-1.5">
                {Object.entries(fileContent.data.exif).map(([k, v]) => (
                  <div key={k} className="flex flex-col border-b border-white/5 pb-1">
                    <span className="text-text-muted text-[9px] uppercase">{k}</span>
                    <span className="font-mono text-xs break-all text-white">{v}</span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    );
  }

  if (selectedFile.category === 'media') {
    const lowerName = selectedFile.name.toLowerCase();
    const isAudio = AUDIO_EXTS.some((ext) => lowerName.endsWith(ext));

    return (
      <div className="flex max-h-137.5 grow flex-col items-center space-y-4 overflow-y-auto rounded-xl border border-white/5 bg-black/40 p-4">
        {isAudio ? (
          <div className="flex w-full max-w-md flex-col items-center justify-center space-y-6 py-12">
            <div className="bg-accent-indigo/10 border-accent-indigo/30 relative flex h-24 w-24 animate-pulse items-center justify-center rounded-full border">
              <i className="fa-solid fa-music text-accent-indigo text-4xl"></i>
            </div>
            <audio controls src={rawUrl} className="w-full shadow-lg">
              <track kind="captions" />
            </audio>
            <div className="text-text-muted w-full text-center text-xs">
              <i className="fa-solid fa-circle-info text-accent-indigo mr-1"></i>
              {fileContent?.message || 'Streaming de áudio direto. Use os controles para reproduzir.'}
            </div>
          </div>
        ) : (
          <>
            <video controls src={rawUrl} className="max-h-96 w-full rounded-xl border border-white/10 shadow-2xl">
              <track kind="captions" />
            </video>
            <div className="text-text-muted w-full text-center text-xs">
              <i className="fa-solid fa-circle-info text-accent-indigo mr-1"></i>
              {fileContent?.message || 'Streaming de vídeo local direto.'}
            </div>
          </>
        )}
      </div>
    );
  }

  if (fileContent?.type === 'archive' && fileContent.files) {
    return (
      <div className="flex grow flex-col space-y-3">
        <div className="flex items-center space-x-2 self-start rounded-lg border border-amber-500/20 bg-amber-500/10 px-3 py-1.5 text-xs text-amber-300">
          <i className="fa-solid fa-file-zipper"></i>
          <span>Conteúdo do Arquivo Compactado ({fileContent.files.length} itens)</span>
        </div>
        <div className="max-h-120 grow overflow-auto rounded-xl border border-white/5 bg-black/20">
          <table className="w-full border-collapse text-left text-xs">
            <thead>
              <tr className="sticky top-0 border-b border-white/10 bg-neutral-900/90 font-bold text-white">
                <th className="p-3">Nome do Arquivo</th>
                <th className="p-3 text-right">Tamanho</th>
              </tr>
            </thead>
            <tbody>
              {fileContent.files.map((file) => (
                <tr
                  key={`archive-file-${file.name}-${file.size}`}
                  className="border-b border-white/5 transition-colors hover:bg-white/5"
                >
                  <td className="text-text-main p-3 font-mono">
                    <i
                      className={`fa-solid ${file.is_dir ? 'fa-folder text-accent-indigo-light' : 'fa-file-code text-text-muted'} mr-2`}
                    ></i>
                    {file.name}
                  </td>
                  <td className="text-text-muted p-3 text-right font-mono">
                    {file.is_dir ? '-' : formatFileSize(file.size)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    );
  }

  return null;
}

// ---------------------------------------------------------------------------
// Busca universal (Ctrl+F) — destaca matches no DOM renderizado do viewer
// ---------------------------------------------------------------------------

const FIND_SKIP_SELECTOR = 'script,style,noscript,iframe,.cm-editor,textarea,input,select,mark.vf-hit';

function clearViewerFindMarks(root: HTMLElement): void {
  root.querySelectorAll('mark.vf-hit').forEach((mark) => {
    const parent = mark.parentNode;
    if (!parent) return;
    while (mark.firstChild) parent.insertBefore(mark.firstChild, mark);
    mark.remove();
    parent.normalize();
  });
}

function applyViewerFindMarks(root: HTMLElement, query: string): HTMLElement[] {
  const q = query.trim();
  if (!q) return [];
  const lower = q.toLowerCase();
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
    acceptNode: (node) => {
      const el = node.parentElement;
      if (!el || el.closest(FIND_SKIP_SELECTOR)) return NodeFilter.FILTER_REJECT;
      const value = node.nodeValue;
      if (!value?.toLowerCase().includes(lower)) return NodeFilter.FILTER_REJECT;
      return NodeFilter.FILTER_ACCEPT;
    },
  });
  const textNodes: Text[] = [];
  while (walker.nextNode()) textNodes.push(walker.currentNode as Text);

  const marks: HTMLElement[] = [];
  for (const node of textNodes) {
    const text = node.nodeValue ?? '';
    const lowerText = text.toLowerCase();
    const parent = node.parentNode;
    if (!parent) continue;
    const frag = document.createDocumentFragment();
    let i = 0;
    while (i < text.length) {
      const idx = lowerText.indexOf(lower, i);
      if (idx === -1) {
        frag.appendChild(document.createTextNode(text.slice(i)));
        break;
      }
      if (idx > i) frag.appendChild(document.createTextNode(text.slice(i, idx)));
      const mark = document.createElement('mark');
      mark.className = 'vf-hit';
      mark.textContent = text.slice(idx, idx + q.length);
      frag.appendChild(mark);
      marks.push(mark);
      i = idx + q.length;
    }
    node.replaceWith(frag);
  }
  return marks;
}

interface ViewerContentPanelProps {
  readonly isEditing: boolean;
  readonly selectedFile: FileItem;
  readonly fileContent: FileContent | null;
  readonly rawUrl: string;
  readonly isPdfVisual: boolean;
  readonly isReader: boolean;
  readonly isMarkdown: boolean;
  readonly isJsonFile: boolean;
  readonly isHtmlFile: boolean;
  readonly isCodeOrText: boolean;
  readonly setPdfTab: (tab: PdfTabMode) => void;
  readonly docViewTab: 'structured' | 'text';
  readonly setDocViewTab: (tab: 'structured' | 'text') => void;
  readonly docSearch: string;
  readonly setDocSearch: (search: string) => void;
  readonly fontSize: ReaderFontSize;
  readonly setFontSize: (size: ReaderFontSize) => void;
  readonly mdTab: MarkdownTabMode;
  readonly wrapLines: boolean;
  readonly setWrapLines: (wrap: boolean) => void;
  readonly onNavigateRelativeLink: ((href: string) => void) | undefined;
  readonly onSelectSheet: ((sheet: string) => void) | undefined;
  readonly gridSearch: string;
  readonly setGridSearch: (search: string) => void;
  readonly chartData: ChartDataPoint[] | null;
  readonly editValue: string;
  readonly isDirty: boolean;
  readonly editEngine: 'simple' | 'advanced';
  readonly saving: boolean;
  readonly saveFeedback: { ok: boolean; msg: string } | null;
  readonly onEngineChange: (engine: 'simple' | 'advanced') => void;
  readonly onEditChange: (value: string) => void;
  readonly onSave: () => void;
  readonly onCancel: () => void;
}

function ReaderContent({
  selectedFile,
  fileContent,
  docViewTab,
  setDocViewTab,
  docSearch,
  setDocSearch,
  fontSize,
  setFontSize,
}: Pick<
  ViewerContentPanelProps,
  | 'selectedFile'
  | 'fileContent'
  | 'docViewTab'
  | 'setDocViewTab'
  | 'docSearch'
  | 'setDocSearch'
  | 'fontSize'
  | 'setFontSize'
>) {
  const structured = fileContent?.structured;
  if (!structured) {
    return (
      <EditorialReaderViewer
        category={selectedFile.category}
        words={fileContent?.words}
        content={fileContent?.content}
        docSearch={docSearch}
        setDocSearch={setDocSearch}
        fontSize={fontSize}
        setFontSize={setFontSize}
      />
    );
  }

  return (
    <div className="flex min-h-0 grow flex-col space-y-2">
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center rounded-lg border border-white/10 bg-black/30 p-0.5">
          <button
            type="button"
            onClick={() => setDocViewTab('structured')}
            className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
              docViewTab === 'structured' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
            }`}
          >
            <i className="fa-solid fa-file-lines text-[10px]"></i>
            <span>{structured.kind === 'pptx' ? 'Apresentação' : 'Documento'}</span>
          </button>
          <button
            type="button"
            onClick={() => setDocViewTab('text')}
            className={`flex items-center space-x-1.5 rounded-md px-2.5 py-1 text-xs font-medium transition-colors ${
              docViewTab === 'text' ? 'bg-accent-indigo-surface text-white' : 'text-text-muted hover:text-white'
            }`}
          >
            <i className="fa-solid fa-book-open text-[10px]"></i>
            <span>Texto</span>
          </button>
        </div>
        <span className="text-text-muted/60 text-[10px] uppercase">{fileContent.format ?? structured.kind}</span>
      </div>
      {docViewTab === 'structured' ? (
        <StructuredDocumentViewer structured={structured} />
      ) : (
        <EditorialReaderViewer
          category={selectedFile.category}
          words={fileContent.words}
          content={fileContent.content}
          docSearch={docSearch}
          setDocSearch={setDocSearch}
          fontSize={fontSize}
          setFontSize={setFontSize}
        />
      )}
    </div>
  );
}

function ReadOnlyViewerPanels(props: ViewerContentPanelProps) {
  const {
    selectedFile,
    fileContent,
    rawUrl,
    isPdfVisual,
    isReader,
    isMarkdown,
    isJsonFile,
    isHtmlFile,
    isCodeOrText,
    setPdfTab,
    docViewTab,
    setDocViewTab,
    docSearch,
    setDocSearch,
    fontSize,
    setFontSize,
    mdTab,
    wrapLines,
    setWrapLines,
    onNavigateRelativeLink,
    onSelectSheet,
    gridSearch,
    setGridSearch,
    chartData,
  } = props;
  return (
    <>
      {isPdfVisual && <PdfVisualViewer rawUrl={rawUrl} fileName={selectedFile.name} setPdfTab={setPdfTab} />}
      {isReader && (
        <ReaderContent
          selectedFile={selectedFile}
          fileContent={fileContent}
          docViewTab={docViewTab}
          setDocViewTab={setDocViewTab}
          docSearch={docSearch}
          setDocSearch={setDocSearch}
          fontSize={fontSize}
          setFontSize={setFontSize}
        />
      )}
      {isMarkdown && (
        <MarkdownViewer
          content={fileContent?.content}
          mdTab={mdTab}
          wrapLines={wrapLines}
          setWrapLines={setWrapLines}
          {...(onNavigateRelativeLink ? { onNavigateRelativeLink } : {})}
        />
      )}
      {isJsonFile && <JsonTreeViewer content={fileContent?.content} />}
      {isHtmlFile && (
        <HtmlDocumentViewer
          content={fileContent?.content}
          filename={selectedFile.name}
          wrapLines={wrapLines}
          setWrapLines={setWrapLines}
        />
      )}
      {isCodeOrText && !isJsonFile && !isHtmlFile && (
        <CodeTextViewer
          content={fileContent?.content}
          filename={selectedFile.name}
          wrapLines={wrapLines}
          setWrapLines={setWrapLines}
        />
      )}
      {fileContent?.type === 'spreadsheet' && fileContent.data && (
        <SpreadsheetViewer
          headers={fileContent.data.headers}
          rows={fileContent.data.rows}
          {...(fileContent.data.sheets !== undefined ? { sheets: fileContent.data.sheets } : {})}
          {...(fileContent.data.active_sheet !== undefined ? { activeSheet: fileContent.data.active_sheet } : {})}
          {...(onSelectSheet ? { onSelectSheet } : {})}
          gridSearch={gridSearch}
          setGridSearch={setGridSearch}
          chartData={chartData}
        />
      )}
      <MediaOrArchiveViewer selectedFile={selectedFile} fileContent={fileContent} rawUrl={rawUrl} />
    </>
  );
}

function ViewerContentPanel(props: ViewerContentPanelProps) {
  if (props.isEditing) {
    return (
      <FileEditorPanel
        filename={props.selectedFile.name}
        value={props.editValue}
        dirty={props.isDirty}
        engine={props.editEngine}
        saving={props.saving}
        feedback={props.saveFeedback}
        onEngineChange={props.onEngineChange}
        onChange={props.onEditChange}
        onSave={props.onSave}
        onCancel={props.onCancel}
      />
    );
  }
  return <ReadOnlyViewerPanels {...props} />;
}

interface ViewerFindBarProps {
  readonly findInputRef: React.RefObject<HTMLInputElement | null>;
  readonly findQuery: string;
  readonly setFindQuery: (q: string) => void;
  readonly findIdx: number;
  readonly findTotal: number;
  readonly onStep: (dir: 1 | -1) => void;
  readonly onClose: () => void;
}

function ViewerFindBar({
  findInputRef,
  findQuery,
  setFindQuery,
  findIdx,
  findTotal,
  onStep,
  onClose,
}: Readonly<ViewerFindBarProps>) {
  return (
    <div className="flex items-center gap-1.5 self-end rounded-lg border border-white/10 bg-black/60 px-2 py-1 backdrop-blur">
      <i className="fa-solid fa-magnifying-glass text-text-muted text-[10px]"></i>
      <input
        ref={findInputRef}
        type="text"
        value={findQuery}
        onChange={(e) => setFindQuery(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === 'Enter') {
            e.preventDefault();
            onStep(e.shiftKey ? -1 : 1);
          } else if (e.key === 'Escape') {
            e.preventDefault();
            onClose();
          }
        }}
        placeholder="Buscar no documento…"
        aria-label="Buscar no documento"
        className="placeholder:text-text-muted/60 w-48 bg-transparent text-xs text-white focus:outline-none"
      />
      <span className="text-text-muted min-w-10 text-right font-mono text-[10px] tabular-nums">
        {findTotal > 0 ? `${findIdx + 1}/${findTotal}` : '0/0'}
      </span>
      <button
        type="button"
        onClick={() => onStep(-1)}
        aria-label="Resultado anterior"
        className="text-text-muted rounded px-1.5 py-0.5 transition-colors hover:bg-white/10 hover:text-white"
      >
        <i className="fa-solid fa-chevron-up text-[9px]"></i>
      </button>
      <button
        type="button"
        onClick={() => onStep(1)}
        aria-label="Próximo resultado"
        className="text-text-muted rounded px-1.5 py-0.5 transition-colors hover:bg-white/10 hover:text-white"
      >
        <i className="fa-solid fa-chevron-down text-[9px]"></i>
      </button>
      <button
        type="button"
        onClick={onClose}
        aria-label="Fechar busca"
        className="text-text-muted rounded px-1.5 py-0.5 transition-colors hover:bg-white/10 hover:text-white"
      >
        <i className="fa-solid fa-xmark text-[10px]"></i>
      </button>
    </div>
  );
}

const DOC_EXTS = new Set(['.docx', '.odt', '.doc', '.rtf']);
const JSON_EXTS = new Set(['.json', '.json5']);
const HTML_EXTS = new Set(['.html', '.htm']);
const DELIMITED_EXTS = new Set(['.csv', '.tsv']);

type SaveContentHandler = ((content: string) => Promise<{ ok: boolean; error?: string }>) | undefined;

function isTextOrDelimitedEditable(
  fileExt: string,
  fileContent: FileContent | null,
  onSaveContent: SaveContentHandler
): { isDelimitedEditable: boolean; isEditable: boolean } {
  const isDelimitedEditable = DELIMITED_EXTS.has(fileExt) && fileContent?.type === 'spreadsheet';
  const isText = fileContent?.type === 'text' && typeof fileContent.content === 'string';
  const isEditable = (isText || isDelimitedEditable) && !NON_EDITABLE_EXTS.has(fileExt) && typeof onSaveContent === 'function';
  return { isDelimitedEditable, isEditable };
}

function computeViewerFileFlags(
  selectedFile: FileItem,
  fileContent: FileContent | null,
  pdfTab: PdfTabMode,
  customRawUrl: string | undefined,
  onSaveContent: SaveContentHandler
) {
  const rawUrl = customRawUrl || `/api/vitoi/files/view?path=${encodeURIComponent(selectedFile.path)}&raw=true`;
  const downloadUrl = `${rawUrl}${rawUrl.includes('?') ? '&' : '?'}download=true`;
  const lowerName = selectedFile.name.toLowerCase();
  const isMarkdown = lowerName.endsWith('.md') || lowerName.endsWith('.mdx');
  const fileExtLower = getFileExtension(selectedFile.name);
  const { isDelimitedEditable, isEditable } = isTextOrDelimitedEditable(fileExtLower, fileContent, onSaveContent);
  const isDoc = DOC_EXTS.has(fileExtLower);
  const isPdfVisual = selectedFile.category === 'pdf' && pdfTab === 'visual';
  const isPdfText = selectedFile.category === 'pdf' && pdfTab === 'text';
  const isNonPdfDocument = fileContent?.type === 'document' && selectedFile.category !== 'pdf';
  const isReader = isPdfText || isNonPdfDocument;
  const isTextContent = fileContent?.type === 'text';
  const isCodeOrText = !isMarkdown && !isDoc && selectedFile.category !== 'pdf' && isTextContent;
  const isJsonFile = isTextContent && JSON_EXTS.has(fileExtLower);
  const isHtmlFile = isTextContent && HTML_EXTS.has(fileExtLower);
  return {
    rawUrl,
    downloadUrl,
    isMarkdown,
    isDelimitedEditable,
    isEditable,
    isDoc,
    isPdfVisual,
    isReader,
    isCodeOrText,
    isJsonFile,
    isHtmlFile,
  };
}

function isShortcutKey(e: KeyboardEvent, key: string): boolean {
  return (e.ctrlKey || e.metaKey) && e.key.toLowerCase() === key;
}

function useViewerFind(
  viewerRootRef: React.RefObject<HTMLDivElement | null>,
  isEditing: boolean,
  resetPath: string
) {
  const [findOpen, setFindOpen] = useState(false);
  const [findQuery, setFindQuery] = useState('');
  const [findTotal, setFindTotal] = useState(0);
  const [findIdx, setFindIdx] = useState(0);
  const findInputRef = useRef<HTMLInputElement | null>(null);
  const findMarksRef = useRef<HTMLElement[]>([]);

  useEffect(() => {
    setFindOpen(false);
    setFindQuery('');
    setFindTotal(0);
    setFindIdx(0);
  }, [resetPath]);

  useEffect(() => {
    const onKeyDown = (e: KeyboardEvent) => {
      if (isShortcutKey(e, 'f') && !isEditing) {
        e.preventDefault();
        setFindOpen(true);
        findInputRef.current?.focus();
        findInputRef.current?.select();
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
  }, [isEditing]);

  useEffect(() => {
    const root = viewerRootRef.current;
    if (!root) return;
    clearViewerFindMarks(root);
    findMarksRef.current = [];
    if (!findOpen || !findQuery.trim()) {
      setFindTotal(0);
      setFindIdx(0);
      return;
    }
    const marks = applyViewerFindMarks(root, findQuery);
    findMarksRef.current = marks;
    setFindTotal(marks.length);
    setFindIdx(0);
    marks[0]?.classList.add('vf-current');
    marks[0]?.scrollIntoView({ block: 'center' });
  }, [findQuery, findOpen, viewerRootRef]);

  useEffect(() => {
    if (findOpen) {
      findInputRef.current?.focus();
      findInputRef.current?.select();
    }
  }, [findOpen]);

  const gotoFindMatch = (dir: 1 | -1) => {
    const marks = findMarksRef.current;
    if (!marks.length) return;
    marks[findIdx]?.classList.remove('vf-current');
    const next = (findIdx + dir + marks.length) % marks.length;
    setFindIdx(next);
    marks[next]?.classList.add('vf-current');
    marks[next]?.scrollIntoView({ block: 'center', behavior: 'smooth' });
  };

  const closeFind = () => {
    const root = viewerRootRef.current;
    if (root) clearViewerFindMarks(root);
    findMarksRef.current = [];
    setFindOpen(false);
    setFindQuery('');
    setFindTotal(0);
    setFindIdx(0);
  };

  return { findOpen, findQuery, setFindQuery, findTotal, findIdx, findInputRef, gotoFindMatch, closeFind };
}

function useViewerEditing(
  selectedFilePath: string,
  isDelimitedEditable: boolean,
  rawUrl: string,
  fileContent: FileContent | null,
  onSaveContent: SaveContentHandler
) {
  const [isEditing, setIsEditing] = useState(false);
  const [editEngine, setEditEngine] = useState<'simple' | 'advanced'>('advanced');
  const [editValue, setEditValue] = useState('');
  const [editOriginal, setEditOriginal] = useState('');
  const [saving, setSaving] = useState(false);
  const [saveFeedback, setSaveFeedback] = useState<{ ok: boolean; msg: string } | null>(null);
  const isDirty = isEditing && editValue !== editOriginal;

  useEffect(() => {
    setIsEditing(false);
    setEditValue('');
    setEditOriginal('');
    setSaveFeedback(null);
    setSaving(false);
  }, [selectedFilePath]);

  const handleSaveEdit = async () => {
    if (!onSaveContent || saving || !isDirty) return;
    setSaving(true);
    setSaveFeedback(null);
    try {
      const result = await onSaveContent(editValue);
      if (result.ok) {
        setIsEditing(false);
        setEditValue('');
      } else {
        setSaveFeedback({ ok: false, msg: result.error ?? 'Falha ao salvar.' });
      }
    } catch {
      setSaveFeedback({ ok: false, msg: 'Falha de conexão ao salvar.' });
    } finally {
      setSaving(false);
    }
  };

  useEffect(() => {
    if (!isEditing) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (isShortcutKey(e, 's')) {
        e.preventDefault();
        void handleSaveEdit();
      }
    };
    window.addEventListener('keydown', onKeyDown);
    return () => window.removeEventListener('keydown', onKeyDown);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [isEditing, editValue, saving]);

  const startEditing = () => {
    setSaveFeedback(null);
    if (isDelimitedEditable) {
      setIsEditing(true);
      setEditValue('');
      setEditOriginal('');
      void (async () => {
        try {
          const res = await fetch(rawUrl);
          if (!res.ok) throw new Error(`HTTP ${res.status}`);
          const text = await res.text();
          setEditValue(text);
          setEditOriginal(text);
        } catch {
          setSaveFeedback({ ok: false, msg: 'Falha ao carregar o conteúdo bruto do arquivo.' });
        }
      })();
      return;
    }
    const initial = fileContent?.content ?? '';
    setEditValue(initial);
    setEditOriginal(initial);
    setIsEditing(true);
  };

  const cancelEditing = () => {
    setIsEditing(false);
    setEditValue('');
    setEditOriginal('');
    setSaveFeedback(null);
  };

  return {
    isEditing,
    editEngine,
    setEditEngine,
    editValue,
    setEditValue,
    isDirty,
    saving,
    saveFeedback,
    startEditing,
    cancelEditing,
    handleSaveEdit,
  };
}

export function UniversalDocumentViewer({
  selectedFile,
  fileContent,
  loadingContent,
  rawUrl: customRawUrl,
  onClose,
  onNavigateRelativeLink,
  onSelectSheet,
  onSaveContent,
}: Readonly<UniversalDocumentViewerProps>) {
  const [pdfTab, setPdfTab] = useState<PdfTabMode>('visual');
  const [mdTab, setMdTab] = useState<MarkdownTabMode>('formatted');
  const [gridSearch, setGridSearch] = useState('');
  const [copied, setCopied] = useState(false);
  const [wrapLines, setWrapLines] = useState(true);
  const [fontSize, setFontSize] = useState<ReaderFontSize>('sm');
  const [docSearch, setDocSearch] = useState('');
  const [docViewTab, setDocViewTab] = useState<'structured' | 'text'>('structured');
  const copyTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const viewerRootRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    return () => {
      if (copyTimerRef.current) clearTimeout(copyTimerRef.current);
    };
  }, []);

  useEffect(() => {
    setDocViewTab('structured');
  }, [selectedFile.path]);

  const flags = computeViewerFileFlags(selectedFile, fileContent, pdfTab, customRawUrl, onSaveContent);
  const editor = useViewerEditing(
    selectedFile.path,
    flags.isDelimitedEditable,
    flags.rawUrl,
    fileContent,
    onSaveContent
  );
  const find = useViewerFind(viewerRootRef, editor.isEditing, selectedFile.path);

  const fileExt = useMemo(() => {
    const parts = selectedFile.name.split('.');
    return parts.length > 1 ? parts.pop()?.toUpperCase() || 'ARQUIVO' : 'ARQUIVO';
  }, [selectedFile.name]);

  const copyToClipboard = async (text: string) => {
    try {
      await navigator.clipboard.writeText(text);
      setCopied(true);
      if (copyTimerRef.current) clearTimeout(copyTimerRef.current);
      copyTimerRef.current = setTimeout(() => setCopied(false), 2000);
    } catch {
      // Ignora falha de clipboard silenciosamente
    }
  };

  const chartData = useMemo<ChartDataPoint[] | null>(() => computeCsvChartData(fileContent), [fileContent]);

  if (loadingContent && !flags.isPdfVisual) {
    return <ViewerLoadingState fileName={selectedFile.name} />;
  }

  if (fileContent?.error) {
    return (
      <ViewerErrorState
        error={fileContent.error}
        rawUrl={flags.rawUrl}
        downloadUrl={flags.downloadUrl}
        fileName={selectedFile.name}
      />
    );
  }

  return (
    <div ref={viewerRootRef} className="relative flex min-h-0 grow flex-col space-y-3">
      <ViewerHeaderToolbar
        fileExt={fileExt}
        selectedFile={selectedFile}
        pdfTab={pdfTab}
        setPdfTab={setPdfTab}
        isMarkdown={flags.isMarkdown}
        mdTab={mdTab}
        setMdTab={setMdTab}
        fileContent={fileContent}
        copied={copied}
        copyToClipboard={copyToClipboard}
        rawUrl={flags.rawUrl}
        downloadUrl={flags.downloadUrl}
        onClose={onClose}
        {...(flags.isEditable && !editor.isEditing ? { onStartEdit: editor.startEditing } : {})}
      />

      {find.findOpen && !editor.isEditing && (
        <ViewerFindBar
          findInputRef={find.findInputRef}
          findQuery={find.findQuery}
          setFindQuery={find.setFindQuery}
          findIdx={find.findIdx}
          findTotal={find.findTotal}
          onStep={find.gotoFindMatch}
          onClose={find.closeFind}
        />
      )}

      <ViewerContentPanel
        isEditing={editor.isEditing}
        selectedFile={selectedFile}
        fileContent={fileContent}
        rawUrl={flags.rawUrl}
        isPdfVisual={flags.isPdfVisual}
        isReader={flags.isReader}
        isMarkdown={flags.isMarkdown}
        isJsonFile={flags.isJsonFile}
        isHtmlFile={flags.isHtmlFile}
        isCodeOrText={flags.isCodeOrText}
        setPdfTab={setPdfTab}
        docViewTab={docViewTab}
        setDocViewTab={setDocViewTab}
        docSearch={docSearch}
        setDocSearch={setDocSearch}
        fontSize={fontSize}
        setFontSize={setFontSize}
        mdTab={mdTab}
        wrapLines={wrapLines}
        setWrapLines={setWrapLines}
        onNavigateRelativeLink={onNavigateRelativeLink}
        onSelectSheet={onSelectSheet}
        gridSearch={gridSearch}
        setGridSearch={setGridSearch}
        chartData={chartData}
        editValue={editor.editValue}
        isDirty={editor.isDirty}
        editEngine={editor.editEngine}
        saving={editor.saving}
        saveFeedback={editor.saveFeedback}
        onEngineChange={editor.setEditEngine}
        onEditChange={editor.setEditValue}
        onSave={() => void editor.handleSaveEdit()}
        onCancel={editor.cancelEditing}
      />
    </div>
  );
}
