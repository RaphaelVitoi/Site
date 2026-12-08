/**
 * Contrato único de conteúdo dinâmico (O4 Goldfish, spec
 * `docs/designs/SPEC_FRONTEND_O4_SLUG_CONTRACT.md`).
 *
 * Matriz de estados: publicado na seção → retorna; ausente ou não publicado →
 * `null` (a página responde `notFound()`); erro de banco **propaga** para o
 * error boundary — nunca rotulado como inexistente.
 */

import { extractMarkdownToc } from './heading-slugger';

export type ArticleSection = 'aulas' | 'biblioteca';

/** Namespace por seção via `category` — conferido contra os dados medidos em 2026-12-07. */
export const SECTION_CATEGORIES: Record<ArticleSection, readonly string[]> = {
  aulas: ['aulas'],
  biblioteca: ['biblioteca', 'artigos'],
} as const;

export interface PublishedContent {
  slug: string;
  title: string;
  category: string;
  description: string | null;
  body: string;
  createdAt: Date;
  updatedAt: Date;
}

export async function getPublishedContent(section: ArticleSection, slug: string): Promise<PublishedContent | null> {
  const { default: prisma } = await import('@/lib/prisma');

  const content = await prisma.content.findFirst({
    where: {
      slug,
      isPublished: true,
      category: { in: [...SECTION_CATEGORIES[section]] },
    },
    select: {
      slug: true,
      title: true,
      category: true,
      description: true,
      body: true,
      createdAt: true,
      updatedAt: true,
    },
  });

  return content ?? null;
}

export interface TocItem {
  level: number;
  text: string;
  slug: string;
}

/**
 * Extrai H2/H3 do corpo Markdown via extrator único de `heading-slugger`
 * (mesmo slug do `rehype-slug`, com dedup). O `slugifyHeading` local anterior
 * divergia do github-slugger (colapsava runs e comia `_`), quebrando âncoras
 * do TOC em `aulas/[slug]`.
 */
export function extractTableOfContents(body: string): TocItem[] {
  return extractMarkdownToc(body);
}
