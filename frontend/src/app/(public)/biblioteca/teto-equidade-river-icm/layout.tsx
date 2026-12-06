import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Teto de Equidade no River (ICM)',
  description: 'A barreira invisível de Valuation e a assimetria brutal de risco na última street em torneios.',
};

export default function TetoEquidadeRiverLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
