import { useCallback, useMemo, useState } from 'react';
import { SCENARIOS } from '../solver/scenarios';
import type { Scenario } from '../solver/types';

export const WORKSPACE_TABS = ['laboratorio', 'dashboard', 'referencial', 'lente'] as const;
export type WorkspaceTab = (typeof WORKSPACE_TABS)[number];

export type SimulatorQuery = {
  tab: WorkspaceTab | null;
  scenarioId: string | null;
};

/**
 * Le `?tab=` e `?cenario=` da URL com fallback seguro: valor desconhecido vira
 * `null` e o chamador mantem o padrao (mesmo padrao client-side de
 * `biblioteca/page.tsx`, que valida `?categoria=` contra o catalogo).
 */
export function parseSimulatorQuery(search: string, scenarioIds: readonly string[]): SimulatorQuery {
  const params = new URLSearchParams(search);
  const tabParam = params.get('tab');
  const tab =
    tabParam && (WORKSPACE_TABS as readonly string[]).includes(tabParam) ? (tabParam as WorkspaceTab) : null;
  const scenarioParam = params.get('cenario');
  const scenarioId = scenarioParam && scenarioIds.includes(scenarioParam) ? scenarioParam : null;
  return { tab, scenarioId };
}

/**
 * Atlas de cenários do simulador: publicados no banco (`IcmScenario`,
 * via `lib/dbScenarioMapper.ts`) primeiro, fixtures TS depois —
 * deduplicados por `id` (slug). Sem banco, o comportamento é o histórico.
 */
export function useScenario(cenariosIniciais?: readonly Scenario[]) {
  const scenarios = useMemo<Scenario[]>(() => {
    const externos = cenariosIniciais ?? [];
    const ids = new Set(externos.map((s) => s.id));
    return [...externos, ...SCENARIOS.filter((s) => !ids.has(s.id))];
  }, [cenariosIniciais]);

  const [activeId, setActiveId] = useState(scenarios[0]?.id ?? '');

  const scenario: Scenario = useMemo(() => {
    return scenarios.find((s) => s.id === activeId) || scenarios[0] || ({} as Scenario);
  }, [activeId, scenarios]);

  const setScenario = useCallback((id: string) => {
    setActiveId(id);
  }, []);

  return {
    scenario,
    setScenario,
    scenarios,
  };
}
