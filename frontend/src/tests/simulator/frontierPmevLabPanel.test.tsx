import { fireEvent, render, screen } from '@testing-library/react';
import { FrontierPmevLabPanel } from '../../components/simulator/FrontierPmevLabPanel';

describe('FrontierPmevLabPanel — motores de fronteira integrados', () => {
  const originalFetch = globalThis.fetch;

  beforeEach(() => {
    globalThis.fetch = jest.fn().mockResolvedValue({
      ok: false,
      status: 503,
      json: async () => ({ error: 'backend offline (mock)' }),
    }) as unknown as typeof fetch;
  });

  afterEach(() => {
    globalThis.fetch = originalFetch;
  });

  it('expõe DeepStack, Rebel-PBS e Claudico além dos cinco solvers originais', () => {
    render(<FrontierPmevLabPanel />);
    expect(screen.getByText(/DeepStack Continual Resolving/i)).toBeTruthy();
    expect(screen.getByText(/Rebel PBS/i)).toBeTruthy();
    expect(screen.getAllByText(/Claudico/i).length).toBeGreaterThan(0);
  });

  it('oferece runtime WASM opt-in para o Matrix-Free local', () => {
    render(<FrontierPmevLabPanel />);
    expect(screen.getByLabelText(/Runtime local Matrix-Free/i)).toBeTruthy();
  });

  describe('MFG-1D prior regime-aware', () => {
    const mfgBaseResponse = {
      status: 'SUCCESS',
      converged: true,
      iterations_run: 40,
      fixed_point_residual: 0.001,
      max_mass_conservation_error: 0.0001,
      bust_mass_terminal: 0.02,
    };

    const mockMfgSuccess = (prior: Record<string, unknown>) => {
      const fetchMock = jest.fn(async (_url: unknown, init?: { body?: string }) => {
        let solver = '';
        try {
          solver = (JSON.parse(init?.body ?? '{}') as { solver?: string }).solver ?? '';
        } catch {
          solver = '';
        }
        if (solver === 'mfg-1d') {
          return { ok: true, status: 200, json: async () => ({ ...mfgBaseResponse, ...prior }) };
        }
        return { ok: false, status: 503, json: async () => ({ error: 'mock nao-mfg' }) };
      });
      globalThis.fetch = fetchMock as unknown as typeof fetch;
      return fetchMock;
    };

    const lastMfgCall = (fetchMock: jest.Mock) => {
      const calls = fetchMock.mock.calls as unknown as Array<[string, { body: string }]>;
      for (let i = calls.length - 1; i >= 0; i -= 1) {
        const parsed = JSON.parse(calls[i][1].body) as { solver?: string; payload?: Record<string, unknown> };
        if (parsed.solver === 'mfg-1d') {
          return { raw: calls[i][1].body, payload: parsed.payload as Record<string, unknown> };
        }
      }
      throw new Error('payload mfg-1d nao capturado');
    };

    const selectRegimeForte = () => {
      fireEvent.change(screen.getByLabelText(/Regime speed/i), { target: { value: 'turbo' } });
      fireEvent.change(screen.getByLabelText(/Regime format/i), { target: { value: 'pko_bounty' } });
      fireEvent.change(screen.getByLabelText(/Regime field/i), { target: { value: 'mtt_181p' } });
    };

    const runMfg = () => {
      fireEvent.click(screen.getByRole('button', { name: /Resolver MFG 1D/i }));
    };

    it('sem regime: payload byte-identico ao atual e proveniencia not_requested oculta', async () => {
      const fetchMock = mockMfgSuccess({
        prior_applied: false,
        prior_reason: 'not_requested',
        regime: null,
        cell: null,
        mass_tourneys: null,
        regime_actions: null,
      });
      const { container } = render(<FrontierPmevLabPanel />);
      runMfg();
      await screen.findByText(/Residual \/ Massa/);
      const expectedPayload = {
        grid_size: 32,
        time_steps: 20,
        sigma: 12,
        blind_drift: 2,
        concavity_beta: 0.75,
        max_mfg_iters: 40,
      };
      const { raw, payload } = lastMfgCall(fetchMock);
      expect(payload).toEqual(expectedPayload);
      expect(raw).toBe(JSON.stringify({ solver: 'mfg-1d', payload: expectedPayload }));
      expect(screen.queryByText('not_requested')).toBeNull();
      expect(container.textContent).not.toContain('not_requested');
    });

    it('com regime forte + spr 2.0: campos no payload e proveniencia applied exibida', async () => {
      const fetchMock = mockMfgSuccess({
        prior_applied: true,
        prior_reason: 'applied',
        regime: 'turbo|pko_bounty',
        cell: 'turbo|pko_bounty|mtt_181p',
        mass_tourneys: 1000,
        regime_actions: 300000,
      });
      const { container } = render(<FrontierPmevLabPanel />);
      selectRegimeForte();
      fireEvent.change(screen.getByLabelText(/SPR efetivo/i), { target: { value: '2.0' } });
      runMfg();
      expect(await screen.findByText('applied')).toBeTruthy();
      expect(lastMfgCall(fetchMock).payload).toEqual(
        expect.objectContaining({
          regime_speed: 'turbo',
          regime_format: 'pko_bounty',
          regime_field: 'mtt_181p',
          effective_spr: 2,
        }),
      );
      expect(container.textContent).toContain('turbo|pko_bounty');
      expect(container.textContent).toContain('turbo|pko_bounty|mtt_181p');
      expect(container.textContent).toContain('1000');
    });

    it('spr vazio com regime: effective_spr omitido e reason unknown exibido como chip discreto', async () => {
      const fetchMock = mockMfgSuccess({
        prior_applied: false,
        prior_reason: 'river_spr_unknown',
        regime: 'turbo|pko_bounty',
        cell: null,
        mass_tourneys: null,
        regime_actions: null,
      });
      render(<FrontierPmevLabPanel />);
      selectRegimeForte();
      runMfg();
      expect(await screen.findByText('river_spr_unknown')).toBeTruthy();
      const { payload } = lastMfgCall(fetchMock);
      expect(payload).toEqual(
        expect.objectContaining({ regime_speed: 'turbo', regime_format: 'pko_bounty', regime_field: 'mtt_181p' }),
      );
      expect('effective_spr' in payload).toBe(false);
    });

    it('spr nao-numerico: effective_spr omitido (nunca 0)', async () => {
      const fetchMock = mockMfgSuccess({ prior_applied: false, prior_reason: 'river_spr_unknown' });
      render(<FrontierPmevLabPanel />);
      selectRegimeForte();
      fireEvent.change(screen.getByLabelText(/SPR efetivo/i), { target: { value: 'abc' } });
      runMfg();
      await screen.findByText('river_spr_unknown');
      expect('effective_spr' in lastMfgCall(fetchMock).payload).toBe(false);
    });

    it('spr negativo (-1 e -0.5): effective_spr omitido com regime presente (dominio ge=0)', async () => {
      const fetchMock = mockMfgSuccess({ prior_applied: false, prior_reason: 'river_spr_unknown' });
      render(<FrontierPmevLabPanel />);
      selectRegimeForte();
      for (const raw of ['-1', '-0.5']) {
        fireEvent.change(screen.getByLabelText(/SPR efetivo/i), { target: { value: raw } });
        runMfg();
        await screen.findByText('river_spr_unknown');
        const { payload } = lastMfgCall(fetchMock);
        expect(payload).toEqual(
          expect.objectContaining({
            regime_speed: 'turbo',
            regime_format: 'pko_bounty',
            regime_field: 'mtt_181p',
          }),
        );
        expect('effective_spr' in payload).toBe(false);
      }
    });

    it('spr 1.0 (<=1.5): payload inclui effective_spr e reason locked exibido sem alarme', async () => {
      const fetchMock = mockMfgSuccess({
        prior_applied: false,
        prior_reason: 'river_spr_locked_h4',
        regime: 'turbo|pko_bounty',
        cell: 'turbo|pko_bounty|mtt_181p',
        mass_tourneys: 1000,
        regime_actions: 300000,
      });
      render(<FrontierPmevLabPanel />);
      selectRegimeForte();
      fireEvent.change(screen.getByLabelText(/SPR efetivo/i), { target: { value: '1.0' } });
      runMfg();
      expect(await screen.findByText('river_spr_locked_h4')).toBeTruthy();
      expect(lastMfgCall(fetchMock).payload).toEqual(expect.objectContaining({ effective_spr: 1 }));
    });
  });
});
