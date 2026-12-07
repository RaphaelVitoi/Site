import type { ReactNode } from 'react';
import { AuthProvider } from '@/AuthProvider';
import SiteShell from '@/components/ui/layout/SiteShell';

/**
 * Shell do segmento de laboratório (O2 Goldfish): único segmento com o
 * provedor de sincronia de física da mesa; Auth desce junto com o Header.
 */
export default function LabLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <AuthProvider>
      <SiteShell surface="cockpit" sync>
        {children}
      </SiteShell>
    </AuthProvider>
  );
}
