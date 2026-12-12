import type { ReactNode } from 'react';
import { AuthProvider } from '@/AuthProvider';
import SiteShell from '@/components/ui/layout/SiteShell';

/** Shell do segmento de autenticação (O2 Goldfish): Auth junto com o Header, sem sync de laboratório. */
export default function AuthLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <AuthProvider>
      <SiteShell surface="cockpit">{children}</SiteShell>
    </AuthProvider>
  );
}
