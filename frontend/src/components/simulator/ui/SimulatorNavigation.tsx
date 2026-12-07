/**
 * IDENTITY: Navegação de Ferramentas SOTA v7.0 GOLD
 * PATH: src/components/simulator/ui/SimulatorNavigation.tsx
 * ROLE: Orquestrador de visualização para as ferramentas do laboratório.
 */

import { useRef } from 'react';
import type { ActiveTool } from '../MasterSimulator';

interface SimulatorNavigationProps {
  readonly activeTool: ActiveTool;
  readonly onSelectTool: (tool: ActiveTool) => void;
}

export default function SimulatorNavigation({ activeTool, onSelectTool }: Readonly<SimulatorNavigationProps>) {
  const tabRefs = useRef<Array<HTMLButtonElement | null>>([]);
  const tools: {
    id: ActiveTool;
    label: string;
    icon: string;
    color: string;
  }[] = [
    {
      id: 'scenario',
      label: 'Cenário',
      icon: 'fa-chess-board',
      color: 'indigo',
    },
    {
      id: 'perspectiva',
      label: 'PMev',
      icon: 'fa-atom',
      color: 'emerald',
    },
    {
      id: 'calculator',
      label: 'Calculadora',
      icon: 'fa-calculator',
      color: 'sky',
    },
    {
      id: 'matchup',
      label: 'Matchups',
      icon: 'fa-people-arrows',
      color: 'violet',
    },
    {
      id: 'comparar',
      label: 'Radar',
      icon: 'fa-bullseye',
      color: 'indigo',
    },
    { id: 'posflop', label: 'Pós-Flop', icon: 'fa-layer-group', color: 'rose' },
    { id: 'cfr', label: 'CFR & IA', icon: 'fa-network-wired', color: 'rose' },
  ];

  return (
    <div
      role="tablist"
      aria-label="Ferramentas do simulador"
      className="no-scrollbar relative flex w-full max-w-full items-center justify-start gap-1.5 overflow-x-auto rounded-2xl border border-white/10 bg-slate-950/60 p-1.5 shadow-inner md:justify-between"
    >
      <div className="from-accent-indigo/5 pointer-events-none absolute inset-0 min-w-full bg-radial-[at_top_left] to-transparent" />

      {tools.map((t, index) => {
        const isActive = activeTool === t.id;

        return (
          <button
            type="button"
            key={t.id}
            onClick={() => onSelectTool(t.id)}
            id={`simulator-tab-${t.id}`}
            aria-controls="simulator-tool-panel"
            tabIndex={isActive ? 0 : -1}
            ref={(node) => {
              tabRefs.current[index] = node;
            }}
            onKeyDown={(event) => {
              let next: number;
              if (event.key === 'ArrowRight') next = (index + 1) % tools.length;
              else if (event.key === 'ArrowLeft') next = (index - 1 + tools.length) % tools.length;
              else if (event.key === 'Home') next = 0;
              else if (event.key === 'End') next = tools.length - 1;
              else return;
              event.preventDefault();
              const tool = tools.at(next);
              if (tool) onSelectTool(tool.id);
              tabRefs.current.at(next)?.focus();
            }}
            aria-selected={isActive}
            role="tab"
            className={`group/btn relative flex min-h-[44px] shrink-0 cursor-pointer items-center gap-2 rounded-xl px-2 py-2 text-[0.65rem] font-black tracking-[0.12em] uppercase transition-all duration-300 active:scale-95 sm:px-3 sm:text-[0.7rem] md:min-w-0 md:flex-1 ${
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
              className={`relative z-10 flex items-center justify-center transition-all duration-300 ${isActive ? 'scale-110' : 'opacity-50 group-hover/btn:opacity-90'}`}
            >
              <i className={`fa-solid ${t.icon} ${isActive ? 'text-accent-indigo text-glow-indigo' : ''}`} />
            </div>

            <span className="relative z-10">{t.label}</span>
          </button>
        );
      })}
    </div>
  );
}
