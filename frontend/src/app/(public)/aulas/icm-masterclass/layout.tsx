import type { ReactNode } from 'react';

/** Layout do artigo (O2 Goldfish): sem navbar de laboratório — ela pertence ao segmento `(lab)`. */
export default function IcmMasterclassLayout({ children }: Readonly<{ children: ReactNode }>) {
  return <section className="icm-masterclass-root bg-bg-base text-text-main min-h-screen">{children}</section>;
}
