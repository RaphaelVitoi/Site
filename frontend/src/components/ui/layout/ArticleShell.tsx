import type { ReactNode } from 'react';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import ContentFooter from '@/components/ui/layout/ContentFooter';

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
  children: ReactNode;
}

/**
 * Template canônico de artigo (O3 Goldfish): header com o H1 único + container
 * de leitura + rodapé opcional. O corpo (Markdown com `demoteHeadings`, labs,
 * aside) entra como `children`, preservando o desenho de cada superfície.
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
  return (
    <div className="bg-bg-base font-body relative min-h-screen overflow-x-hidden">
      <ContentPageHeader {...headerProps} />
      <main className="sota-container relative z-10 py-12 md:py-24">{children}</main>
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
