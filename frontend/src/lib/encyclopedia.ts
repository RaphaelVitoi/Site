import { existsSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { ENCYCLOPEDIA_CATALOG, getEncyclopediaEntry, type EncyclopediaEntry } from '@/lib/encyclopedia-catalog';
import { createHeadingSlugger } from '@/lib/heading-slugger';

export interface TocHeading {
  readonly level: number;
  readonly text: string;
  readonly slug: string;
}

export interface LoadedEncyclopediaDocument {
  readonly entry: EncyclopediaEntry;
  readonly content: string;
  readonly toc: readonly TocHeading[];
  readonly wordCount: number;
  readonly readingMinutes: number;
  readonly prev: EncyclopediaEntry | null;
  readonly next: EncyclopediaEntry | null;
}

function resolveRepoRoot(): string {
  const cwd = process.cwd();
  if (existsSync(resolve(cwd, 'docs/research/pmev'))) {
    return cwd;
  }
  return resolve(cwd, '..');
}

function cleanHeadingText(rawHeading: string): string {
  return rawHeading
    .replaceAll(/\[([^[\]]*)\]\([^()]*\)/g, '$1')
    .replaceAll(/[`*_~]/g, '')
    .trim();
}

export function normalizeEncyclopediaMarkdown(raw: string): string {
  // 1. Strip YAML frontmatter
  let body = raw.replace(/^---\r?\n[\s\S]*?\r?\n---\r?\n?/, '');

  // 2. Strip duplicate top-level "# Title" when ContentPageHeader renders the page H1
  const firstNewline = body.indexOf('\n');
  const firstLine = firstNewline === -1 ? body : body.slice(0, firstNewline);
  if (/^[ \t]*#[ \t]+\S/.test(firstLine)) {
    body = firstNewline === -1 ? '' : body.slice(firstNewline + 1).replace(/^[\r\n]+/, '');
  }

  // 3. Escape malformed KaTeX delimiters & unescaped text-mode underscores / stripped stars
  body = body
    .replaceAll(String.raw`\left{`, String.raw`\left\{`)
    .replaceAll(String.raw`\right}`, String.raw`\right\}`)
    .replaceAll(/([EV])\^(?=[(\s_$]|$)/g, '$1^*')
    .replaceAll(/\\text\{([^}]+)\}/g, (_match, inner: string) => {
      const escaped = inner.replaceAll(/(?<!\\)_/g, String.raw`\_`);
      return String.raw`\text{${escaped}}`;
    });

  // 4. Split inline "VOLUME I: ... 1.1 Da ..." style prose paragraphs into clean markdown headings
  body = body
    .split('\n')
    .map((line) => {
      const m = /^(VOLUME\s+[IVX]+:\s+)/.exec(line);
      const idx = m ? line.indexOf(' 1.1 ', m[0].length) : -1;
      return idx > 0 ? `\n## ${line.slice(0, idx)}\n\n${line.slice(idx).trimStart()}` : line;
    })
    .join('\n');

  // 5. Promote standalone section dividers & plain uppercase headers
  const lines = body.replaceAll('\r\n', '\n').split('\n');
  const out: string[] = [];

  for (const line of lines) {
    const trimmed = line.trim();

    if (/^_{5,}$/.test(trimmed)) {
      out.push('---');
      continue;
    }

    if (/^(?:SEÇÃO|VOLUME)\s+[IVX]+:\s*.{3,110}$/.test(trimmed)) {
      out.push(`## ${trimmed}`);
      continue;
    }

    if (/^\d+\.\d+\s+[A-ZÁÉÍÓÚÂÊÔÃÕÇ][^\r\n]{3,95}$/.test(trimmed) && !trimmed.endsWith('.')) {
      out.push(`### ${trimmed}`);
      continue;
    }

    out.push(line);
  }

  return out.join('\n').trim();
}

export function extractMarkdownToc(markdown: string): TocHeading[] {
  const toc: TocHeading[] = [];
  const nextSlug = createHeadingSlugger();
  const headingRegex = /^(#{2,3})[ \t]+(\S[^\r\n]*)$/gm;

  let match = headingRegex.exec(markdown);
  while (match !== null) {
    const marker = match[1];
    const rawHeading = match[2];
    if (marker && rawHeading) {
      const text = cleanHeadingText(rawHeading);
      if (text) {
        toc.push({
          level: marker.length,
          text,
          slug: nextSlug(text),
        });
      }
    }
    match = headingRegex.exec(markdown);
  }

  return toc;
}

export function loadEncyclopediaDocument(slug: string): LoadedEncyclopediaDocument | null {
  const entry = getEncyclopediaEntry(slug);
  if (!entry) return null;

  const repoRoot = resolveRepoRoot();
  const fullPath = resolve(/*turbopackIgnore: true*/ repoRoot, entry.sourceRelPath);
  if (!existsSync(/*turbopackIgnore: true*/ fullPath)) return null;

  const raw = readFileSync(/*turbopackIgnore: true*/ fullPath, 'utf8');
  const content = normalizeEncyclopediaMarkdown(raw);
  const toc = extractMarkdownToc(content);
  const wordCount = content.split(/\s+/).filter(Boolean).length;
  const readingMinutes = Math.max(1, Math.round(wordCount / 210));

  const index = ENCYCLOPEDIA_CATALOG.findIndex((item) => item.slug === slug);
  const prev = index > 0 ? (ENCYCLOPEDIA_CATALOG[index - 1] ?? null) : null;
  const next = index >= 0 && index < ENCYCLOPEDIA_CATALOG.length - 1 ? (ENCYCLOPEDIA_CATALOG[index + 1] ?? null) : null;

  return {
    entry,
    content,
    toc,
    wordCount,
    readingMinutes,
    prev,
    next,
  };
}
