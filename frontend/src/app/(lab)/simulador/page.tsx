/**
 * IDENTITY: Simulador Mestre ICM SOTA v7.0 GOLD
 * PATH: src/app/(lab)/simulador/page.tsx
 * ROLE: Shell mínimo que monta o MasterSimulator como app full-height.
 * DESIGN: Zero overhead — o MasterSimulator já contém toda a navegação interna.
 */

import type { Metadata } from 'next';
import Link from 'next/link';
import { ErrorBoundary } from '@/components/analytics/ErrorBoundary';
import { ROUTES } from '@/constants/routes';
import MasterSimulatorLoader from './MasterSimulatorLoader';

export const metadata: Metadata = {
  title: 'Simulador Mestre ICM',
  description:
    'Laboratório completo de Perspectiva Matemática (PMev), Risk Premium, Bubble Factor, Downward Drift e execução WASM em tempo real.',
};

export default function MotorPage() {
  return (
    <div
      className="simulator-immersive bg-bg-base text-text-bright font-body min-h-screen overflow-x-hidden pt-3"
      style={{ contain: 'layout paint' }}
    >
      {/* Barra compacta de navegação entre laboratórios */}
      <div className="border-b border-white/5 bg-slate-950/60 backdrop-blur-xl">
        <div className="mx-auto flex max-w-7xl flex-col items-start justify-between gap-3 px-4 py-3 sm:flex-row sm:flex-wrap sm:items-center sm:px-6 lg:px-8">
          <div className="flex items-center gap-3">
            <div className="bg-accent-indigo/20 border-accent-indigo/30 flex h-8 w-8 items-center justify-center rounded-xl border">
              <i className="fa-solid fa-calculator text-accent-indigo text-xs" />
            </div>
            <div>
              <h1 className="m-0 text-xl font-black tracking-tight text-white uppercase sm:text-2xl">
                Simulador Mestre ICM
              </h1>
              <p className="text-text-dim m-0 font-mono text-xs tracking-wider uppercase">
                Poker Racional · SOTA v8.0 GOLD
              </p>
            </div>
          </div>

          <nav
            aria-label="Laboratórios de simulação"
            className="flex w-full max-w-full items-center gap-2 overflow-x-auto pb-1 sm:w-auto sm:overflow-visible sm:pb-0"
          >
            <LabPill label="Simulador Mestre" icon="fa-calculator" href={ROUTES.SIMULADOR} active />
            <LabPill label="Motor de Distorções" icon="fa-atom" href={ROUTES.SIMULADOR_DISTORCOES} />
            <LabPill label="Lab GTO / CFR" icon="fa-network-wired" href={ROUTES.SIMULADOR_GTO} />
            <LabPill label="Lab Canônico" icon="fa-flask-vial" href={ROUTES.SIMULADOR_CANONICO} />
            <LabPill label="Quiz SOTA" icon="fa-circle-question" href={ROUTES.QUIZ} />
          </nav>
        </div>
      </div>

      {/* O Simulador Mestre ICM Unificado (full-width) */}
      <ErrorBoundary>
        <MasterSimulatorLoader />
      </ErrorBoundary>
    </div>
  );
}

function LabPill({
  label,
  icon,
  href,
  active = false,
}: Readonly<{
  label: string;
  icon: string;
  href: string;
  active?: boolean;
}>) {
  return (
    <Link
      href={href}
      aria-current={active ? 'page' : undefined}
      className={`flex items-center gap-2 rounded-xl px-3 py-2 text-xs font-black tracking-[0.08em] whitespace-nowrap uppercase transition-all ${
        active
          ? 'bg-accent-indigo/20 border-accent-indigo/40 border text-white shadow-sm'
          : 'text-text-dim hover:text-text-muted border border-transparent hover:bg-white/5'
      }`}
    >
      <i className={`fa-solid ${icon} ${active ? 'text-accent-indigo' : ''}`} />
      <span>{label}</span>
    </Link>
  );
}
