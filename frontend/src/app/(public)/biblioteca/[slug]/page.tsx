/**
 * IDENTITY: Página de Artigo Dinâmica (contrato único server-side, O4 Goldfish)
 * PATH: src/app/(public)/biblioteca/[slug]/page.tsx
 * ROLE: Loader Prisma por seção + renderização server no ArticleShell.
 * Ausente/não publicado → notFound(); erro de banco propaga (error boundary).
 */

import { cache } from 'react';
import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { ArticleShell } from '@/components/ui/layout/ArticleShell';
import { ArticleVoiceNarration } from '@/components/ui/layout/ArticleVoiceNarration';
import { GlassPanel } from '@/components/ui/layout/GlassPanel';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import TableOfContents from '@/components/ui/layout/TableOfContents';
import { SITE_CONFIG } from '@/constants/site';
import { getPublishedContent } from '@/lib/content-article';
import { extractMarkdownToc } from '@/lib/heading-slugger';
import { EDITORIAL_ARTICLES, LIBRARY_CATEGORIES } from '@/lib/editorial-catalog';

interface PageProps {
  readonly params: Promise<{
    slug: string;
  }>;
}

const getContent = cache(async (slug: string) => getPublishedContent('biblioteca', slug));

export async function generateMetadata({ params }: PageProps): Promise<Metadata> {
  const { slug } = await params;
  const content = await getContent(slug);

  if (!content) {
    return {
      title: 'Artigo não encontrado',
      description: 'O artefato solicitado não está disponível no catálogo dinâmico.',
    };
  }

  const fallbackDesc = 'Ensaio e análise analítica de poker de alta performance.';
  const description = content.description || fallbackDesc;

  return {
    title: content.title,
    description,
    alternates: { canonical: `/biblioteca/${slug}` },
    openGraph: {
      title: content.title,
      description,
      type: 'article',
      url: `${SITE_CONFIG.baseUrl}/biblioteca/${slug}`,
    },
    twitter: {
      card: 'summary_large_image',
      title: content.title,
      description,
    },
  };
}

export default async function DynamicArticlePage({ params }: PageProps) {
  const { slug } = await params;
  const content = await getContent(slug);

  if (!content) notFound();

  const editorialCategoryId = EDITORIAL_ARTICLES.find((a) => a.slug === slug)?.categoryId;
  const categoryLabel =
    LIBRARY_CATEGORIES.find((c) => c.id === editorialCategoryId)?.title ?? content.category ?? 'Ensaio';
  // Extraído uma vez: rege o `<details>` móvel e o aside (sem índice, nenhum dos dois renderiza).
  const toc = extractMarkdownToc(content.body);
  const hasToc = toc.length > 0;

  return (
    <ArticleShell
      title={content.title}
      subtitle={content.description || ''}
      category={categoryLabel}
      {...(editorialCategoryId ? { categoryHref: `/biblioteca?categoria=${editorialCategoryId}` } : {})}
      icon="fa-book-open"
      shareTitle={`${content.title} | ${SITE_CONFIG.author}`}
      shareUrl={`${SITE_CONFIG.baseUrl}/biblioteca/${slug}`}
    >
      <GlassPanel className="animate-sota-in border-l-accent-indigo border-l-4 p-8 sm:p-12 lg:p-16">
        <div className="mb-8 flex flex-wrap items-center gap-x-6 gap-y-2 border-b border-white/5 pb-5">
          <span className="text-accent-indigo-light bg-accent-indigo/10 border-accent-indigo/20 rounded border px-2 py-0.5 text-[0.55rem] font-black tracking-widest uppercase">
            {categoryLabel}
          </span>
          <span className="text-text-dim font-mono text-[0.6rem] tracking-widest uppercase">
            Atualizado em{' '}
            {new Date(content.updatedAt).toLocaleDateString('pt-BR', {
              day: '2-digit',
              month: 'short',
              year: 'numeric',
            })}
          </span>
        </div>
        {hasToc && (
          <details className="group/toc mb-10">
            <summary className="text-text-muted mx-auto flex w-fit cursor-pointer list-none items-center gap-3 text-[0.65rem] font-black tracking-[0.25em] uppercase transition-colors hover:text-white">
              <i className="fa-solid fa-list-ul text-accent-indigo-light" aria-hidden="true" />
              <span>Índice do artigo</span>
              <i
                className="fa-solid fa-chevron-down text-[0.55rem] transition-transform duration-300 group-open/toc:rotate-180"
                aria-hidden="true"
              />
            </summary>
            <div className="mt-4">
              <TableOfContents toc={toc} />
            </div>
          </details>
        )}
        <ArticleVoiceNarration title={content.title} content={content.body} />
        <SotaMarkdown content={content.body} demoteHeadings />
      </GlassPanel>
    </ArticleShell>
  );
}
