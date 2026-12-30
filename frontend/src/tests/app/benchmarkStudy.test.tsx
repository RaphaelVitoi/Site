import { fireEvent, render, screen } from '@testing-library/react';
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

  it('exibe selo de reprodutibilidade e protocolo de falsificação externa em PT e EN', () => {
    const data = getBenchmarkHubData();
    render(<BenchmarkPmevContent data={data} />);

    expect(screen.getByText(/VI\. Selo de Reprodutibilidade/i)).toBeTruthy();
    expect(screen.getByText(data.reproducibilitySeal.bundleSha256)).toBeTruthy();
    expect(screen.getByText(data.reproducibilitySeal.digestAmostra)).toBeTruthy();
    expect(screen.getAllByText('20261213').length).toBeGreaterThanOrEqual(2);
    expect(screen.getByText(/bootstrap por torneio \(nunca por mão\)/i)).toBeTruthy();
    expect(screen.getByText(/18\.476 torneios escaneados.*9\.187.*1\.088\.717/)).toBeTruthy();
    expect(screen.getByText(/Protocolo de Tentativa de Falsificação Externa/i)).toBeTruthy();

    fireEvent.click(screen.getByRole('button', { name: /^EN$/i }));
    expect(screen.getByText(/VI\. Reproducibility Seal/i)).toBeTruthy();
    expect(screen.getByText(/tournament-level bootstrap \(never per hand\)/i)).toBeTruthy();
    expect(screen.getByText(/18,476 scanned tournaments.*9,187.*1,088,717/)).toBeTruthy();
    expect(screen.getByText(/External Falsification Attempt Protocol/i)).toBeTruthy();
  });

  it('exibe Seção V-B do Benchmark Cego Colab L4 com hardware honesto e nota pareada n=30 em PT e EN', () => {
    render(<BenchmarkPmevContent data={getBenchmarkHubData()} />);

    expect(screen.getByText(/V-B\. Benchmark Cego Multi-Modelo/i)).toBeTruthy();
    expect(screen.getByText(/NVIDIA L4 \(22\.5 GB VRAM\)/)).toBeTruthy();
    expect(screen.getByText(/Qwen\/Qwen2\.5-14B-Instruct-AWQ/)).toBeTruthy();
    expect(screen.getByText(/Qwen\/Qwen2\.5-7B-Instruct-AWQ/)).toBeTruthy();
    expect(screen.getAllByText(/38\.3%/).length).toBeGreaterThanOrEqual(1);
    expect(screen.getAllByText(/47\.9%/).length).toBeGreaterThanOrEqual(1);
    expect(screen.getAllByText(/289\.36/).length).toBeGreaterThanOrEqual(1);
    expect(screen.getByText(/12\.0399 \[7\.3891, 17\.1762\]/)).toBeTruthy();
    expect(screen.getAllByText(/12\.0746 \[7\.3885, 17\.2590\]/).length).toBeGreaterThanOrEqual(2);
    expect(screen.getByText(/\+0\.0347 \[-0\.0023, \+0\.1066\]/)).toBeTruthy();
    expect(screen.queryByText(/Hardware real medido:.*A100/i)).toBeNull();
    expect(screen.queryByText(/Hardware real medido:.*72B/i)).toBeNull();

    fireEvent.click(screen.getByRole('button', { name: /^EN$/i }));
    expect(screen.getByText(/V-B\. Blind Multi-Model Benchmark/i)).toBeTruthy();
    expect(screen.getByText(/Mandatory paired note \(n=30 subset, n <= 4\)/i)).toBeTruthy();
  });
});
