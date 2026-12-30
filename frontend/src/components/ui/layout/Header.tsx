'use client';

import { ROUTES } from '@/constants/routes';
import BrandMark from '@/components/ui/layout/BrandMark';
import { ReadingProgressBar } from '@/components/ui/layout/ReadingProgressBar';
import { isReadingContentPage } from '@/lib/surface';
import { useSurface } from '@/components/ui/layout/SurfaceContext';
import { fetchJson } from '@/lib/client-fetch';
import { signOut, useSession } from 'next-auth/react';
import { HeaderAuthAction } from '@/components/ui/layout/HeaderAuthAction';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import React, { useEffect, useRef, useState } from 'react';

export interface SubmenuItem {
  label: string;
  href: string;
  icon: string;
}

export interface NavItem {
  label: string;
  href: string;
  icon?: string;
  submenu?: SubmenuItem[];
}

function getNavLinkClass(isLightPage: boolean, isActive: boolean): string {
  if (isLightPage) {
    return isActive
      ? 'text-[var(--color-light-text-main)] drop-shadow-[0_0_12px_rgba(0,0,0,0.05)]'
      : 'text-[var(--color-light-text-muted)] hover:text-[var(--color-light-text-main)]';
  }
  return isActive ? 'text-white drop-shadow-[0_0_12px_rgba(255,255,255,0.4)]' : 'text-text-muted hover:text-white';
}

function getHeaderBgClass(scrolled: boolean, isLightPage: boolean): string {
  if (!scrolled) {
    return isLightPage
      ? 'py-6 bg-[var(--color-light-canvas)] border-b border-[var(--color-light-border)]'
      : 'py-6 bg-bg-base border-b border-white/10';
  }
  if (isLightPage) {
    return 'py-3 bg-[var(--color-light-surface)] backdrop-blur-3xl border-b border-[var(--color-light-border)] shadow-[0_4px_30px_rgba(0,0,0,0.03)]';
  }
  return 'py-3 bg-bg-base backdrop-blur-3xl border-b border-white/10 shadow-[0_4px_30px_rgba(0,0,0,0.5)]';
}

const NAV_ITEMS: NavItem[] = [
  {
    label: 'Aulas',
    href: ROUTES.AULAS.INDEX,
    submenu: [
      {
        label: 'Mapa de Aulas',
        href: ROUTES.AULAS.INDEX,
        icon: 'fa-compass',
      },
      {
        label: 'Masterclass',
        href: ROUTES.AULAS.MASTERCLASS,
        icon: 'fa-graduation-cap',
      },
      { label: 'Pós-Flop', href: ROUTES.AULAS.POS_FLOP, icon: 'fa-microchip' },
      {
        label: 'Leitura ICM',
        href: ROUTES.AULAS.LEITURA_ICM,
        icon: 'fa-book-open-reader',
      },
      {
        label: 'Conceitos ICM',
        href: ROUTES.AULAS.CONCEITOS,
        icon: 'fa-scale-unbalanced',
      },
    ],
  },
  {
    label: 'Motores',
    href: ROUTES.SIMULADOR,
    submenu: [
      {
        label: 'Simulador Mestre',
        href: ROUTES.SIMULADOR,
        icon: 'fa-calculator',
      },
      {
        label: 'Auditor HH (Live)',
        href: ROUTES.SIMULADOR_AUDITOR,
        icon: 'fa-magnifying-glass',
      },
      {
        label: 'Distorções ICM',
        href: ROUTES.SIMULADOR_DISTORCOES,
        icon: 'fa-atom',
      },
      {
        label: 'Laboratório GTO / CFR',
        href: ROUTES.SIMULADOR_GTO,
        icon: 'fa-network-wired',
      },
      {
        label: 'Laboratório Canônico',
        href: ROUTES.SIMULADOR_CANONICO,
        icon: 'fa-flask-vial',
      },
      {
        label: 'Quiz de Estratégia',
        href: ROUTES.QUIZ,
        icon: 'fa-circle-question',
      },
    ],
  },
  {
    label: 'Biblioteca',
    href: ROUTES.BIBLIOTECA,
    submenu: [
      {
        label: 'Enciclopédia PMev',
        href: ROUTES.ENCICLOPEDIA,
        icon: 'fa-book-journal-whills',
      },
      {
        label: 'Benchmark PMev (PT/EN)',
        href: ROUTES.BENCHMARK_PMEV,
        icon: 'fa-chart-column',
      },
      {
        label: 'Downward Drift',
        href: ROUTES.LIBRARY.DOWNWARD_DRIFT,
        icon: 'fa-chart-line',
      },
      {
        label: 'Smart Sniper',
        href: ROUTES.LIBRARY.SMART_SNIPER,
        icon: 'fa-crosshairs',
      },
      {
        label: 'Estado da Arte',
        href: ROUTES.LIBRARY.ESTADO_DA_ARTE,
        icon: 'fa-layer-group',
      },
      { label: 'Todos Artefatos', href: ROUTES.BIBLIOTECA, icon: 'fa-atom' },
    ],
  },
  {
    label: 'Inteligência',
    href: ROUTES.TEMPLO.INDEX,
    submenu: [
      {
        label: 'Hub do Templo',
        href: ROUTES.TEMPLO.INDEX,
        icon: 'fa-compass',
      },
      {
        label: 'Panóptico (EV)',
        href: ROUTES.TEMPLO.ANALYTICS,
        icon: 'fa-chart-pie',
      },
      {
        label: 'Telemetria (AGN)',
        href: ROUTES.DASHBOARD,
        icon: 'fa-satellite-dish',
      },
      {
        label: 'Documentos (Files)',
        href: ROUTES.DASHBOARD_FILES,
        icon: 'fa-folder-open',
      },
      { label: 'Oráculo (Gemma)', href: ROUTES.TEMPLO.GEMMA, icon: 'fa-brain' },
      { label: 'Laya S1 (Solvers)', href: ROUTES.TEMPLO.LAYA, icon: 'fa-microchip' },
      { label: 'Mente Coletiva (RAG)', href: ROUTES.TEMPLO.MENTE_COLETIVA, icon: 'fa-brain' },
      { label: 'Cascata S1 (A/B)', href: ROUTES.TEMPLO.S1_CASCADE, icon: 'fa-tower-broadcast' },
    ],
  },
  {
    label: 'Autor',
    href: ROUTES.QUEM_SOU,
    icon: 'fa-user-astronaut',
  },
];

/**
 * Itens de navegação visíveis: o grupo Inteligência (/templo*, /dashboard*)
 * é a porta da área do operador — sem sessão, anunciar o menu só produz
 * bounce para /login?motivo=restrito. Com sessão, o proxy decide o acesso.
 */
function visibleNavItems(hasSession: boolean): NavItem[] {
  if (hasSession) return NAV_ITEMS;
  return NAV_ITEMS.filter((item) => item.href !== ROUTES.TEMPLO.INDEX);
}

const HEADER_STRINGS = {
  motorIcm: 'Simulador Mestre',
  author: 'O Autor',
  brandTitle: 'POKER',
  brandSubtitle: 'RACIONAL',
  tagline: 'Nexus · SOTA v8.0 GOLD',
  openMenu: 'Abrir Menu',
  closeMenu: 'Fechar menu',
  oracleOnline: 'Oráculo Online',
  oracleOffline: 'Oráculo Offline',
};

function useHeaderState() {
  const [mobileOpen, setMobileOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const [activeSubmenu, setActiveSubmenu] = useState<string | null>(null);
  const [gemmaOnline, setGemmaOnline] = useState(false);
  const pathname = usePathname();
  const { data: session, status: sessionStatus } = useSession();

  const isLightPage = useSurface() === 'editorial';
  const isContentPage = isReadingContentPage(pathname);

  // /api/v1/gemma exige sessao: sem ela a sonda so produz 401 a cada 30 s.
  const shouldCheckGemma = Boolean(session);

  useEffect(() => {
    if (!shouldCheckGemma) {
      setGemmaOnline(false);
      return;
    }

    let activeController: AbortController | null = null;
    const checkGemma = () => {
      if (typeof document !== 'undefined' && document.visibilityState !== 'visible') {
        return;
      }
      activeController?.abort();
      const controller = new AbortController();
      activeController = controller;

      void fetchJson<{ online?: boolean }>('/api/v1/gemma', {
        signal: controller.signal,
        timeoutMs: 3_000,
      })
        .then((data) => {
          if (!controller.signal.aborted) {
            setGemmaOnline(Boolean(data?.online));
          }
        })
        .catch(() => {
          if (!controller.signal.aborted) {
            setGemmaOnline(false);
          }
        });
    };

    const handleVisibility = () => {
      if (document.visibilityState === 'visible') {
        checkGemma();
      }
    };

    checkGemma();
    const intervalId = setInterval(checkGemma, 30_000);
    if (typeof document !== 'undefined') {
      document.addEventListener('visibilitychange', handleVisibility);
    }

    return () => {
      clearInterval(intervalId);
      activeController?.abort();
      if (typeof document !== 'undefined') {
        document.removeEventListener('visibilitychange', handleVisibility);
      }
    };
  }, [shouldCheckGemma]);

  useEffect(() => {
    if (!activeSubmenu) return;
    const handleEscape = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        setActiveSubmenu(null);
      }
    };
    window.addEventListener('keydown', handleEscape);
    return () => {
      window.removeEventListener('keydown', handleEscape);
    };
  }, [activeSubmenu]);

  useEffect(() => {
    const handleScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener('scroll', handleScroll, { passive: true });
    return () => {
      window.removeEventListener('scroll', handleScroll);
    };
  }, []);

  return {
    mobileOpen,
    setMobileOpen,
    closeMobile: () => setMobileOpen(false),
    scrolled,
    activeSubmenu,
    setActiveSubmenu,
    gemmaOnline,
    pathname,
    isLightPage,
    isContentPage,
    // O menu Inteligência aponta para a área do operador (/templo,
    // /dashboard): anônimo não o vê (auditoria de routing 2026-12-09).
    // 'loading' conta como visível para não piscar o menu a cada navegação;
    // a autorização real continua no proxy (sessão + e-mail de operador).
    hasSession: sessionStatus !== 'unauthenticated',
  };
}

const HeaderBrand: React.FC<{ isLightPage: boolean; gemmaOnline: boolean }> = ({ isLightPage, gemmaOnline }) => {
  const logoContainerClass = isLightPage
    ? 'relative flex h-9 w-9 xl:h-10 xl:w-10 items-center justify-center overflow-hidden rounded-xl bg-black/5 border border-black/10 backdrop-blur-md shadow-[0_0_20px_rgba(0,0,0,0.01)] transition-all duration-700 group-hover:border-black/20 group-hover:shadow-[0_0_30px_rgba(0,0,0,0.04)]'
    : 'relative flex h-9 w-9 xl:h-10 xl:w-10 items-center justify-center overflow-hidden rounded-xl bg-black/20 border border-white/10 backdrop-blur-md shadow-[0_0_20px_rgba(255,255,255,0.03)] transition-all duration-700 group-hover:border-amber-500/30 group-hover:shadow-[0_0_30px_rgba(212,175,55,0.15)]';

  return (
    <Link
      href={ROUTES.HOME}
      className="group focus-visible:ring-accent-indigo relative flex min-h-11 items-center gap-2 rounded-xl focus:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 xl:gap-3"
    >
      <div className={logoContainerClass}>
        <div
          className={`absolute inset-0 bg-linear-to-br ${
            isLightPage ? 'from-black/5' : 'from-amber-500/10'
          } to-transparent opacity-0 transition-opacity duration-700 group-hover:opacity-100`}
        />
        <BrandMark
          size={20}
          className={`relative z-10 transition-transform duration-500 group-hover:scale-105 ${
            isLightPage ? 'text-light-text-main' : 'text-white group-hover:text-amber-300'
          }`}
        />
      </div>
      <div className="flex flex-col justify-center">
        <div className="flex items-center gap-2">
          <span
            className={`text-[1.1rem] font-black tracking-tighter xl:text-[1.2rem] ${
              isLightPage ? 'text-light-text-main' : 'text-white'
            } leading-none transition-all duration-500`}
          >
            {HEADER_STRINGS.brandTitle}{' '}
            <span
              className={`font-light ${
                isLightPage ? 'text-light-text-muted' : 'text-text-muted'
              } ml-0.5 tracking-[0.18em] transition-colors duration-500 xl:tracking-[0.2em]`}
            >
              {HEADER_STRINGS.brandSubtitle}
            </span>
          </span>
          <div
            className={`h-1.5 w-1.5 rounded-full ${
              gemmaOnline
                ? 'bg-accent-emerald animate-pulse shadow-[0_0_12px_var(--color-accent-emerald)]'
                : 'bg-rose-500/40'
            }`}
            title={gemmaOnline ? HEADER_STRINGS.oracleOnline : HEADER_STRINGS.oracleOffline}
          />
        </div>
        <span
          className={`text-[0.65rem] font-black tracking-[0.2em] uppercase xl:text-[0.7rem] xl:tracking-[0.35em] ${
            isLightPage ? 'text-light-text-accent' : 'text-accent-indigo-light'
          } mt-1.5 leading-none transition-all duration-500 xl:mt-2`}
        >
          {HEADER_STRINGS.tagline}
        </span>
      </div>
    </Link>
  );
};

const HeaderDesktopNav: React.FC<{
  pathname: string;
  isLightPage: boolean;
  activeSubmenu: string | null;
  setActiveSubmenu: (label: string | null) => void;
  hasSession: boolean;
}> = ({ pathname, isLightPage, activeSubmenu, setActiveSubmenu, hasSession }) => {
  const menuPillClass = isLightPage
    ? 'flex items-center p-1 xl:p-1.5 bg-light-surface border border-light-border rounded-full gap-1 xl:gap-1.5 backdrop-blur-2xl shadow-[0_4px_20px_rgba(0,0,0,0.01)]'
    : 'flex items-center p-1 xl:p-1.5 sota-glass-pill gap-1 xl:gap-1.5 backdrop-blur-2xl';

  const activeIndicatorBg = isLightPage
    ? 'absolute inset-0 bg-[#0D0C0A]/5 rounded-full'
    : 'absolute inset-0 bg-white/10 rounded-full shadow-[inset_0_1px_0_rgba(255,255,255,0.2)]';

  const submenuCardClass = isLightPage
    ? 'bg-light-surface border border-light-border rounded-2xl shadow-xl p-2.5 flex flex-col gap-1 overflow-hidden relative'
    : 'bg-bg-deep/95 backdrop-blur-2xl border border-white/10 rounded-2xl shadow-2xl p-2.5 flex flex-col gap-1 overflow-hidden relative';

  const firstItemRefs = useRef(new Map<string, HTMLAnchorElement | null>());
  const itemRefs = useRef(new Map<string, HTMLLIElement | null>());
  const focusFirstSubmenuItem = (label: string) => {
    firstItemRefs.current.get(label)?.focus();
  };
  // S6847: handlers vivem nos elementos interativos (trigger e itens do
  // submenu); o <li> estrutural nao recebe mouse/teclado. A raiz do item e
  // localizada via closest apenas para decidir permanencia do painel.
  const navItemRoot = (el: HTMLElement) => el.closest('li');
  const isInsideNavItem = (el: HTMLElement, node: EventTarget | null) =>
    node instanceof Node && (navItemRoot(el)?.contains(node) ?? false);
  const closeOnLeaveItem = (e: React.MouseEvent<HTMLAnchorElement>) => {
    if (isInsideNavItem(e.currentTarget, e.relatedTarget)) return;
    if (!navItemRoot(e.currentTarget)?.contains(document.activeElement)) {
      setActiveSubmenu(null);
    }
  };
  const closeOnBlurToOutside = (e: React.FocusEvent<HTMLAnchorElement>) => {
    if (!isInsideNavItem(e.currentTarget, e.relatedTarget)) {
      setActiveSubmenu(null);
    }
  };
  // A ponte pt-4 do painel e regiao nao interativa: a saida lateral por
  // ela nao passa por trigger/itens e nao disparava mouseLeave util.
  // Com o painel aberto, pointermove para fora da raiz do item (e sem
  // foco dentro) fecha em qualquer pagina que monte este Header.
  useEffect(() => {
    if (!activeSubmenu) return;
    const handlePointerMove = (e: PointerEvent) => {
      const root = itemRefs.current.get(activeSubmenu);
      if (!root) return;
      if (e.target instanceof Node && root.contains(e.target)) return;
      if (root.contains(document.activeElement)) return;
      setActiveSubmenu(null);
    };
    document.addEventListener('pointermove', handlePointerMove, { passive: true });
    return () => document.removeEventListener('pointermove', handlePointerMove);
  }, [activeSubmenu, setActiveSubmenu]);

  return (
    <nav aria-label="Navegação principal" className="hidden items-center justify-center justify-self-center lg:flex">
      <ul className={menuPillClass}>
        {visibleNavItems(hasSession).map((item) => {
          const isActive =
            pathname === item.href ||
            pathname.startsWith(`${item.href}/`) ||
            Boolean(item.submenu?.some((sub) => pathname === sub.href || pathname.startsWith(`${sub.href}/`)));

          return (
            <li
              key={item.label}
              className="group/nav relative"
              ref={(el) => {
                itemRefs.current.set(item.label, el);
              }}
            >
              <Link
                href={item.href}
                aria-current={isActive ? 'page' : undefined}
                aria-haspopup={item.submenu ? 'true' : undefined}
                aria-expanded={item.submenu ? activeSubmenu === item.label : undefined}
                onMouseEnter={() => setActiveSubmenu(item.submenu ? item.label : null)}
                onMouseLeave={closeOnLeaveItem}
                onFocus={() => setActiveSubmenu(item.submenu ? item.label : null)}
                onBlur={closeOnBlurToOutside}
                onKeyDown={(e) => {
                  if (e.key === 'Escape' && item.submenu) {
                    setActiveSubmenu(null);
                    return;
                  }
                  if (item.submenu && activeSubmenu !== item.label) {
                    if (e.key === 'Enter' || e.key === ' ' || e.key === 'ArrowDown') {
                      e.preventDefault();
                      setActiveSubmenu(item.label);
                      focusFirstSubmenuItem(item.label);
                    }
                  }
                }}
                className={`relative z-10 flex min-h-11 items-center gap-1.5 px-2.5 py-2 text-[0.65rem] font-black tracking-[0.12em] whitespace-nowrap uppercase transition-all duration-300 xl:gap-2 xl:px-4 xl:py-2.5 xl:text-[0.7rem] xl:tracking-[0.16em] ${getNavLinkClass(isLightPage, isActive)}`}
              >
                {item.label}
                {item.submenu && (
                  <i
                    className={`fa-solid fa-chevron-down text-[0.45rem] opacity-50 transition-transform duration-300 xl:text-[0.5rem] ${activeSubmenu === item.label ? 'rotate-180' : ''}`}
                  />
                )}
              </Link>

              {isActive && <div aria-hidden="true" className={activeIndicatorBg} />}

              {item.submenu && (
                <div
                  className={`sota-submenu-panel pointer-events-auto absolute top-full left-1/2 z-50 w-64 -translate-x-1/2 pt-4 ${
                    activeSubmenu === item.label ? 'block' : 'hidden'
                  }`}
                >
                  <div className={submenuCardClass}>
                    <div
                      className={`absolute inset-0 bg-linear-to-br ${
                        isLightPage ? 'from-[#B09460]/5' : 'from-accent-indigo/5'
                      } pointer-events-none to-transparent`}
                    />
                    {item.submenu.map((sub, subIndex) => {
                      const isSubActive = pathname === sub.href;
                      const activeSubClass = isLightPage
                        ? 'border border-[#B09460]/35 bg-[#B09460]/10'
                        : 'border border-accent-indigo/35 bg-accent-indigo/15';
                      const inactiveSubClass = isLightPage
                        ? 'border border-transparent hover:bg-black/5'
                        : 'border border-transparent hover:bg-white/5';

                      return (
                        <Link
                          key={sub.href}
                          ref={(el) => {
                            if (subIndex === 0) firstItemRefs.current.set(item.label, el);
                          }}
                          href={sub.href}
                          aria-current={isSubActive ? 'page' : undefined}
                          onMouseEnter={() => setActiveSubmenu(item.label)}
                          onMouseLeave={closeOnLeaveItem}
                          onFocus={() => setActiveSubmenu(item.label)}
                          onBlur={closeOnBlurToOutside}
                          onKeyDown={(e) => {
                            if (e.key === 'Escape') {
                              setActiveSubmenu(null);
                              navItemRoot(e.currentTarget)?.querySelector<HTMLElement>(':scope > a')?.focus();
                            }
                          }}
                          onClick={() => setActiveSubmenu(null)}
                          className={`group/sub flex items-center gap-3 rounded-xl px-4 py-3 transition-all ${
                            isSubActive ? activeSubClass : inactiveSubClass
                          }`}
                        >
                          <div
                            className={`flex h-8 w-8 items-center justify-center rounded-lg transition-all ${
                              isLightPage
                                ? 'border border-black/5 bg-black/5 group-hover/sub:border-[#B09460]/20 group-hover/sub:bg-[#B09460]/10'
                                : 'group-hover/sub:bg-accent-indigo/10 group-hover/sub:border-accent-indigo/20 border border-white/5 bg-white/5'
                            }`}
                          >
                            <i
                              aria-hidden="true"
                              className={`fa-solid ${sub.icon} ${
                                isLightPage
                                  ? 'text-light-text-muted group-hover/sub:text-light-text-accent text-xs'
                                  : 'text-text-muted group-hover/sub:text-accent-indigo-light text-xs'
                              }`}
                            />
                          </div>
                          <span
                            className={`text-[0.65rem] font-bold tracking-widest uppercase transition-colors ${
                              isLightPage
                                ? 'text-light-text-muted group-hover/sub:text-light-text-main'
                                : 'text-text-muted group-hover/sub:text-white'
                            }`}
                          >
                            {sub.label}
                          </span>
                        </Link>
                      );
                    })}
                  </div>
                </div>
              )}
            </li>
          );
        })}
      </ul>
    </nav>
  );
};

function getMobileDirectLinkClass(isActive: boolean, isLightPage: boolean): string {
  if (isActive) {
    return isLightPage
      ? 'text-light-text-main border-l-2 border-[#B09460] pl-2.5'
      : 'border-accent-indigo border-l-2 pl-2.5 text-white';
  }
  return isLightPage ? 'text-light-text-muted hover:text-light-text-main' : 'text-text-main hover:text-white';
}

function MobileNavItemRow({
  item,
  pathname,
  isLightPage,
  onClose,
}: Readonly<{
  item: NavItem;
  pathname: string;
  isLightPage: boolean;
  onClose: () => void;
}>) {
  const activeBorder = isLightPage
    ? 'border-l-2 border-[#B09460] pl-2.5 text-light-text-main'
    : 'border-l-2 border-accent-indigo pl-2.5 text-white';
  const inactiveColor = isLightPage
    ? 'text-light-text-muted hover:text-light-text-main'
    : 'text-text-main hover:text-white';

  return (
    <div className="flex flex-col gap-3">
      <span
        className={`border-b pb-2 text-[0.65rem] font-black tracking-[0.25em] uppercase ${
          isLightPage ? 'text-light-text-accent border-black/5' : 'text-accent-indigo border-white/5'
        }`}
      >
        {item.label}
      </span>
      {item.submenu ? (
        <div className="flex flex-col gap-2 pl-2">
          {item.submenu.map((sub) => {
            const isSubActive = pathname === sub.href;
            return (
              <Link
                key={sub.href}
                href={sub.href}
                aria-current={isSubActive ? 'page' : undefined}
                onClick={onClose}
                className={`flex min-h-11 items-center gap-4 py-3 text-sm font-bold transition-colors ${
                  isSubActive ? activeBorder : inactiveColor
                }`}
              >
                <i
                  aria-hidden="true"
                  className={`fa-solid ${sub.icon} ${isLightPage ? 'text-light-text-muted' : 'text-text-darker'} w-5`}
                />
                {sub.label}
              </Link>
            );
          })}
        </div>
      ) : (
        <Link
          href={item.href}
          aria-current={pathname === item.href ? 'page' : undefined}
          onClick={onClose}
          className={`flex items-center gap-4 py-1 pl-2 min-h-11 text-sm font-bold transition-colors ${getMobileDirectLinkClass(
            pathname === item.href,
            isLightPage,
          )}`}
        >
          <i
            aria-hidden="true"
            className={`fa-solid ${item.icon ?? 'fa-circle'} w-5 ${
              item.icon ? '' : 'text-[0.3rem]'
            } ${isLightPage ? 'text-[#B09460]/70' : 'text-accent-indigo/70'}`}
          />
          {item.label}
        </Link>
      )}
    </div>
  );
}

const HeaderMobileDrawer: React.FC<{
  isOpen: boolean;
  isLightPage: boolean;
  pathname: string;
  onClose: () => void;
}> = ({ isOpen, isLightPage, pathname, onClose }) => {
  const dialogRef = React.useRef<HTMLDialogElement>(null);
  const { data: session, status } = useSession();

  React.useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return;
    if (isOpen) {
      if (typeof dialog.showModal === 'function') {
        if (!dialog.open) dialog.showModal();
      } else {
        dialog.setAttribute('open', '');
      }
      return;
    }
    if (typeof dialog.close === 'function') {
      if (dialog.open) dialog.close();
    } else {
      dialog.removeAttribute('open');
    }
  }, [isOpen]);

  React.useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog || !isOpen || typeof HTMLDialogElement === 'undefined') return;
    if ('closedBy' in HTMLDialogElement.prototype) return;

    const isOutside = (e: PointerEvent) => {
      const r = dialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };
    let pressedOutside = false;
    const onPointerDown = (e: PointerEvent) => {
      pressedOutside = isOutside(e);
    };
    const onPointerUp = (e: PointerEvent) => {
      if (pressedOutside && isOutside(e)) {
        onClose();
      }
    };
    dialog.addEventListener('pointerdown', onPointerDown);
    dialog.addEventListener('pointerup', onPointerUp);
    return () => {
      dialog.removeEventListener('pointerdown', onPointerDown);
      dialog.removeEventListener('pointerup', onPointerUp);
    };
  }, [isOpen, onClose]);

  return (
    <dialog
      ref={dialogRef}
      id="mobile-nav-drawer"
      aria-label="Menu principal de navegação"
      onCancel={(e) => {
        e.preventDefault();
        onClose();
      }}
      onClose={onClose}
      {...({ closedby: 'any' } as Record<string, string>)}
      className={`sota-scroll-inner sota-drawer-panel fixed inset-y-0 right-0 left-auto m-0 h-dvh max-h-none w-[85vw] max-w-sm flex-col overflow-y-auto border-l px-8 pt-24 pb-8 shadow-2xl transition-colors duration-300 open:flex lg:open:hidden ${
        isLightPage ? 'border-light-border bg-light-surface' : 'bg-bg-deep border-white/10'
      }`}
    >
      <button
        type="button"
        autoFocus
        className={`focus-visible:ring-accent-indigo absolute top-6 right-6 flex h-11 w-11 items-center justify-center rounded-xl transition-all focus:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 ${
          isLightPage
            ? 'text-light-text-muted hover:text-light-text-main border border-black/10 bg-black/5 hover:bg-black/10'
            : 'text-text-muted border border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
        }`}
        onClick={onClose}
        aria-label={HEADER_STRINGS.closeMenu}
      >
        <i className="fa-solid fa-xmark text-xl" />
      </button>

      <nav aria-label="Menu móvel" className="flex flex-col gap-8">
        {visibleNavItems(status !== 'unauthenticated').map((item) => (
          <MobileNavItemRow
            key={item.label}
            item={item}
            pathname={pathname}
            isLightPage={isLightPage}
            onClose={onClose}
          />
        ))}
      </nav>

      <div className={`mt-auto border-t pt-8 ${isLightPage ? 'border-black/5' : 'border-white/5'}`}>
        {status !== 'loading' &&
          (session ? (
            <button
              type="button"
              onClick={() => {
                onClose();
                void signOut({ redirectTo: ROUTES.HOME });
              }}
              className={`flex items-center gap-4 min-h-11 text-xs font-black tracking-widest uppercase transition-colors ${
                isLightPage ? 'text-light-text-muted hover:text-light-text-main' : 'text-text-muted hover:text-white'
              }`}
            >
              <i
                aria-hidden="true"
                className={`fa-solid fa-user-check ${isLightPage ? 'text-[#B09460]' : 'text-accent-emerald'}`}
              />{' '}
              Sair da Sessão
            </button>
          ) : (
            <Link
              href={ROUTES.AUTH.LOGIN}
              onClick={onClose}
              className={`flex items-center gap-4 min-h-11 text-xs font-black tracking-widest uppercase transition-colors ${
                isLightPage ? 'text-light-text-muted hover:text-light-text-main' : 'text-text-muted hover:text-white'
              }`}
            >
              <i
                aria-hidden="true"
                className={`fa-solid fa-right-to-bracket ${isLightPage ? 'text-[#B09460]' : 'text-accent-indigo'}`}
              />{' '}
              Entrar
            </Link>
          ))}
      </div>
    </dialog>
  );
};

const Header: React.FC = () => {
  const {
    mobileOpen,
    setMobileOpen,
    closeMobile,
    scrolled,
    activeSubmenu,
    setActiveSubmenu,
    gemmaOnline,
    pathname,
    isLightPage,
    isContentPage,
    hasSession,
  } = useHeaderState();

  const isSimulatorPage = pathname === ROUTES.SIMULADOR;
  const headerBgClass = isSimulatorPage
    ? 'py-3 bg-bg-base/95 backdrop-blur-3xl border-b border-white/10 shadow-[0_4px_30px_rgba(0,0,0,0.35)]'
    : getHeaderBgClass(scrolled, isLightPage);

  const actionButtonClass = isLightPage
    ? 'hidden sm:flex min-h-11 relative group px-4 xl:px-7 py-2.5 xl:py-3 rounded-full overflow-hidden bg-light-text-main border border-light-text-main transition-all duration-700 hover:bg-[#2A2825] hover:shadow-[0_4px_20px_rgba(0,0,0,0.15)] active:scale-95'
    : 'hidden sm:flex min-h-11 relative group px-4 xl:px-7 py-2.5 xl:py-3 rounded-full overflow-hidden bg-accent-indigo/10 border border-accent-indigo/30 transition-all duration-700 hover:border-amber-500/40 hover:bg-accent-indigo/20 hover:shadow-[0_0_40px_rgba(99,102,241,0.4),inset_0_1px_0_rgba(255,255,255,0.2)] active:scale-95';

  return (
    <>
      {isContentPage && <ReadingProgressBar />}
      <header
        id="site-header"
        className={`fixed top-0 right-0 left-0 z-50 transition-all duration-500 ${headerBgClass}`}
      >
        <div className="sota-container flex items-center justify-between gap-4 lg:grid lg:grid-cols-[minmax(0,1fr)_auto_minmax(0,1fr)]">
          <div className="flex shrink-0 items-center justify-start justify-self-start">
            <HeaderBrand isLightPage={isLightPage} gemmaOnline={gemmaOnline} />
          </div>

          <HeaderDesktopNav
            pathname={pathname}
            isLightPage={isLightPage}
            activeSubmenu={activeSubmenu}
            setActiveSubmenu={setActiveSubmenu}
            hasSession={hasSession}
          />

          <div className="flex shrink-0 items-center justify-end gap-3 justify-self-end xl:gap-4">
            <HeaderAuthAction isLightPage={isLightPage} />
            {!isSimulatorPage && (
              <Link href={ROUTES.SIMULADOR} className={actionButtonClass}>
                <span
                  className={`relative text-[0.62rem] font-black tracking-[0.14em] uppercase transition-colors xl:text-[0.7rem] xl:tracking-[0.2em] ${
                    isLightPage ? 'text-[#FAFAF7]' : 'text-accent-indigo-light group-hover:text-white'
                  }`}
                >
                  {HEADER_STRINGS.motorIcm}
                </span>
              </Link>
            )}

            <button
              type="button"
              aria-expanded={mobileOpen}
              aria-controls="mobile-nav-drawer"
              className={`focus-visible:ring-accent-indigo flex h-11 w-11 items-center justify-center rounded-xl transition-all focus:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 lg:hidden ${
                isLightPage
                  ? 'text-light-text-muted hover:text-light-text-main border border-black/10 bg-black/5 hover:bg-black/10'
                  : 'text-text-muted border border-white/10 bg-white/5 hover:bg-white/10 hover:text-white'
              }`}
              onClick={() => setMobileOpen(true)}
              aria-label={HEADER_STRINGS.openMenu}
            >
              <i className="fa-solid fa-bars-staggered text-lg" />
            </button>
          </div>
        </div>
      </header>

      <HeaderMobileDrawer isOpen={mobileOpen} isLightPage={isLightPage} pathname={pathname} onClose={closeMobile} />
    </>
  );
};

export default Header;
