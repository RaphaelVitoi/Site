/**
 * IDENTITY: Navegação de Ferramentas SOTA v7.0 GOLD
 * PATH: src/components/simulator/ui/SimulatorNavigation.tsx
 * ROLE: Orquestrador de visualização para as ferramentas do laboratório.
 * M14 (Goldfish): abas agrupadas (Monte → Análise → Avançado) com
 * "comece aqui" no primeiro grupo — Progressive Disclosure do DESIGN no
 * lugar das 7 abas planas. O teclado (setas/Home/End) e o roving
 * tabindex seguem sobre a lista plana derivada dos grupos.
 * O agrupamento e apenas visual (separadores + flex): nada de
 * <fieldset> aqui — role group interposto quebra a propriedade
 * tablist->tab exigida pelo padrao de abas (axe aria-required-children/
 * aria-required-parent, critico; medido no gate WCAG do CI).
 */

import { Fragment, useRef } from 'react';
import type { ActiveTool } from '../MasterSimulator';

interface SimulatorNavigationProps {
  readonly activeTool: ActiveTool;
  readonly onSelectTool: (tool: ActiveTool) => void;
}

interface ToolDef {
  readonly id: ActiveTool;
  readonly label: string;
  readonly icon: string;
  readonly color: string;
  readonly ariaLabel?: string;
}

const TOOL_GROUPS: readonly {
  readonly id: string;
  readonly titulo: string;
  readonly tools: readonly ToolDef[];
}[] = [
  {
    id: 'monte',
    titulo: 'Monte (comece aqui)',
    tools: [
      {
        id: 'scenario',
        label: 'Cenário',
        icon: 'fa-chess-board',
        color: 'indigo',
        ariaLabel: 'Cenário — comece aqui: monte o spot',
      },
    ],
  },
  {
    id: 'analise',
    titulo: 'Análise',
    tools: [
      {
        id: 'perspectiva',
        label: 'PMev',
        icon: 'fa-atom',
        color: 'emerald',
        ariaLabel: 'PMev — Perspectiva Matemática',
      },
      {
        id: 'calculator',
        label: 'Calculadora',
        icon: 'fa-calculator',
        color: 'sky',
        ariaLabel: 'Calculadora de equidade',
      },
      { id: 'matchup', label: 'Matchups', icon: 'fa-people-arrows', color: 'violet' },
      { id: 'comparar', label: 'Radar', icon: 'fa-bullseye', color: 'indigo' },
    ],
  },
  {
    id: 'avancado',
    titulo: 'Avançado',
    tools: [
      { id: 'posflop', label: 'Pós-Flop', icon: 'fa-layer-group', color: 'rose' },
      { id: 'cfr', label: 'CFR & IA', icon: 'fa-network-wired', color: 'rose' },
    ],
  },
];

const ALL_TOOLS: readonly ToolDef[] = TOOL_GROUPS.flatMap((g) => g.tools);

export default function SimulatorNavigation({ activeTool, onSelectTool }: Readonly<SimulatorNavigationProps>) {
  const tabRefs = useRef<Array<HTMLButtonElement | null>>([]);
  let flatIndex = -1;

  const handleKeyDown = (event: React.KeyboardEvent, index: number) => {
    let next: number;
    if (event.key === 'ArrowRight') next = (index + 1) % ALL_TOOLS.length;
    else if (event.key === 'ArrowLeft') next = (index - 1 + ALL_TOOLS.length) % ALL_TOOLS.length;
    else if (event.key === 'Home') next = 0;
    else if (event.key === 'End') next = ALL_TOOLS.length - 1;
    else return;
    event.preventDefault();
    const tool = ALL_TOOLS.at(next);
    if (tool) onSelectTool(tool.id);
    tabRefs.current.at(next)?.focus();
  };

  return (
    <div
      role="tablist"
      aria-label="Ferramentas do simulador"
      className="no-scrollbar relative flex w-full max-w-full items-center justify-start gap-1.5 overflow-x-auto rounded-2xl border border-white/10 bg-slate-950/60 p-1.5 shadow-inner"
    >
      <div className="from-accent-indigo/5 pointer-events-none absolute inset-0 min-w-full bg-radial-[at_top_left] to-transparent" />

      {TOOL_GROUPS.map((group, groupIndex) => (
        <Fragment key={group.id}>
          {groupIndex > 0 && <div aria-hidden="true" className="h-6 w-px shrink-0 bg-white/10" />}
          <div
            style={{ flexGrow: group.tools.length }}
            className="relative z-10 flex min-w-0 items-center gap-1.5 md:basis-0"
          >
            <div className="flex min-w-0 flex-1 items-center gap-1.5">
              {group.tools.map((t) => {
                flatIndex += 1;
                const index = flatIndex;
                const isActive = activeTool === t.id;

                return (
                  <button
                    type="button"
                    key={t.id}
                    onClick={() => onSelectTool(t.id)}
                    id={`simulator-tab-${t.id}`}
                    aria-controls="simulator-tool-panel"
                    aria-label={t.ariaLabel ?? t.label}
                    tabIndex={isActive ? 0 : -1}
                    ref={(node) => {
                      tabRefs.current[index] = node;
                    }}
                    onKeyDown={(event) => handleKeyDown(event, index)}
                    aria-selected={isActive}
                    role="tab"
                    className={`group/btn relative flex min-h-11 min-w-11 shrink-0 cursor-pointer items-center justify-center gap-2 rounded-xl px-2 py-2 text-[0.65rem] font-black tracking-[0.12em] uppercase transition-all duration-300 active:scale-95 sm:px-3 sm:text-[0.7rem] md:min-w-0 md:flex-1 md:basis-0 ${
                      isActive ? 'text-white' : 'text-text-dim hover:text-text-muted hover:bg-white/5'
                    }`}
                  >
                    {isActive && (
                      <div
                        aria-hidden="true"
                        className="sota-enter-fade bg-accent-indigo/20 border-accent-indigo/40 absolute inset-0 rounded-xl border shadow-lg shadow-indigo-500/10"
                      />
                    )}

                    <div
                      className={`relative z-10 flex shrink-0 items-center justify-center transition-all duration-300 ${isActive ? 'scale-110' : 'opacity-50 group-hover/btn:opacity-90'}`}
                    >
                      <i className={`fa-solid ${t.icon} ${isActive ? 'text-accent-indigo text-glow-indigo' : ''}`} />
                    </div>

                    <span className="relative z-10 hidden whitespace-nowrap lg:inline">{t.label}</span>
                  </button>
                );
              })}
            </div>
          </div>
        </Fragment>
      ))}
    </div>
  );
}
