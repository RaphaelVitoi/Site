import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Cascata System-1 (A/B)',
  description: 'Bancada de homologação comparativa entre Laya mmBERT, VegaML, Gemini Decision 1 e professores Qwen.',
};

export default function S1CascadeLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
