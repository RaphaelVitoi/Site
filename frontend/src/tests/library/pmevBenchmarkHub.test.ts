import { getBenchmarkHubData } from '@/lib/pmev-benchmark-hub';

describe('pmev-benchmark-hub SSOT integration', () => {
  it('exposes updated_at 2026-12-06, 30 cataloged engines, and the 5 frontier PMev engines with API parity', () => {
    const data = getBenchmarkHubData();

    expect(data.capabilitiesUpdatedAt >= '2026-12-06').toBe(true);
    expect(data.totalEnginesCount).toBe(30);
    expect(data.frontierEngines.map((e) => e.engine_id)).toEqual([
      'matrix-free-equilibrium-solver',
      'pmev-mfg-1d-solver',
      'pmev-kkt-implicit-calibrator',
      'pmev-egraph-optimizer',
      'solver-portfolio-router',
    ]);

    for (const eng of data.frontierEngines) {
      expect(eng.api_routes.some((r) => r.startsWith('/api/v1/'))).toBe(true);
      expect(eng.api_routes).toContain('/api/sota/canonical');
    }
  });
});
