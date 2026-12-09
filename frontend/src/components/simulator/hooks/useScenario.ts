import { useCallback, useMemo, useState } from 'react';
import { SCENARIOS } from '../solver/scenarios';
import type { Scenario } from '../solver/types';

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
