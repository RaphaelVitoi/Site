import type { ReactNode } from 'react';
import Link from 'next/link';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import ContentFooter from '@/components/ui/layout/ContentFooter';
import TableOfContents, { type TocItem } from '@/components/ui/layout/TableOfContents';

interface ArticleShellNeighbor {
  title: string;
  href: string;
}

interface ArticleShellProps {
  title: string;
  subtitle?: string;
  category?: string;
  categoryHref?: string;
  icon?: string;
  /** Sem `shareUrl`, o shell não monta o rodapé de compartilhamento/retorno. */
  shareTitle?: string;
  shareUrl?: string;
  backLinkHref?: string;
  backLinkText?: string;
  /** Índice do artigo: `<details>` inline acima do corpo (centrado, recolhível). */
  toc?: TocItem[];
  /** Navegação sequencial intra-categoria, renderizada após o corpo. */
  prevNext?: {
    prev?: ArticleShellNeighbor;
    next?: ArticleShellNeighbor;
  };
  children: ReactNode;
}

/**
 * Template canônico de artigo: header com o H1 único + trilho do site
 * (`sota-container`, formato dimensional das aulas) + rodapé opcional.
 * O corpo (painéis `lg:p-16` com Markdown `demoteHeadings` em
 * `--measure-wide`, labs) entra como `children`. Slots: `toc` vira índice
 * inline recolhível acima do corpo; `prevNext` fecha a sequência.
 */
export function ArticleShell({
  title,
  subtitle,
  category,
  categoryHref,
  icon,
  shareTitle,
  shareUrl,
  backLinkHref = '/biblioteca',
  backLinkText = 'Voltar à Biblioteca',
  toc,
  prevNext,
  children,
}: Readonly<ArticleShellProps>) {
  const hasToc = toc !== undefined && toc.length > 0;

  // `exactOptionalPropertyTypes`: prop opcional ausente != prop presente com
  // `undefined`. O header trata ambos como ausencia, mas o contrato distingue --
  // entao so enviamos a chave quando ha valor.
  const headerProps = {
    title,
    ...(subtitle !== undefined && { subtitle }),
    ...(category !== undefined && { category }),
    ...(categoryHref !== undefined && { categoryHref }),
    ...(icon !== undefined && { icon }),
  };

  const mainClass = 'sota-container relative z-10 py-12 md:py-24';
  const hasPrevNext = prevNext !== undefined && (prevNext.prev !== undefined || prevNext.next !== undefined);

  return (
    <div className="bg-bg-base font-body relative min-h-screen overflow-x-hidden">
      <ContentPageHeader {...headerProps} />
      <main className={mainClass}>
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
            <div className="mx-auto mt-5 max-w-(--measure-wide)">
              <TableOfContents toc={toc} />
            </div>
          </details>
        )}
        {children}

        {hasPrevNext && (
          <nav
            aria-label="Navegação entre artigos"
            className="mt-16 grid gap-4 border-t border-white/5 pt-10 sm:grid-cols-2"
          >
            {prevNext?.prev ? (
              <Link
                href={prevNext.prev.href}
                className="group rounded-2xl border border-white/6 bg-slate-950/40 p-5 shadow-inner transition-colors duration-300 hover:border-white/12"
              >
                <span className="text-text-darker block text-[0.6rem] font-black tracking-[0.25em] uppercase">
                  ← Anterior
                </span>
                <span className="text-text-main mt-2 block text-sm font-bold transition-colors group-hover:text-white">
                  {prevNext.prev.title}
                </span>
              </Link>
            ) : (
              <span />
            )}
            {prevNext?.next ? (
              <Link
                href={prevNext.next.href}
                className="group rounded-2xl border border-white/6 bg-slate-950/40 p-5 text-right shadow-inner transition-colors duration-300 hover:border-white/12"
              >
                <span className="text-text-darker block text-[0.6rem] font-black tracking-[0.25em] uppercase">
                  Próximo →
                </span>
                <span className="text-text-main mt-2 block text-sm font-bold transition-colors group-hover:text-white">
                  {prevNext.next.title}
                </span>
              </Link>
            ) : (
              <span />
            )}
          </nav>
        )}
      </main>
      {shareUrl && (
        <ContentFooter
          shareTitle={shareTitle ?? title}
          shareUrl={shareUrl}
          backLinkHref={backLinkHref}
          backLinkText={backLinkText}
        />
      )}
    </div>
  );
}
