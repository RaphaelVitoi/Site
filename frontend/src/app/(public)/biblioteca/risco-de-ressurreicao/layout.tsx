import type { ReactNode } from 'react';
import { SotaGlobalSyncProvider } from '@/components/simulator/hooks/useSotaSync';

/** O artigo embute `ResurrectionRiskSimulator` (consome o sync) — provider local ao embed (O2 Goldfish). */
export default function RiscoRessurreicaoLayout({ children }: Readonly<{ children: ReactNode }>) {
  return <SotaGlobalSyncProvider>{children}</SotaGlobalSyncProvider>;
}
