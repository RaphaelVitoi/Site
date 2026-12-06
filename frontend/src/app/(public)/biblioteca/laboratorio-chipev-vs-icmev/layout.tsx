import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Laboratório ChipEV vs ICMev',
  description:
    'A distinção fundamental entre acumular plástico (fichas) e proteger patrimônio (valuation) no poker de torneios.',
};

export default function LabChipevIcmevLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
