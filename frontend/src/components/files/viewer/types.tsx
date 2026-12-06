import type { ReactNode } from 'react';

export type FileCategory = 'text' | 'archive' | 'image' | 'media' | 'spreadsheet' | 'pdf';
export type FileContentType = 'text' | 'document' | 'spreadsheet' | 'image' | 'archive' | 'media';
export type ReaderFontSize = 'sm' | 'base' | 'lg';
export type PdfTabMode = 'visual' | 'text';
export type MarkdownTabMode = 'formatted' | 'raw';
export type SaveContentHandler = ((content: string) => Promise<{ ok: boolean; error?: string }>) | undefined;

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

export const FONT_SIZE_TEXT_CLASS: Record<ReaderFontSize, string> = {
  sm: 'text-xs',
  base: 'text-sm',
  lg: 'text-base',
};

const MAX_HIGHLIGHT_MATCHES = 400;

/// Extensoes que o backend recusa sobrescrever como texto (espelho de
/// `_WRITE_BLOCKED_EXTS` em api/v1/handlers_files.py — manter em sincronia).
export const NON_EDITABLE_EXTS = new Set([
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

const DOC_EXTS = new Set(['.docx', '.odt', '.doc', '.rtf']);
const JSON_EXTS = new Set(['.json', '.json5']);
const HTML_EXTS = new Set(['.html', '.htm']);
const DELIMITED_EXTS = new Set(['.csv', '.tsv']);

export function formatFileSize(bytes: number): string {
  if (!Number.isFinite(bytes) || bytes <= 0) return '0 B';
  const k = 1024;
  const sizes = ['B', 'KB', 'MB', 'GB', 'TB'];
  const i = Math.min(Math.floor(Math.log(bytes) / Math.log(k)), sizes.length - 1);
  return `${Number.parseFloat((bytes / Math.pow(k, i)).toFixed(1))} ${sizes[i]}`;
}

export function formatCellValue(val: unknown): string {
  if (val === null || val === undefined) return '';
  if (typeof val === 'string') return val;
  if (typeof val === 'number' || typeof val === 'boolean' || typeof val === 'bigint' || typeof val === 'symbol') {
    return val.toString();
  }
  return JSON.stringify(val);
}

export function getFileExtension(name: string): string {
  const idx = name.lastIndexOf('.');
  return idx > 0 ? name.slice(idx).toLowerCase() : '';
}

export function renderHighlightedText(content: string | undefined, search: string, emptyFallback: string): ReactNode {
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

export function computeCsvChartData(fileContent: FileContent | null): ChartDataPoint[] | null {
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

export function createStableKeys<T>(items: readonly T[], identity: (item: T) => string): string[] {
  const occurrences = new Map<string, number>();
  return items.map((item) => {
    const value = identity(item);
    const occurrence = occurrences.get(value) ?? 0;
    occurrences.set(value, occurrence + 1);
    return `${value}:${occurrence}`;
  });
}

export function isTextOrDelimitedEditable(
  fileExt: string,
  fileContent: FileContent | null,
  onSaveContent: SaveContentHandler
): { isDelimitedEditable: boolean; isEditable: boolean } {
  const isDelimitedEditable = DELIMITED_EXTS.has(fileExt) && fileContent?.type === 'spreadsheet';
  const isText = fileContent?.type === 'text' && typeof fileContent.content === 'string';
  const isEditable = (isText || isDelimitedEditable) && !NON_EDITABLE_EXTS.has(fileExt) && typeof onSaveContent === 'function';
  return { isDelimitedEditable, isEditable };
}

export function computeViewerFileFlags(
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

export function isShortcutKey(e: KeyboardEvent, key: string): boolean {
  return (e.ctrlKey || e.metaKey) && e.key.toLowerCase() === key;
}
