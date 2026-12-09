'use client';

import { useMemo, useState } from 'react';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import { FONT_SIZE_TEXT_CLASS, renderHighlightedText, type MarkdownTabMode, type ReaderFontSize } from './types';

interface EditorialReaderViewerProps {
  readonly category: string;
  readonly words: number | undefined;
  readonly content: string | undefined;
  readonly docSearch: string;
  readonly setDocSearch: (val: string) => void;
  readonly fontSize: ReaderFontSize;
  readonly setFontSize: (size: ReaderFontSize) => void;
}

export function EditorialReaderViewer({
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

interface MarkdownViewerProps {
  readonly content: string | undefined;
  readonly mdTab: MarkdownTabMode;
  readonly wrapLines: boolean;
  readonly setWrapLines: (w: boolean) => void;
  readonly onNavigateRelativeLink?: (href: string) => void;
}

export function MarkdownViewer({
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

  const markdownLinkProps = onNavigateRelativeLink ? { onRelativeLinkClick: onNavigateRelativeLink } : {};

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
            <SotaMarkdown content={body} {...markdownLinkProps} />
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
