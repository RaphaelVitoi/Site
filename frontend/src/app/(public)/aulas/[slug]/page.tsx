import ContentFooter from '@/components/ui/layout/ContentFooter';
import LessonHeader from '@/components/ui/layout/LessonHeader';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import TableOfContents from '@/components/ui/layout/TableOfContents';
import { extractTableOfContents, getPublishedContent } from '@/lib/content-article';
import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { cache } from 'react';

interface LessonPageProps {
  readonly params: Promise<{
    slug: string;
  }>;
}

// Contrato único de conteúdo dinâmico (O4): loader server com namespace de seção;
// erro de banco propaga (error boundary) em vez de virar 404.
const getLesson = cache(async (slug: string) => {
  const content = await getPublishedContent('aulas', slug);
  if (!content) return null;

  return {
    title: content.title,
    description: content.description ?? '',
    category: content.category || 'Aula',
    author: 'Raphael Vitoi',
    date: content.createdAt.toISOString(),
    body: content.body,
    toc: extractTableOfContents(content.body),
  };
});

export async function generateMetadata({ params }: LessonPageProps): Promise<Metadata> {
  const { slug } = await params;
  const lesson = await getLesson(slug);

  if (!lesson) {
    return {
      title: 'Aula não encontrada',
      description: 'O conteúdo solicitado não está disponível ou não foi publicado.',
    };
  }

  return {
    title: lesson.title,
    description: lesson.description || `Aula SOTA: ${lesson.title} — ${lesson.category} no ecossistema Poker Racional.`,
  };
}

export default async function LessonPage({ params }: LessonPageProps) {
  const { slug } = await params;
  const lesson = await getLesson(slug);

  if (!lesson) notFound();

  return (
    <div className="container mx-auto max-w-4xl px-4 py-16 sm:px-6 sm:py-24 lg:px-8">
      <article className="animate-fade-up">
        <LessonHeader title={lesson.title} category={lesson.category} date={lesson.date} author={lesson.author} />

        <div className="glass-panel animate-fade-up animation-delay-200 rounded-xl border border-white/10 p-6 shadow-2xl shadow-emerald-500/10 md:p-10">
          {lesson.toc && lesson.toc.length > 0 && <TableOfContents toc={lesson.toc} />}

          <div className="prose prose-invert prose-emerald max-w-none">
            <SotaMarkdown content={lesson.body} demoteHeadings />
          </div>
        </div>

        <ContentFooter
          shareTitle={lesson.title}
          shareUrl={`https://www.pokerracional.com/aulas/${slug}`}
          backLinkHref="/aulas"
          backLinkText="Voltar para Aulas"
        />
      </article>
    </div>
  );
}
