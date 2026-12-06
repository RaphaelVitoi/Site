import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Nós de Calibração (Aula 1.2)',
  description: 'A validação empírica e ancoragem matemática dos 93 nós da Aula 1.2 no Motor ICM Pós-Flop.',
};

export default function NosCalibragemLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
