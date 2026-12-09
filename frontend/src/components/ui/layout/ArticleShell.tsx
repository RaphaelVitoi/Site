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
  /**
   * Largura do trilho de leitura: `full` (default histórico) = trilho padrão
   * da Biblioteca (`max-w-[75rem]`, coluna de artigo 804px em 1920 com TOC),
   * `reading` (4xl, prosa) ou `wide` (5xl, prosa + labs).
   * Precedência real: quando `toc` está presente e não-vazio, `width` é
   * ignorado e o trilho `max-w-[75rem]` assume (prosa + aside); sem TOC,
   * `width` rege o trilho.
   */
  width?: 'full' | 'reading' | 'wide';
  /** Índice do artigo: aside sticky no desktop e `<details>` recolhível no mobile. */
  toc?: TocItem[];
  /** Navegação sequencial intra-categoria, renderizada após o corpo. */
  prevNext?: {
    prev?: ArticleShellNeighbor;
    next?: ArticleShellNeighbor;
  };
  children: ReactNode;
}

/**
 * Template canônico de artigo (O3 Goldfish): header com o H1 único + container
 * de leitura + rodapé opcional. O corpo (Markdown com `demoteHeadings`, labs,
 * aside) entra como `children`, preservando o desenho de cada superfície.
 * Slots opcionais (Fatia 3 Goldfish Biblioteca): `toc` vira aside sticky em
 * `lg` e `<details>` no mobile; `prevNext` fecha a sequência da categoria;
 * `width` fixa o trilho de leitura sem escolha por artigo.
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
  width = 'full',
  toc,
  prevNext,
  children,
}: Readonly<ArticleShellProps>) {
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

  const hasToc = toc !== undefined && toc.length > 0;

  // Com TOC, o trilho precisa acomodar prosa + aside de 300px + gap (mesma
  // geometria da rota dinâmica: grade 6xl com coluna de artigo ~800px);
  // sem TOC, `width` continua regendo o trilho.
  const mainClass = hasToc
    ? 'relative z-10 mx-auto w-full max-w-[75rem] px-4 py-12 md:py-24'
    : width === 'reading'
      ? 'relative z-10 mx-auto w-full max-w-4xl px-4 py-12 md:py-24'
      : width === 'wide'
        ? 'relative z-10 mx-auto w-full max-w-5xl px-4 py-12 md:py-24'
        : 'relative z-10 mx-auto w-full max-w-[75rem] px-4 py-12 md:py-24';
  const hasPrevNext = prevNext !== undefined && (prevNext.prev !== undefined || prevNext.next !== undefined);

  return (
    <div className="bg-bg-base font-body relative min-h-screen overflow-x-hidden">
      <ContentPageHeader {...headerProps} />
      <main className={mainClass}>
        {hasToc ? (
          <>
            <details className="mb-8 open:mb-10 lg:hidden">
              <summary className="text-text-muted cursor-pointer list-none text-[0.65rem] font-black tracking-[0.25em] uppercase transition-colors hover:text-white">
                Índice do artigo
              </summary>
              <div className="mt-4">
                <TableOfContents toc={toc} />
              </div>
            </details>
            <div className="grid items-start gap-16 lg:grid-cols-[1fr_300px]">
              <div className="min-w-0">{children}</div>
              <aside className="sticky top-32 hidden lg:block">
                <TableOfContents toc={toc} />
              </aside>
            </div>
          </>
        ) : (
          children
        )}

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
