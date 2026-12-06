import { GtoCfrContent } from '@/components/simulator/GtoCfrContent';
import { SotaHubNavbar } from '@/components/simulator/SotaHubNavbar';

export const metadata = {
  title: 'Laboratório GTO/CFR | Poker Racional',
  description: 'Simulador interativo para convergência de Nash, Regret Matching (CFR) e A* Geometric Bet Sizing.',
};

export default function GtoCfrPage() {
  return (
    <div className="simulator-gto bg-bg-base min-h-screen pb-20">
      <header className="animate-sota-in mx-auto max-w-4xl px-6 pt-16 pb-8 text-center">
        <div className="bg-accent-indigo/10 border-accent-indigo/20 mb-6 inline-flex items-center gap-2 rounded-full border px-3 py-1">
          <i className="fa-solid fa-atom text-accent-indigo animate-spin-slow text-[0.6rem]" />
          <span className="text-accent-indigo-light text-xs font-black tracking-[0.12em] uppercase">
            Neural Engine v8.0 GOLD
          </span>
        </div>
        <h1 className="mb-6 text-3xl font-black tracking-tighter text-white uppercase drop-shadow-2xl sm:text-4xl lg:text-5xl">
          Laboratório <span className="text-accent-indigo">GTO / CFR</span>
        </h1>
        <p className="text-text-muted mx-auto max-w-2xl text-base leading-relaxed font-medium sm:text-lg">
          Exploração profunda de Teoria dos Jogos e Pathfinding A*. Onde a matemática fria do Nash encontra a
          termodinâmica do arrependimento recursivo.
        </p>
      </header>

      <SotaHubNavbar />

      <GtoCfrContent />
    </div>
  );
}
