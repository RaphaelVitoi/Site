import { EB_Garamond, Playfair_Display } from 'next/font/google';
import type React from 'react';
import { AuthProvider } from '@/AuthProvider';
import SiteShell from '@/components/ui/layout/SiteShell';

const playfair = Playfair_Display({
  subsets: ['latin'],
  variable: '--font-playfair',
  display: 'swap',
});

const ebGaramond = EB_Garamond({
  subsets: ['latin'],
  variable: '--font-garamond',
  display: 'swap',
});

/**
 * Segmento `(public)` (O2 Goldfish): escopa as fontes serifadas editoriais ao
 * grupo público e monta o shell com Auth junto com o Header. A superfície é
 * `auto` porque o grupo é misto (editorial claro em `/` e `/quem-sou`, cockpit
 * escuro em aulas/biblioteca) — a única leitura de pathname por superfície do
 * shell vive no `SiteShell`.
 */
export default function PublicEditorialLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <div className={`${playfair.variable} ${ebGaramond.variable} contents`}>
      <AuthProvider>
        <SiteShell surface="auto">{children}</SiteShell>
      </AuthProvider>
    </div>
  );
}
