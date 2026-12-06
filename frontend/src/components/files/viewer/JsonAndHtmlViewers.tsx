'use client';

import dynamic from 'next/dynamic';
import { useMemo, useState } from 'react';

const CodeMirrorPane = dynamic(() => import('../CodeMirrorPane'), { ssr: false });

interface CodeTextViewerProps {
  readonly content: string | undefined;
  readonly filename: string;
  readonly wrapLines: boolean;
  readonly setWrapLines: (w: boolean) => void;
}

export function CodeTextViewer({ content, filename, wrapLines, setWrapLines }: Readonly<CodeTextViewerProps>) {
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

type JsonValue = string | number | boolean | null | JsonValue[] | { [key: string]: JsonValue };
type ParsedJson = { ok: true; value: JsonValue } | { ok: false; error: string };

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

export function JsonTreeViewer({ content }: { readonly content: string | undefined }) {
  const [view, setView] = useState<'tree' | 'source'>('tree');
  const [openDepth, setOpenDepth] = useState(2);

  const parsed = useMemo<ParsedJson>(() => {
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

export function HtmlDocumentViewer({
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
