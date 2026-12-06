import ContentFooter from '@/components/ui/layout/ContentFooter';
import LessonHeader from '@/components/ui/layout/LessonHeader';
import { SotaMarkdown } from '@/components/ui/layout/SotaMarkdown';
import TableOfContents from '@/components/ui/layout/TableOfContents';
import prisma from '@/lib/prisma';
import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { cache } from 'react';

interface LessonPageProps {
  readonly params: Promise<{
    slug: string;
  }>;
}

// Busca o conteúdo diretamente do banco Prisma
const getLesson = cache(async (slug: string) => {
  try {
    const content = await prisma.content?.findFirst({
      where: { slug, isPublished: true },
    });

    if (!content) return null;

    const body = content.body;

    // Extrai headers (H2 e H3) para a Tabela de Conteúdo
    const toc: { level: number; text: string; slug: string }[] = [];
    const tocRegex = /^(#{2,3})[ \t]+(\S[^\r\n]*)$/gm;
    let tocMatch;
    while ((tocMatch = tocRegex.exec(body)) !== null) {
      const marker = tocMatch[1];
      const headingText = tocMatch[2];
      if (!marker || !headingText) continue;
      const level = marker.length;
      const text = headingText.trim();

      // Cria um slug idêntico ao gerado pelo plugin rehype-slug
      const headerSlug = text
        .toLowerCase()
        .normalize('NFD')
        .replaceAll(/[\u0300-\u036f]/g, '') // Remove acentos
        .replaceAll(/[^\w\s-]/g, '') // Remove pontuações
        .replaceAll(/[\s_-]+/g, '-') // Transforma espaços em hifens
        .replaceAll(/^-+/g, '') // Limpa hifens no inicio
        .replace(/-$/, ''); // Limpa hifen no fim

      toc.push({ level, text, slug: headerSlug });
    }

    return {
      title: content.title,
      description: content.description || '',
      category: content.category || 'Aula',
      keywords: '', // Pode vir do banco no futuro se adicionarmos tags
      author: 'Raphael Vitoi',
      date: content.createdAt.toISOString(),
      body: content.body,
      toc,
    };
  } catch (e) {
    console.error('Erro ao buscar aula:', e);
    return null;
  }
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
            <SotaMarkdown content={lesson.body} />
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
