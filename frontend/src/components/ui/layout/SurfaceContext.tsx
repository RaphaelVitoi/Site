'use client';

import { createContext, useContext, type ReactNode } from 'react';

/**
 * Superfície declarada pelo shell do segmento (O2 Goldfish) — nunca derivada
 * de pathname dentro do chrome. Default `cockpit` preserva o comportamento em
 * renderização isolada/testes sem provider.
 */
export type Surface = 'editorial' | 'cockpit';

const SurfaceContext = createContext<Surface>('cockpit');

export function SurfaceProvider({ surface, children }: Readonly<{ surface: Surface; children: ReactNode }>) {
  return <SurfaceContext.Provider value={surface}>{children}</SurfaceContext.Provider>;
}

export function useSurface(): Surface {
  return useContext(SurfaceContext);
}
