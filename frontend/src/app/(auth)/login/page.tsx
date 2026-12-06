/**
 * IDENTITY: Portal de Acesso
 * PATH: src/app/(auth)/login/page.tsx
 * ROLE: Casca da página de login; o conteúdo e a razão da reescrita estão em LoginContent.
 */

import type { Metadata } from 'next';
import { Suspense } from 'react';
import { LoginContent } from '@/components/auth/LoginContent';

export const metadata: Metadata = {
  title: 'Acesso ao Terminal',
  description: 'Portal de autenticação soberana do ecossistema Poker Racional e Templo SOTA.',
};

export default function LoginPage() {
  return (
    <div className="bg-bg-base font-body relative flex min-h-screen items-center justify-center overflow-hidden p-6">
      <div className="bg-accent-indigo/10 absolute top-1/4 left-1/4 h-96 w-96 animate-pulse rounded-full blur-[120px]" />
      <div className="bg-accent-emerald/5 absolute right-1/4 bottom-1/4 h-96 w-96 rounded-full blur-[120px]" />

      <Suspense
        fallback={<div className="text-text-muted animate-pulse font-black tracking-widest uppercase">Carregando…</div>}
      >
        <LoginContent />
      </Suspense>
    </div>
  );
}
