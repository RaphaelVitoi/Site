import { KAPPA_HM2, resumoKappaHm2 } from '../../lib/kappaCalibration';

describe('kappaCalibration — ponte hm2 → UI', () => {
  it('expõe kappa derivado do dataset real dentro de (0, 1]', () => {
    expect(KAPPA_HM2).not.toBeNull();
    expect(KAPPA_HM2?.kappa).toBeGreaterThan(0);
    expect(KAPPA_HM2?.kappa).toBeLessThanOrEqual(1);
    expect(KAPPA_HM2?.tournamentHandsAnalyzed).toBeGreaterThan(0);
  });

  it('resumo declara amostra, métrica e baseline como premissa', () => {
    const texto = resumoKappaHm2();
    expect(texto).toMatch(/hm2/i);
    expect(texto).toMatch(/baseline/i);
    expect(texto).toMatch(/mãos/);
  });
});
