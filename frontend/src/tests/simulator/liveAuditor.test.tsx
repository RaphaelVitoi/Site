import '@testing-library/jest-dom';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { LiveAuditorContent } from '@/components/simulator/LiveAuditorContent';
import { DEMO_SYNTHETIC_SESSION_TEXT, runLiveAudit } from '@/lib/liveAuditorEngine';

describe('PMev Live Auditor (Onda 2 - 3A)', () => {
  afterEach(() => {
    jest.restoreAllMocks();
  });

  it('runLiveAudit processa sessão-exemplo com funil honesto e zero nomes canários', () => {
    const report = runLiveAudit(DEMO_SYNTHETIC_SESSION_TEXT);
    expect(report.zero_pii_verified).toBe(true);
    expect(report.funnel.maos_lidas).toBe(14);
    expect(report.funnel.maos_icm_exato).toBe(12);
    expect(report.funnel.maos_excluidas_field_parcial).toBe(2);
    expect(report.top_leaks).toHaveLength(10);
    expect(report.session_reproducibility_hash).toMatch(/^[0-9a-f]{64}$/);
    const json = JSON.stringify(report);
    for (const rawName of ['SynthHero', 'SynthRegOne', 'MttVillainA']) {
      expect(json).not.toContain(rawName);
    }
  });

  it('renderiza selo Zero-PII, executa sessão-exemplo, expande card e filtra por eixo', async () => {
    render(<LiveAuditorContent />);
    expect(screen.getByText(/0 nomes de jogadores enviados/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Testar Sessão-Exemplo/i }));

    await waitFor(() => {
      expect(screen.getByText(/Top 10 Vazamentos de PMev/i)).toBeInTheDocument();
    });
    expect(screen.getByText(/PARTIAL_FIELD_ESTIMATE/i)).toBeInTheDocument();

    // Expande o primeiro vazamento (ou confirma que já abre expandido)
    expect(screen.getByText(/Decomposição Causal nos 4 Eixos/i)).toBeInTheDocument();

    // Filtro por eixo
    fireEvent.click(screen.getByRole('button', { name: /Bounty PKO/i }));
    const allBtn = screen.getByRole('button', { name: /Todos \(10\)/i });
    fireEvent.click(allBtn);
    expect(screen.getByText('#1')).toBeInTheDocument();
  });

  it('exibe alerta ao receber texto inválido e aciona exportação PDF Zero-PII', async () => {
    globalThis.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 400,
      json: async () => ({ error: 'Parametros invalidos para teste.' }),
    }) as jest.Mock;

    render(<LiveAuditorContent />);
    fireEvent.change(screen.getByLabelText(/Ou cole o texto HH/i), {
      target: { value: 'arquivo invalido sem cabecalho' },
    });
    fireEvent.click(screen.getByRole('button', { name: /^Auditar$/i }));
    expect(screen.getByRole('alert')).toHaveTextContent(/Formato não suportado/i);

    fireEvent.click(screen.getByRole('button', { name: /Testar Sessão-Exemplo/i }));
    await waitFor(() => {
      expect(screen.getByRole('button', { name: /Exportar Relatório PDF/i })).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole('button', { name: /Exportar Relatório PDF/i }));
    await waitFor(() => {
      expect(globalThis.fetch).toHaveBeenCalledWith(
        '/api/sota/pmev-pdf',
        expect.objectContaining({ method: 'POST' }),
      );
    });
    const fetchCall = (globalThis.fetch as jest.Mock).mock.calls[0] as [string, { body: string }];
    expect(fetchCall[1].body).toContain('"report_type":"live_auditor"');
    expect(fetchCall[1].body).not.toContain('SynthHero');
  });
});
