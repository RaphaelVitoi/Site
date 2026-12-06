import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Central de Documentos (Files)',
  description: 'Mapeamento e edição de documentos, relatórios de calibração e artefatos do ecossistema Nexus e Site.',
};

export default function FilesLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
