'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { ROUTES } from '@/constants/routes';

const TEMPLO_HUB_LINKS = [
  { href: ROUTES.TEMPLO.INDEX, label: 'Hub Templo', icon: 'fa-compass' },
  { href: ROUTES.TEMPLO.ANALYTICS, label: 'Panóptico (EV)', icon: 'fa-chart-pie' },
  { href: ROUTES.TEMPLO.GEMMA, label: 'Oráculo (Gemma)', icon: 'fa-brain' },
  { href: ROUTES.TEMPLO.LAYA, label: 'Laya S1', icon: 'fa-microchip' },
  { href: ROUTES.TEMPLO.MENTE_COLETIVA, label: 'Mente Coletiva', icon: 'fa-brain' },
  { href: ROUTES.TEMPLO.S1_CASCADE, label: 'Cascata S1', icon: 'fa-tower-broadcast' },
  { href: ROUTES.DASHBOARD, label: 'Telemetria AGN', icon: 'fa-satellite-dish' },
  { href: ROUTES.DASHBOARD_FILES, label: 'Documentos', icon: 'fa-folder-open' },
] as const;

export function TemploHubNavbar() {
  const pathname = usePathname();

  return (
    <div className="sota-container relative z-20 -mt-6 mb-16">
      <nav
        aria-label="Navegação do Templo e Operações"
        className="sota-glass-pill flex flex-wrap items-center justify-center gap-2 px-4 py-2.5"
      >
        {TEMPLO_HUB_LINKS.map((item) => {
          const active = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              aria-current={active ? 'page' : undefined}
              className={`flex items-center gap-2 rounded-full border px-3.5 py-1.5 text-[0.65rem] font-black tracking-widest uppercase transition-all ${
                active
                  ? 'border-accent-indigo/50 bg-accent-indigo/20 text-white shadow-[inset_0_1px_0_rgba(255,255,255,0.2)]'
                  : 'text-text-muted border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
              }`}
            >
              <i className={`fa-solid ${item.icon} text-[0.65rem]`} aria-hidden="true" />
              <span>{item.label}</span>
            </Link>
          );
        })}
      </nav>
    </div>
  );
}
