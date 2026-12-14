'use client';

import { useEffect } from 'react';
import Link from 'next/link';
import { AuthProvider } from '@/AuthProvider';
import SiteShell from '@/components/ui/layout/SiteShell';
import { logTelemetryEvent } from '@/lib/telemetry-client';

interface ErrorProps {
  error: Error & { digest?: string };
  reset: () => void;
}

export default function AppError({ error, reset }: Readonly<ErrorProps>) {
  useEffect(() => {
    try {
      logTelemetryEvent({
        category: 'error',
        componentName: 'AppRouterErrorBoundary',
        metadata: {
          message: error.message,
          stack: error.stack,
          digest: error.digest,
        },
      });
    } catch (e) {
      console.error('[SOTA SENSOR] Telemetry failure in AppRouterErrorBoundary:', e);
    }
    console.error('[SOTA SENSOR] Uncaught runtime exception intercepted:', error);
  }, [error]);

  return (
    <AuthProvider>
      <SiteShell surface="cockpit">
        <div className="flex min-h-[60vh] flex-col items-center justify-center px-4 py-12 text-center">
          <div className="bg-bg-panel/60 mx-auto max-w-lg rounded-2xl border border-white/10 p-8 shadow-2xl backdrop-blur-md">
            <div className="bg-accent-rose-surface/10 text-accent-rose mx-auto mb-6 flex h-16 w-16 items-center justify-center rounded-full text-2xl">
              <i className="fa-solid fa-triangle-exclamation" aria-hidden="true" />
            </div>
            <h1 className="font-heading text-text-bright mb-3 text-2xl font-bold tracking-tight">Algo deu errado</h1>
            <p className="text-text-muted mb-6 text-sm leading-relaxed">
              Ocorreu um erro inesperado ao carregar esta página. Tente novamente — se o problema continuar, volte à
              página inicial.
            </p>
            {error.digest && (
              <p className="text-text-dim bg-bg-deep/50 mb-6 rounded-md border border-white/10 px-3 py-1.5 font-mono text-xs">
                Digest ID: {error.digest}
              </p>
            )}
            <div className="flex flex-col gap-3 sm:flex-row sm:justify-center">
              <button
                type="button"
                onClick={() => reset()}
                className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active focus:ring-accent-indigo/50 inline-flex items-center justify-center gap-2 rounded-lg px-5 py-2.5 min-h-11 text-sm font-semibold text-white shadow-lg transition-all focus:ring-2 focus:outline-none"
              >
                <i className="fa-solid fa-rotate-right" aria-hidden="true" />
                <span>Tentar novamente</span>
              </button>
              <Link
                href="/"
                className="text-text-main hover:bg-bg-elevated hover:text-text-bright inline-flex items-center justify-center gap-2 rounded-lg border border-white/10 px-5 py-2.5 min-h-11 text-sm font-medium transition-colors"
              >
                <i className="fa-solid fa-house" aria-hidden="true" />
                <span>Retornar ao Início</span>
              </Link>
            </div>
          </div>
        </div>
      </SiteShell>
    </AuthProvider>
  );
}
