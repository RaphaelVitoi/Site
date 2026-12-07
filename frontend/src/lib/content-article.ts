/**
 * Contrato único de conteúdo dinâmico (O4 Goldfish, spec
 * `docs/designs/SPEC_FRONTEND_O4_SLUG_CONTRACT.md`).
 *
 * Matriz de estados: publicado na seção → retorna; ausente ou não publicado →
 * `null` (a página responde `notFound()`); erro de banco **propaga** para o
 * error boundary — nunca rotulado como inexistente.
 */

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

function slugifyHeading(text: string): string {
  // Espelha o github-slugger usado pelo rehype-slug nos ids renderizados:
  // lowercase, preserva letras unicode (incl. acentos), remove pontuação.
  // (A versão anterior herdada de aulas/[slug] não lowercaseava nem preservava
  // acentos, então os links do TOC nunca casavam com os ids.)
  return text
    .trim()
    .toLowerCase()
    .replaceAll(/[^\p{L}\p{M}\p{N}\s-]/gu, '')
    .replaceAll(/[\s_-]+/g, '-')
    .replaceAll(/^-+/g, '')
    .replace(/-$/, '');
}

/** Extrai H2/H3 do corpo Markdown com o mesmo slug do `rehype-slug` (extraído de `aulas/[slug]`). */
export function extractTableOfContents(body: string): TocItem[] {
  const toc: TocItem[] = [];
  const tocRegex = /^(#{2,3})[ \t]+(\S[^\r\n]*)$/gm;
  let tocMatch: RegExpExecArray | null;
  while ((tocMatch = tocRegex.exec(body)) !== null) {
    const marker = tocMatch[1];
    const headingText = tocMatch[2];
    if (!marker || !headingText) continue;
    const text = headingText.trim();
    toc.push({ level: marker.length, text, slug: slugifyHeading(text) });
  }
  return toc;
}
