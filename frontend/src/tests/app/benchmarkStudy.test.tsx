import { render, screen } from '@testing-library/react';
import { BenchmarkPmevContent } from '../../components/benchmark/BenchmarkPmevContent';
import { getBenchmarkHubData } from '../../lib/pmev-benchmark-hub';

const ESTUDO = {
  source: 'HoldemResources Calculator Pro v2.4.1',
  scenarioName: 'Mesa Final 8-Max • SB vs BB 18.5bb (Bubble BF=2.45)',
  stackBb: 18.5,
  bubbleFactor: 2.45,
  icmReqEquity: 0.4949,
  pmevReqEquity: 0.4316,
  deltaEquity: -0.0633,
  hrcEvBb: -2.0,
  pmevEvBb: 0.13,
  monteCarloRuns: 100000,
};

describe('BenchmarkPmevContent — estudo HRC do banco', () => {
  it('com estudoHrc, exibe cenário, fonte e deltas medidos', () => {
    render(<BenchmarkPmevContent data={getBenchmarkHubData()} estudoHrc={ESTUDO} />);
    expect(screen.getByText(/Estudo HRC × PMev/i)).toBeTruthy();
    expect(screen.getByText(/Mesa Final 8-Max/)).toBeTruthy();
    expect(screen.getByText(/HoldemResources Calculator Pro/)).toBeTruthy();
    expect(screen.getByText(/-6\.33/)).toBeTruthy();
  });

  it('sem estudoHrc, a seção não existe (fixture continua soberana)', () => {
    render(<BenchmarkPmevContent data={getBenchmarkHubData()} />);
    expect(screen.queryByText(/Estudo HRC × PMev/i)).toBeNull();
  });
});
