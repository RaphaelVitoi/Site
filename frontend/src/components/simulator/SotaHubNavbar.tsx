'use client';

import { ROUTES } from '@/constants/routes';
import Link from 'next/link';
import { usePathname } from 'next/navigation';

const SIMULATOR_HUB_LINKS = [
  { href: ROUTES.SIMULADOR, label: 'Simulador Mestre', icon: 'fa-calculator' },
  { href: ROUTES.SIMULADOR_AUDITOR, label: 'Auditor HH', icon: 'fa-magnifying-glass' },
  { href: ROUTES.SIMULADOR_DISTORCOES, label: 'Distorções ICM', icon: 'fa-atom' },
  { href: ROUTES.SIMULADOR_GTO, label: 'GTO/CFR', icon: 'fa-network-wired' },
  { href: ROUTES.SIMULADOR_CANONICO, label: 'Canônico', icon: 'fa-flask-vial' },
  { href: ROUTES.QUIZ, label: 'Quiz', icon: 'fa-circle-question' },
] as const;

/**
 * Hub de laboratórios (O6.4): uma fileira só, na régua do conteúdo abaixo.
 * Sem indicador de física flutuante nem espera de hidratação — renderiza já.
 */
export function SotaHubNavbar() {
  const pathname = usePathname();

  const isActive = (path: string) => pathname === path;

  return (
    <div className="sota-container sticky top-[calc(var(--header-height)+8px)] z-40 pt-2 pb-4">
      <div className="sota-glass-pill flex w-full items-center px-3 py-2.5">
        <nav aria-label="Navegação do hub de simulação" className="flex w-full flex-wrap items-center gap-2">
          {SIMULATOR_HUB_LINKS.map((item) => {
            const active = isActive(item.href);
            return (
              <Link
                key={item.href}
                href={item.href}
                aria-current={active ? 'page' : undefined}
                className={`inline-flex min-h-11 flex-1 basis-32 items-center justify-center rounded-full border px-4 py-2 text-[0.7rem] font-black tracking-widest uppercase transition-all ${
                  active
                    ? 'border-accent-indigo/50 bg-accent-indigo-surface text-white shadow-[inset_0_1px_0_rgba(255,255,255,0.2)]'
                    : 'text-text-muted border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
                }`}
              >
                <i className={`fa-solid ${item.icon} mr-2`} aria-hidden="true" />
                {item.label}
                {item.href === ROUTES.SIMULADOR && <span className="sr-only">(comece aqui)</span>}
              </Link>
            );
          })}
        </nav>
      </div>
    </div>
  );
}
