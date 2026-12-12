import { mapearCenarioDoBanco, type CenarioBancoRow } from '../../lib/dbScenarioMapper';

const FREQ = {
  ip_check: 40,
  ip_bet_small: 30,
  ip_bet_large: 30,
  oop_call: 40,
  oop_fold: 40,
  oop_raise: 20,
};

function rowValida(): CenarioBancoRow {
  return {
    slug: 'tg-7-baseline',
    name: 'Toy Game 7 (Baseline)',
    category: 'baseline',
    narrativeTitle: 'Colisão Simétrica SOTA',
    narrativeSubtitle: 'O Vácuo do ChipEV puro.',
    theory: '<p>teoria</p>',
    exploit: JSON.stringify(['explote A']),
    verdict: 'CHIP EV PURO',
    stacks: JSON.stringify([40, 40]),
    prizes: JSON.stringify([100]),
    ipPos: 'BTN',
    oopPos: 'BB',
    ipRp: 0,
    oopRp: 0,
    ipMorph: 'Especulativo',
    oopMorph: 'Defesa Base',
    sprData: JSON.stringify([{ name: 'PRE', potSize: 2.5, rpValue: 0 }]),
    defaultStreetFreqs: JSON.stringify({ flop: FREQ, turn: FREQ, river: FREQ }),
    quizzes: [
      {
        question: 'Como a posição afeta?',
        explanation: 'Não afeta a dor.',
        options: JSON.stringify([
          { id: '1', text: 'Não altera', isCorrect: true },
          { id: '2', text: 'Sempre infla', isCorrect: false },
        ]),
      },
    ],
  };
}

describe('mapearCenarioDoBanco', () => {
  it('converte a linha Prisma publicada em Scenario completo', () => {
    const c = mapearCenarioDoBanco(rowValida());
    expect(c).not.toBeNull();
    expect(c?.id).toBe('tg-7-baseline');
    expect(c?.stacks).toEqual([40, 40]);
    expect(c?.prizes).toEqual([100]);
    expect(c?.exploit).toEqual(['explote A']);
    expect(c?.sprData).toEqual([{ name: 'PRE', potSize: 2.5, rpValue: 0 }]);
    expect(c?.defaultStreetFreqs.flop.ip_check).toBe(40);
    expect(c?.quiz.question).toBe('Como a posição afeta?');
    expect(c?.quiz.options[0]).toEqual({ id: '1', text: 'Não altera', isCorrect: true });
    expect(c?.icon).toBeTruthy();
    expect(c?.color).toBeTruthy();
  });

  it('stacks malformado → null (cenário do banco nunca derruba o simulador)', () => {
    expect(mapearCenarioDoBanco({ ...rowValida(), stacks: 'não-json' })).toBeNull();
    expect(mapearCenarioDoBanco({ ...rowValida(), stacks: '[]' })).toBeNull();
    expect(mapearCenarioDoBanco({ ...rowValida(), prizes: '[]' })).toBeNull();
  });

  it('sem quiz no banco → quiz vazio declarado, cenário continua válido', () => {
    const c = mapearCenarioDoBanco({ ...rowValida(), quizzes: [] });
    expect(c?.quiz).toEqual({ question: '', options: [], explanation: '' });
  });

  it('frequências incompletas → null', () => {
    const bad = { ...rowValida(), defaultStreetFreqs: JSON.stringify({ flop: FREQ }) };
    expect(mapearCenarioDoBanco(bad)).toBeNull();
  });
});
