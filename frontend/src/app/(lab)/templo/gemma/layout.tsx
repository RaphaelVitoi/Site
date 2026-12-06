import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Oráculo de Borda (Gemma)',
  description:
    'Terminal conversacional multimodal soberano com modelos locais Gemma, voz neural TTS e síntese estratégica RAG.',
};

export default function GemmaLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
