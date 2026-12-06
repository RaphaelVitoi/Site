'use client';

import type { ReferencePointStatus } from '../../lib/perspectiva';
import { ROUTES } from '@/constants/routes';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useSotaSync } from './hooks/useSotaSync';

const SIMULATOR_HUB_LINKS = [
  { href: ROUTES.SIMULADOR, label: 'Motor Mestre', icon: 'fa-calculator' },
  { href: ROUTES.SIMULADOR_DISTORCOES, label: 'Distorções ICM', icon: 'fa-atom' },
  { href: ROUTES.SIMULADOR_GTO, label: 'Laboratório CFR', icon: 'fa-network-wired' },
  { href: ROUTES.SIMULADOR_CANONICO, label: 'Lab Canônico', icon: 'fa-flask-vial' },
  { href: ROUTES.QUIZ, label: 'Quiz SOTA', icon: 'fa-circle-question' },
] as const;

export function SotaHubNavbar() {
  const pathname = usePathname();
  const { physics, updatePhysics, isHydrated } = useSotaSync();

  if (!isHydrated) return null;

  const isActive = (path: string) => pathname === path;

  return (
    <div className="sticky top-24 z-40 mx-auto w-full max-w-6xl px-4 pt-2 pb-4 sm:px-6">
      <div className="sota-glass-pill flex w-full flex-col items-center justify-between gap-4 px-5 py-3 lg:flex-row">
        {/* Navigation Links */}
        <nav
          aria-label="Navegação do hub de simulação"
          className="flex w-full flex-wrap items-center justify-center gap-2 lg:w-auto"
        >
          {SIMULATOR_HUB_LINKS.map((item) => {
            const active = isActive(item.href);
            return (
              <Link
                key={item.href}
                href={item.href}
                aria-current={active ? 'page' : undefined}
                className={`rounded-full border px-4 py-2 text-[0.65rem] font-black tracking-widest uppercase transition-all ${
                  active
                    ? 'border-accent-indigo/50 bg-accent-indigo-surface text-white shadow-[inset_0_1px_0_rgba(255,255,255,0.2)]'
                    : 'text-text-muted border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
                }`}
              >
                <i className={`fa-solid ${item.icon} mr-2`} aria-hidden="true" />
                {item.label}
              </Link>
            );
          })}
        </nav>

        {/* Global Physics State Indicator */}
        <div className="text-text-muted mt-2 flex w-full flex-wrap items-center justify-center gap-x-4 gap-y-2 rounded-3xl border border-white/10 bg-black/60 px-5 py-2 font-mono text-xs shadow-inner backdrop-blur-md lg:mt-0 lg:w-auto">
          <div className="flex items-center gap-2">
            <span className="text-accent-emerald text-[0.65rem] font-black tracking-widest uppercase">Hero:</span>{' '}
            <span className="font-mono font-bold text-white">{physics.heroStack}bb</span>
          </div>
          <div className="hidden h-4 w-px bg-white/20 sm:block"></div>
          <div className="flex items-center gap-2">
            <span className="text-accent-indigo-light text-[0.65rem] font-black tracking-widest uppercase">Pote:</span>{' '}
            <span className="font-mono font-bold text-white">{physics.pot}bb</span>
          </div>
          <div className="hidden h-4 w-px bg-white/20 sm:block"></div>
          <div className="flex items-center gap-2">
            <span
              className={
                physics.position === 'IP'
                  ? 'text-accent-emerald text-[0.65rem] font-black tracking-widest uppercase'
                  : 'text-accent-danger text-[0.65rem] font-black tracking-widest uppercase'
              }
            >
              {physics.position}
            </span>
          </div>
          <div className="hidden h-4 w-px bg-white/20 sm:block"></div>
          <div className="flex items-center gap-2">
            <select
              className="text-accent-amber hover:text-accent-gold cursor-pointer border-none bg-transparent text-[0.65rem] font-black tracking-widest uppercase transition-colors focus:outline-none"
              title="Status de Referência"
              aria-label="Status de Referência"
              value={physics.referenceStatus}
              onChange={(e) =>
                updatePhysics({
                  referenceStatus: e.target.value as ReferencePointStatus,
                })
              }
            >
              <option value="baseline" className="bg-bg-deep text-white">
                Baseline (EV)
              </option>
              <option value="tilt" className="bg-bg-deep text-white">
                Stuck / Tilt
              </option>
              <option value="protecting" className="bg-bg-deep text-white">
                Protecting Win
              </option>
              <option value="bubble" className="bg-bg-deep text-white">
                Bubble Survival
              </option>
            </select>
          </div>
        </div>
      </div>
    </div>
  );
}
