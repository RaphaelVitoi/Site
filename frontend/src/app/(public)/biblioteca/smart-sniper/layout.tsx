import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Protocolo Smart Sniper',
  description:
    'A antítese do grind tradicional: gestão de carreira, eficiência matemática e exploração cirúrgica de assimetrias.',
};

export default function SmartSniperLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
