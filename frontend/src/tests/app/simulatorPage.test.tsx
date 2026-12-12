jest.mock('server-only', () => ({}));
jest.mock('@/lib/prisma', () => ({
  __esModule: true,
  default: { icmScenario: { findMany: jest.fn() } },
}));
jest.mock('../../app/(lab)/simulador/MasterSimulatorLoader', () => ({
  __esModule: true,
  default: ({ cenariosIniciais }: { cenariosIniciais?: { id: string }[] }) => (
    <div data-testid="sim-loader" data-cenario-ids={(cenariosIniciais ?? []).map((c) => c.id).join(',')} />
  ),
}));

import { render, screen } from '@testing-library/react';
import prisma from '@/lib/prisma';
import MotorPage from '../../app/(lab)/simulador/page';

const findManyMock = prisma.icmScenario.findMany as jest.Mock;

const FREQ = { ip_check: 40, ip_bet_small: 30, ip_bet_large: 30, oop_call: 40, oop_fold: 40, oop_raise: 20 };

function rowBanco() {
  return {
    slug: 'tg-7-baseline',
    name: 'Toy Game 7 (Baseline)',
    category: 'baseline',
    narrativeTitle: null,
    narrativeSubtitle: null,
    theory: null,
    exploit: null,
    verdict: null,
    stacks: '[40,40]',
    prizes: '[100]',
    ipPos: 'BTN',
    oopPos: 'BB',
    ipRp: 0,
    oopRp: 0,
    ipMorph: null,
    oopMorph: null,
    sprData: null,
    defaultStreetFreqs: JSON.stringify({ flop: FREQ, turn: FREQ, river: FREQ }),
    quizzes: [],
  };
}

describe('MotorPage (server) — cenários do banco no Atlas', () => {
  beforeEach(() => {
    findManyMock.mockReset();
  });

  it('cenario publicado mapeado chega ao loader', async () => {
    findManyMock.mockResolvedValue([rowBanco()]);
    render(await MotorPage());
    expect(screen.getByTestId('sim-loader').getAttribute('data-cenario-ids')).toBe('tg-7-baseline');
  });

  it('banco offline degrada para lista vazia (fixtures no cliente)', async () => {
    findManyMock.mockRejectedValue(new Error('ECONNREFUSED'));
    const warn = jest.spyOn(console, 'warn').mockImplementation(() => {});
    render(await MotorPage());
    expect(screen.getByTestId('sim-loader').getAttribute('data-cenario-ids')).toBe('');
    warn.mockRestore();
  });
});
