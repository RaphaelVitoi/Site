import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Quiz de Estratégia SOTA',
  description:
    'Templo de aprendizado ativo: desafie seus reflexos de Risk Premium, ΔRP e Perspectiva Matemática em cenários reais.',
};

export default function QuizLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
