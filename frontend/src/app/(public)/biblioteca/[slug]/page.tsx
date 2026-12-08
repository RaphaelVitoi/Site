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
      <div className="mx-auto grid max-w-6xl grid-cols-1 items-start gap-16 lg:grid-cols-[1fr_300px]">
        <article className="animate-sota-in">
          <GlassPanel className="border-l-accent-indigo border-l-4 p-10 lg:p-20">
            <ArticleVoiceNarration title={content.title} content={content.body} />
            <SotaMarkdown content={content.body} demoteHeadings />
          </GlassPanel>
        </article>

        <aside className="animate-sota-in animation-delay-300 sticky top-32 hidden space-y-12 lg:block">
          <div className="glass-panel rounded-3xl border-white/5 bg-black/40 p-8">
            <h2 className="text-text-muted mb-6 border-b border-white/5 pb-4 text-[0.6rem] font-black tracking-[0.2em] uppercase">
              Neste Artefato
            </h2>
            <TableOfContents content={content.body} />
          </div>

          <div className="bg-accent-indigo/5 border-accent-indigo/10 rounded-3xl border p-8">
            <h2 className="text-glow-indigo mb-4 text-[0.6rem] font-black tracking-widest text-white uppercase">
              Sobre este artigo
            </h2>
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <span className="text-text-dim text-[0.55rem] font-bold uppercase">Categoria</span>
                <span className="text-accent-indigo-light bg-accent-indigo/10 border-accent-indigo/20 rounded border px-2 py-0.5 text-[0.55rem] font-black tracking-widest uppercase">
                  {categoryLabel}
                </span>
              </div>
              <div className="flex items-center justify-between">
                <span className="text-text-dim text-[0.55rem] font-bold uppercase">Atualizado em</span>
                <span className="text-text-bright font-mono text-[0.55rem] font-black uppercase">
                  {new Date(content.updatedAt).toLocaleDateString('pt-BR', {
                    day: '2-digit',
                    month: 'short',
                    year: 'numeric',
                  })}
                </span>
              </div>
            </div>
          </div>
        </aside>
      </div>
    </ArticleShell>
  );
}
