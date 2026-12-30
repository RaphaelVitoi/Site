import '@testing-library/jest-dom';
import { fireEvent, render, screen, waitFor } from '@testing-library/react';
import { LiveAuditorContent } from '@/components/simulator/LiveAuditorContent';
import { DEMO_SYNTHETIC_SESSION_TEXT, runLiveAudit } from '@/lib/liveAuditorEngine';
import { evaluateSocraticSpotClient } from '@/lib/socraticSpotEngine';
import hrcStructurePko from './fixtures/hrc-structure-pko.json';

describe('PMev Live Auditor (Onda 2 - 3A)', () => {
  afterEach(() => {
    jest.restoreAllMocks();
  });

  it('runLiveAudit processa sessão-exemplo com funil honesto e zero nomes canários', () => {
    const report = runLiveAudit(DEMO_SYNTHETIC_SESSION_TEXT);
    expect(report.zero_pii_verified).toBe(true);
    expect(report.funnel.maos_lidas).toBe(14);
    expect(report.funnel.maos_icm_exato).toBe(12);
    expect(report.funnel.maos_icm_cluster_n10).toBe(0);
    expect(report.funnel.maos_cenario_assumido).toBe(0);
    expect(report.funnel.maos_excluidas_field_parcial).toBe(2);
    expect(report.top_leaks).toHaveLength(10);
    expect(report.top_leaks.some((spot) => spot.fgs_applied && spot.fgs_ev_t_dollars !== null)).toBe(true);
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

    // Expande o primeiro vazamento (ou confirma que já abre expandido) com separação Núcleo Exato vs Triagem
    expect(screen.getByText(/Núcleo Exato/i)).toBeInTheDocument();
    expect(screen.getByText(/Triagem Determinística/i)).toBeInTheDocument();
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

  it('isola ASSUMED_PAYOUT_SCENARIO via preset e via estrutura HRC + fieldCompletion.ts', async () => {
    const partialOnly = `PokerStars Hand #990001: Tournament #880001, $20+$2 USD Hold'em No Limit - Level X (300/600) - 2026/12/30 12:01:00 ET
Table '880001 4' 9-max Seat #1 is the button
Seat 1: MttVillainA (18400 in chips)
Seat 3: SynthHero (9200 in chips)
Seat 6: MttVillainB (24100 in chips)
SynthHero: posts small blind 300
MttVillainB: posts big blind 600
*** HOLE CARDS ***
Dealt to SynthHero [Kh 9d]
MttVillainA: raises 600 to 1200
SynthHero: calls 900
MttVillainB: folds
*** SUMMARY ***
Total pot 3000 | Rake 0`;

    // Estrutura HRC real (PKO 7M chips) sobre mesa parcial -> ASSUMED_PAYOUT_SCENARIO (nunca EXACT_ICM_STATE).
    const hrcReport = runLiveAudit(partialOnly, {
      assumedScenario: { kind: 'hrc-structure', rawStructureJson: JSON.stringify(hrcStructurePko) },
    });
    expect(hrcReport.funnel.maos_icm_exato).toBe(0);
    expect(hrcReport.funnel.maos_cenario_assumido).toBe(1);
    expect(hrcReport.top_leaks[0]?.regime_seal).toBe('ASSUMED_PAYOUT_SCENARIO');
    expect(hrcReport.assumed_scenario_meta.active).toBe(true);

    // UI: aplicar preset sobre a sessão-exemplo promove apenas as 2 parciais e permite reverter ao modo estrito.
    render(<LiveAuditorContent />);
    fireEvent.click(screen.getByRole('button', { name: /Testar Sessão-Exemplo/i }));
    await waitFor(() => {
      expect(screen.getByText(/PARTIAL_FIELD_ESTIMATE/i)).toBeInTheDocument();
    });
    fireEvent.click(screen.getByRole('button', { name: /FT 9-max \(50\/30\/20\)/i }));
    await waitFor(() => {
      expect(screen.getByText(/Cenário Assumido Ativo/i)).toBeInTheDocument();
    });
    fireEvent.click(screen.getByRole('button', { name: /Voltar ao Modo Estrito/i }));
    await waitFor(() => {
      expect(screen.queryByText(/Cenário Assumido Ativo/i)).not.toBeInTheDocument();
    });
  });

  it('rejeita estrutura HRC Mystery Bounty e exibe banner de outliers em lote misto', async () => {
    const mysteryStructure = JSON.stringify({
      name: '/',
      folders: [],
      structures: [
        {
          name: 'Sunday Mystery Bounty',
          chips: '100000.0',
          bountyType: 'mystery_bounty',
          prizes: { '1': '500', '2': '300', '3': '200' },
        },
      ],
    });
    expect(() =>
      runLiveAudit(DEMO_SYNTHETIC_SESSION_TEXT, {
        assumedScenario: { kind: 'hrc-structure', rawStructureJson: mysteryStructure },
      }),
    ).toThrow(/Mystery Bounty/i);

    const mysteryOnly = `PokerStars Hand #2001001: Tournament #800100, $11 USD Mystery Bounty Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '800100 1' 9-max Seat #1 is the button
Seat 1: SynthRegOne (10000 in chips)
Seat 2: SynthHero (10000 in chips)
*** HOLE CARDS ***
Dealt to SynthHero [As Kd]
*** SUMMARY ***
Total pot 300 | Rake 0`;

    render(<LiveAuditorContent />);
    fireEvent.change(screen.getByLabelText(/Ou cole o texto HH/i), {
      target: { value: mysteryOnly },
    });
    fireEvent.click(screen.getByRole('button', { name: /^Auditar$/i }));
    expect(screen.getByRole('alert')).toHaveTextContent(/Mystery Bounty/i);

    fireEvent.change(screen.getByLabelText(/Ou cole o texto HH/i), {
      target: { value: `${DEMO_SYNTHETIC_SESSION_TEXT}\n\n${mysteryOnly}` },
    });
    fireEvent.click(screen.getByRole('button', { name: /^Auditar$/i }));
    await waitFor(() => {
      expect(screen.getByText(/1 mão\(s\) bloqueada\(s\) fora do escopo NLHE MTT/i)).toBeInTheDocument();
    });
  });

  it('executa fluxo Socratico Z3 (Etapa 1->2->3) e bloqueia isca UNSAT em fallback deterministico', async () => {
    const report = runLiveAudit(DEMO_SYNTHETIC_SESSION_TEXT);
    const spot = report.top_leaks[0]!;

    // Caso valido SAT
    const satRes = evaluateSocraticSpotClient(spot, spot.optimal_action, 'Pressao ICM');
    expect(satRes.z3ContractStatus).toBe('SAT');
    expect(satRes.abstained).toBe(false);
    expect(satRes.mediationMode).toBe('VERIFIED_SOCRATIC');

    // Isca UNSAT (ev_loss negativo) -> abstencao fail-closed
    const unsatRes = evaluateSocraticSpotClient(spot, 'FOLD', 'Isca', { evLossTDollars: -4.2 });
    expect(unsatRes.z3ContractStatus).toBe('UNSAT');
    expect(unsatRes.unsatCore).toContain('inv_ev_loss_non_negative');
    expect(unsatRes.abstained).toBe(true);
    expect(unsatRes.freeTextBlocked).toBe(true);
    expect(unsatRes.mediationMode).toBe('DETERMINISTIC_FALLBACK');

    // UI: abre trainer socratico no primeiro vazamento expandido
    render(<LiveAuditorContent />);
    fireEvent.click(screen.getByRole('button', { name: /Testar Sessão-Exemplo/i }));
    await waitFor(() => {
      expect(screen.getByRole('button', { name: /Treinar este spot \(Modo Socrático\)/i })).toBeInTheDocument();
    });

    fireEvent.click(screen.getByRole('button', { name: /Treinar este spot \(Modo Socrático\)/i }));
    expect(screen.getByText(/Etapa 1 — Hipótese do Aluno/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Verificar Hipótese \(Contrato Z3\)/i }));
    await waitFor(() => {
      expect(screen.getByText(/Etapa 2 — Prova Formal dos Invariantes \(Z3\)/i)).toBeInTheDocument();
      expect(screen.getByText(/Etapa 3 — Mediação Ancorada/i)).toBeInTheDocument();
    });
    expect(screen.getByText(/Zero matemática livre · Fallback determinístico estruturado/i)).toBeInTheDocument();
  });
});
