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

    expect(data.reproducibilitySeal.seed).toBe(20261213);
    expect(data.reproducibilitySeal.bootstrapResamples).toBe(2000);
    expect(data.reproducibilitySeal.bootstrapUnit).toBe('tournament');
    expect(data.reproducibilitySeal.bundleSha256.length).toBeGreaterThanOrEqual(32);
    expect(data.reproducibilitySeal.digestAmostra.length).toBeGreaterThanOrEqual(32);
    expect(data.reproducibilitySeal.funnel).toEqual({
      scannedTournaments: 18476,
      eligibleNlheTotal: 9232,
      eligibleWithFinish: 9187,
      matchedHands: 1088717,
    });

    expect(data.colabBlindBenchmarks).toHaveLength(1);
    const l4Run = data.colabBlindBenchmarks[0]!;
    expect(l4Run.gpu).toBe('NVIDIA L4');
    expect(l4Run.repoHead).toBe('f8b16ab');
    expect(l4Run.modelsEvaluated).toEqual([
      'Qwen/Qwen2.5-14B-Instruct-AWQ',
      'Qwen/Qwen2.5-7B-Instruct-AWQ',
    ]);
    expect(l4Run.resultsSha256).toBe('6a072cb4c301cdf5a2cb8a1416f98573e6d6901faad13fa7ba4662e77a27c1cc');
    expect(l4Run.summaryReportSha256).toBe('f6287f7e6972cc145539edafd10984c6e6520a612f3d5a63c31fa7c6277b09a7');
    expect(l4Run.arm1Results).toHaveLength(6);
    expect(l4Run.arm2Results).toHaveLength(2);
    expect(l4Run.pairedNLe4Note.nCases).toBe(30);
    expect(l4Run.pairedNLe4Note.deltaFgsMinusIcm.mean).toBeCloseTo(0.0347, 4);
  });
});
