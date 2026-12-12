import type { ReactNode } from 'react';
import { SotaGlobalSyncProvider } from '@/components/simulator/hooks/useSotaSync';

/**
 * Layout do artigo (O2 Goldfish): sem navbar de laboratório — ela pertence ao
 * segmento `(lab)`. O artigo embute `PerspectivePanel` (consome o sync), então
 * o provider mora neste escopo, não na raiz.
 */
export default function VoceAprendeLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <SotaGlobalSyncProvider>
      <section className="voce-aprende-root bg-bg-base text-text-main min-h-screen">{children}</section>
    </SotaGlobalSyncProvider>
  );
}
