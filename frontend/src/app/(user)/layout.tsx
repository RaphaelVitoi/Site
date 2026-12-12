import type { ReactNode } from 'react';
import { AuthProvider } from '@/AuthProvider';
import SiteShell from '@/components/ui/layout/SiteShell';

/** Shell do segmento de usuário (O2 Goldfish): Auth junto com o Header, sem sync de laboratório. */
export default function UserLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <AuthProvider>
      <SiteShell surface="cockpit">{children}</SiteShell>
    </AuthProvider>
  );
}
