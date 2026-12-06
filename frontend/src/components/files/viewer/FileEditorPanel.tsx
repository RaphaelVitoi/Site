'use client';

import { useMemo, useRef } from 'react';
import CodeMirrorPaneClient, { type CodeMirrorPaneHandle } from '../CodeMirrorPane';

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
  { id: 'h1', label: 'H1', title: 'Título 1', apply: (api) => prefixLine(api, '# ') },
  { id: 'h2', label: 'H2', title: 'Título 2', apply: (api) => prefixLine(api, '## ') },
  { id: 'h3', label: 'H3', title: 'Título 3', apply: (api) => prefixLine(api, '### ') },
  { id: 'bold', icon: 'fa-bold', title: 'Negrito', apply: (api) => wrapSelection(api, '**', '**') },
  { id: 'italic', icon: 'fa-italic', title: 'Itálico', apply: (api) => wrapSelection(api, '*', '*') },
  { id: 'strike', icon: 'fa-strikethrough', title: 'Tachado', apply: (api) => wrapSelection(api, '~~', '~~') },
  { id: 'code', icon: 'fa-code', title: 'Código inline', apply: (api) => wrapSelection(api, '`', '`', 'código') },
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
  { id: 'ul', icon: 'fa-list-ul', title: 'Lista', apply: (api) => prefixLine(api, '- ') },
  { id: 'ol', icon: 'fa-list-ol', title: 'Lista numerada', apply: (api) => prefixLine(api, '1. ') },
  { id: 'quote', icon: 'fa-quote-left', title: 'Citação', apply: (api) => prefixLine(api, '> ') },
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
          {action.label ? <span className="font-bold">{action.label}</span> : <i className={`fa-solid ${action.icon}`}></i>}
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

export function FileEditorPanel({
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
