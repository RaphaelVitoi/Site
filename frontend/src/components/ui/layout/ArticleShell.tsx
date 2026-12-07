import type { ReactNode } from 'react';
import { ContentPageHeader } from '@/components/ui/layout/ContentPageHeader';
import ContentFooter from '@/components/ui/layout/ContentFooter';

interface ArticleShellProps {
  title: string;
  subtitle?: string;
  category?: string;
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
  icon,
  shareTitle,
  shareUrl,
  backLinkHref = '/biblioteca',
  backLinkText = 'Voltar à Biblioteca',
  children,
}: Readonly<ArticleShellProps>) {
  return (
    <div className="bg-bg-base font-body relative min-h-screen overflow-x-hidden">
      <ContentPageHeader title={title} subtitle={subtitle} category={category} icon={icon} />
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
