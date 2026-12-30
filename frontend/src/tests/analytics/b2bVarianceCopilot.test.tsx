import '@testing-library/jest-dom';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { B2bVarianceCopilot } from '@/components/analytics/B2bVarianceCopilot';

describe('B2bVarianceCopilot (Onda 3 - Zero-PII)', () => {
  afterEach(() => {
    jest.restoreAllMocks();
  });

  it('carrega CSV-exemplo com anonimizacao Player_1..3, preset Sprint 2 e H9 conservado', async () => {
    render(<B2bVarianceCopilot />);
    expect(screen.getByText(/TimesFM 3\.0 bloqueado comercialmente/i)).toBeInTheDocument();
    expect(screen.getByText(/h=106\.08/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Carregar CSV-Exemplo/i }));

    await waitFor(() => {
      expect(screen.getByText(/Relatório Mensal B2B \(Player_1\.\.K\)/i)).toBeInTheDocument();
    });

    // Zero-PII: nenhum nome canario bruto pode aparecer no DOM
    const html = document.body.innerHTML;
    for (const rawName of ['StableHorseA', 'StableHorseB', 'StableHorseC']) {
      expect(html).not.toContain(rawName);
    }
    expect(screen.getAllByText('Player_1').length).toBeGreaterThanOrEqual(1);
    expect(screen.getAllByText('Player_2').length).toBeGreaterThanOrEqual(1);
    expect(screen.getAllByText('Player_3').length).toBeGreaterThanOrEqual(1);

    // Transparencia de backend + PowerAssessment + H9
    expect(screen.getByText(/stationary_bootstrap/i)).toBeInTheDocument();
    expect(screen.getByText(/MDE 80%/i)).toBeInTheDocument();
    expect(screen.getByText(/CONSERVADO/i)).toBeInTheDocument();

    // Alterna para ROI esperado conhecido -> h=174.89
    fireEvent.click(screen.getByLabelText(/ROI esperado conhecido/i));
    expect(screen.getByText(/Preset Sprint 2: h=174\.89/i)).toBeInTheDocument();

    // Toggling rake fora do escopo base H9 aciona aviso explicito
    fireEvent.click(screen.getByLabelText(/Inclui rake/i));
    expect(screen.getByText(/FORA DA HIPÓTESE BASE H9/i)).toBeInTheDocument();
    expect(screen.getByRole('alert')).toHaveTextContent(/Rake ativo/i);
  });

  it('aciona exportacao PDF B2B Zero-PII sem nomes reais e bloqueia moeda mista', async () => {
    globalThis.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 400,
      json: async () => ({ error: 'Teste PDF validado' }),
    }) as jest.Mock;

    render(<B2bVarianceCopilot />);
    fireEvent.click(screen.getByRole('button', { name: /Carregar CSV-Exemplo/i }));
    await waitFor(() => {
      expect(screen.getByRole('button', { name: /Exportar Relatório PDF B2B/i })).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole('button', { name: /Exportar Relatório PDF B2B/i }));
    await waitFor(() => {
      expect(globalThis.fetch).toHaveBeenCalledWith(
        '/api/sota/pmev-pdf',
        expect.objectContaining({ method: 'POST' }),
      );
    });
    const fetchCall = (globalThis.fetch as jest.Mock).mock.calls[0] as [string, { body: string }];
    expect(fetchCall[1].body).toContain('"report_type":"b2b_monthly"');
    expect(fetchCall[1].body).not.toContain('StableHorseA');

    // Moeda mista -> alerta fail-closed
    fireEvent.change(screen.getByLabelText(/Ou cole o CSV de torneios/i), {
      target: {
        value: 'date,player,buy_in,rake,prize,currency\n2026-10-01,Bob,10,1,0,USD\n2026-10-02,Alice,10,1,0,EUR',
      },
    });
    expect(screen.getByRole('alert')).toHaveTextContent(/Moeda mista detectada/i);
  });
});
