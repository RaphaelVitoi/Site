import { SCENARIOS } from '@/components/simulator/solver/scenarios';
import { WORKSPACE_TABS, parseSimulatorQuery } from '@/components/simulator/hooks/useScenario';
import { ENCYCLOPEDIA_CATALOG } from '@/lib/encyclopedia-catalog';
import { LIBRARY_CATEGORIES } from '@/lib/editorial-catalog';

const SCENARIO_IDS = SCENARIOS.map((s) => s.id);

describe('simulador: parsing de ?tab= e ?cenario= com fallback seguro', () => {
  it('aceita as 4 abas canonicas', () => {
    expect(WORKSPACE_TABS).toHaveLength(4);
    for (const tab of WORKSPACE_TABS) {
      expect(parseSimulatorQuery(`?tab=${tab}`, SCENARIO_IDS).tab).toBe(tab);
    }
  });

  it('aba desconhecida e query vazia caem no fallback (null)', () => {
    expect(parseSimulatorQuery('?tab=hack', SCENARIO_IDS).tab).toBeNull();
    expect(parseSimulatorQuery('', SCENARIO_IDS)).toEqual({ tab: null, scenarioId: null });
  });

  it('100% dos IDs de cenario declarados em scenarios.ts sao aceitos', () => {
    expect(SCENARIO_IDS.length).toBeGreaterThan(0);
    for (const id of SCENARIO_IDS) {
      expect(parseSimulatorQuery(`?cenario=${id}`, SCENARIO_IDS).scenarioId).toBe(id);
    }
  });

  it('cenario inexistente e descartado', () => {
    expect(parseSimulatorQuery('?cenario=nao-existe', SCENARIO_IDS).scenarioId).toBeNull();
  });

  it('100% dos ?cenario= dos links da Enciclopedia existem em scenarios.ts', () => {
    const hrefs = ENCYCLOPEDIA_CATALOG.map((e) => e.relatedLabHref).filter((h) => h.includes('cenario='));
    expect(hrefs.length).toBeGreaterThan(0);
    for (const href of hrefs) {
      const id = new URLSearchParams(href.split('?')[1]).get('cenario');
      expect(id).not.toBeNull();
      expect(SCENARIO_IDS).toContain(id);
    }
  });

  it('100% dos ?cenario= dos cards da Biblioteca existem em scenarios.ts', () => {
    const hrefs = LIBRARY_CATEGORIES.flatMap((c) => c.articles)
      .map((a) => a.relatedLabHref)
      .filter((h): h is string => Boolean(h && h.includes('cenario=')));
    expect(hrefs.length).toBeGreaterThan(0);
    for (const href of hrefs) {
      const id = new URLSearchParams(href.split('?')[1]).get('cenario');
      expect(SCENARIO_IDS).toContain(id);
    }
  });
});
