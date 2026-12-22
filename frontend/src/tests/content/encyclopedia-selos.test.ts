import {
  ENCYCLOPEDIA_CATALOG,
  IMPLEMENTATION_SEALS,
  type ImplementationStatus,
} from '@/lib/encyclopedia-catalog';

const STATUSES: ImplementationStatus[] = ['implemented', 'empirical-validated', 'theoretical'];

describe('enciclopedia: selos de implementacao (7C)', () => {
  it('cobre 17/17 obras com status valido e selo renderizavel', () => {
    expect(ENCYCLOPEDIA_CATALOG).toHaveLength(17);
    for (const entry of ENCYCLOPEDIA_CATALOG) {
      expect(STATUSES).toContain(entry.implementationStatus);
      expect(IMPLEMENTATION_SEALS[entry.implementationStatus].label.length).toBeGreaterThan(0);
    }
  });

  it('mantem a contagem medida pelo Argus sem inflar: 6/1/10', () => {
    const count = (status: ImplementationStatus) =>
      ENCYCLOPEDIA_CATALOG.filter((e) => e.implementationStatus === status).length;
    expect([count('implemented'), count('empirical-validated'), count('theoretical')]).toEqual([6, 1, 10]);
  });

  it('preserva epistemicScope existente (3 escopos, campo intocado)', () => {
    const scopes = new Set(ENCYCLOPEDIA_CATALOG.map((e) => e.epistemicScope));
    expect(scopes.size).toBe(3);
  });

  it('toda obra declara caminho de evidencia do selo', () => {
    for (const entry of ENCYCLOPEDIA_CATALOG) {
      expect(entry.implementationEvidence).toBeTruthy();
    }
  });
});
