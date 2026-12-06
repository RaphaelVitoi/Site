'use client';

import { useEffect, useRef, useState } from 'react';
import {
  formatFileSize,
  isShortcutKey,
  type FileContent,
  type FileItem,
  type MarkdownTabMode,
  type PdfTabMode,
  type SaveContentHandler,
} from './types';

export function ViewerLoadingState({ fileName }: Readonly<{ readonly fileName: string }>) {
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

export function ViewerErrorState({
  error,
  rawUrl,
  downloadUrl,
  fileName,
}: Readonly<{
  readonly error: string;
  readonly rawUrl: string;
  readonly downloadUrl: string;
  readonly fileName: string;
}>) {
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

export function ViewerHeaderToolbar({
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
                pdfTab === 'visual' ? 'bg-accent-indigo-surface text-white shadow-sm' : 'text-text-muted hover:text-white'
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
                mdTab === 'formatted' ? 'bg-accent-indigo-surface text-white shadow-sm' : 'text-text-muted hover:text-white'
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

export function ViewerFindBar({
  findInputRef,
  findQuery,
  setFindQuery,
  findIdx,
  findTotal,
  onStep,
  onClose,
}: Readonly<{
  readonly findInputRef: React.RefObject<HTMLInputElement | null>;
  readonly findQuery: string;
  readonly setFindQuery: (q: string) => void;
  readonly findIdx: number;
  readonly findTotal: number;
  readonly onStep: (dir: 1 | -1) => void;
  readonly onClose: () => void;
}>) {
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

export function useViewerFind(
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

export function useViewerEditing(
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
