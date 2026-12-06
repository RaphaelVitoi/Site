import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Laya S1 (Solvers & GPU)',
  description:
    'Painel de modulação analítica System-1 Laya Multilingual integrado aos motores CFR+, TimesFM e Dream-RSI.',
};

export default function LayaLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
