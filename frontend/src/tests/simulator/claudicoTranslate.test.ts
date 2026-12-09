import { pseudoHarmonicMapping } from '../../lib/claudicoTranslate';

describe('pseudoHarmonicMapping — paridade com engine/game_theory_solvers.py', () => {
  it('aposta interior distribui nos vizinhos pela fórmula harmônica e soma 1', () => {
    const dist = pseudoHarmonicMapping({ actualBet: 50, allowedBets: [25, 75, 150], potSize: 100 });
    // frac=(75-50)/(75-25)=0.5 ; pot_adj=(25+100)/(50+100)=0.8333 → w25=0.4167 w75=0.5833
    expect(dist[25]).toBeCloseTo(0.4167, 4);
    expect(dist[75]).toBeCloseTo(0.5833, 4);
    expect(Object.values(dist).reduce((a, b) => a + b, 0)).toBeCloseTo(1, 10);
  });

  it('abaixo do mínimo vai 100% ao menor nó; acima do máximo, ao maior', () => {
    expect(pseudoHarmonicMapping({ actualBet: 10, allowedBets: [25, 75], potSize: 100 })).toEqual({ 25: 1 });
    expect(pseudoHarmonicMapping({ actualBet: 500, allowedBets: [25, 75], potSize: 100 })).toEqual({ 75: 1 });
  });

  it('sem nós permitidos devolve a aposta real (paridade Python)', () => {
    expect(pseudoHarmonicMapping({ actualBet: 42, allowedBets: [], potSize: 100 })).toEqual({ 42: 1 });
  });
});
