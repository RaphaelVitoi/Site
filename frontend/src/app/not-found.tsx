import Link from 'next/link';
import { AuthProvider } from '@/AuthProvider';
import SiteShell from '@/components/ui/layout/SiteShell';

export default function NotFound() {
  return (
    <AuthProvider>
      <SiteShell surface="cockpit">
        <div className="flex min-h-[65vh] flex-col items-center justify-center px-4 py-16 text-center">
          <div className="bg-bg-panel/40 mx-auto max-w-md rounded-2xl border border-white/10 p-8 shadow-2xl backdrop-blur-md">
            <div className="text-accent-gold mb-2 font-mono text-6xl font-extrabold tracking-widest">404</div>
            <h1 className="font-heading text-text-bright mb-3 text-2xl font-bold tracking-tight">
              Página não encontrada
            </h1>
            <p className="text-text-muted mb-8 text-sm leading-relaxed">
              A página que você procura não existe ou foi movida.
            </p>
            <div className="flex flex-col gap-3 sm:flex-row sm:justify-center">
              <Link
                href="/"
                className="bg-accent-indigo-surface hover:bg-accent-indigo-surface-active inline-flex items-center justify-center gap-2 rounded-lg px-5 py-2.5 min-h-11 text-sm font-semibold text-white shadow-lg transition-all"
              >
                <i className="fa-solid fa-house" aria-hidden="true" />
                <span>Página Principal</span>
              </Link>
              <Link
                href="/simulador"
                className="text-text-main hover:bg-bg-elevated hover:text-text-bright inline-flex items-center justify-center gap-2 rounded-lg border border-white/10 px-5 py-2.5 min-h-11 text-sm font-medium transition-colors"
              >
                <i className="fa-solid fa-microchip" aria-hidden="true" />
                <span>Abrir o simulador</span>
              </Link>
            </div>
          </div>
        </div>
      </SiteShell>
    </AuthProvider>
  );
}
