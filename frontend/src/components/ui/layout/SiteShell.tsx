'use client';

import type { ReactNode } from 'react';
import { usePathname } from 'next/navigation';
import Header from '@/components/ui/layout/Header';
import Footer from '@/components/ui/layout/Footer';
import ScrollToTop from '@/components/ui/layout/ScrollToTop';
import SotaBackground from '@/components/ui/layout/SotaBackground';
import { SurfaceProvider, type Surface } from '@/components/ui/layout/SurfaceContext';
import { SotaGlobalSyncProvider } from '@/components/simulator/hooks/useSotaSync';
import { isLightPage } from '@/lib/surface';

/**
 * Shell de segmento (O2 Goldfish): o layout do grupo decide Auth (fora), Sync
 * (só `(lab)`) e superfície. `surface="auto"` existe só para o `(public)`, que é
 * misto por construção — é o único ponto do shell que lê pathname por superfície.
 */
export default function SiteShell({
  children,
  surface,
  sync = false,
}: Readonly<{ children: ReactNode; surface: Surface | 'auto'; sync?: boolean }>) {
  const pathname = usePathname();
  let resolved: Surface;
  if (surface === 'auto') {
    resolved = isLightPage(pathname) ? 'editorial' : 'cockpit';
  } else {
    resolved = surface;
  }

  const body = (
    <>
      <SotaBackground />
      <Header />
      <main className="relative flex grow flex-col pt-(--header-height)">{children}</main>
      <Footer />
      <ScrollToTop />
    </>
  );

  return (
    <SurfaceProvider surface={resolved}>
      {sync ? <SotaGlobalSyncProvider>{body}</SotaGlobalSyncProvider> : body}
    </SurfaceProvider>
  );
}
