import type { ReactNode } from 'react';
import { SotaGlobalSyncProvider } from '@/components/simulator/hooks/useSotaSync';

/**
 * A aula embute labs (`SprPipeline`, `DownwardDriftSimulator`) que consomem o
 * sync de física — o provider mora no escopo do embed (O2 Goldfish), não na raiz.
 */
export default function IcmPosFlopLayout({ children }: Readonly<{ children: ReactNode }>) {
  return <SotaGlobalSyncProvider>{children}</SotaGlobalSyncProvider>;
}
