import type { Metadata } from 'next';
import type { ReactNode } from 'react';

export const metadata: Metadata = {
  title: 'Biblioteca SOTA — A Mente Coletiva',
  description:
    'Registro Akáshico do Poker Racional: artigos teóricos, exegese matemática, toy games e laboratórios de Perspectiva Matemática (PMev).',
};

export default function BibliotecaLayout({ children }: Readonly<{ children: ReactNode }>) {
  return children;
}
