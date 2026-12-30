/**
 * @jest-environment node
 */
import {
	construirPaginasDoAuditorPdf,
	construirPaginasDoB2bPdf,
	escapePdfText,
	linhasDoCenario,
	MAX_MAOS_NO_TRATADO,
	validarParametrosDoAuditorPdf,
	validarParametrosDoB2bPdf,
	validarParametrosDoTratado,
} from './pmev-pdf-params';

describe('linhasDoCenario (pend-2026-09-16-pdf-numeros-fixos)', () => {
	const base = { stack: 31.2, bf: 1.7, time: 9, pmevThreshold: 0.415, expandedHands: ['AA', 'KQs'] };

	it('não afirma número que a exportação não mediu', () => {
		const texto = linhasDoCenario(base).join('\n');
		for (const fabricado of ['100.000', '-6.33', '68.4', '49.5', '+2.13', '18.63', '41%']) {
			expect(texto).not.toContain(fabricado);
		}
		expect(texto).toContain('Nenhuma simulacao Monte Carlo foi executada');
	});

	it('usa os dados enviados, e declara o que não foi enviado', () => {
		const texto = linhasDoCenario(base).join('\n');
		expect(texto).toContain('31.2 BB');
		expect(texto).toContain('41.5%');
		expect(texto).toContain('AA, KQs');
		const semDados = linhasDoCenario({ ...base, pmevThreshold: null, expandedHands: null }).join('\n');
		expect(semDados).toContain('Limiar PMev: nao informado');
		expect(semDados).toContain('Nenhuma classe expandida');
	});

	it('a combinatória de blocker é a exata', () => {
		// Um As na mão: AA C(3,2)=3 de C(4,2)=6; AK 3*4=12 de 4*4=16.
		const texto = linhasDoCenario(base).join(' ');
		expect(texto).toContain('AA cai de 6 para 3 combos, -50%');
		expect(texto).toContain('16 para 12 combos cada, -25%');
	});

	it('toda linha cabe na página, é ASCII e sobrevive ao escape sem perda', () => {
		const muitas = { ...base, expandedHands: Array.from({ length: 169 }, () => 'AKs') };
		for (const linha of linhasDoCenario(muitas)) {
			expect(linha.length).toBeLessThanOrEqual(100);
			expect(escapePdfText(linha)).toBe(linha);
		}
	});
});

describe('pmev-pdf-params (BK-17)', () => {
	it('escapePdfText remove delimitadores, barra invertida e não-ASCII', () => {
		expect(escapePdfText('a (b) c\\')).toBe('a b c');
		expect(escapePdfText(') Tj ET BT (')).toBe(' Tj ET BT ');
		expect(escapePdfText('equidade çã\n')).toBe('equidade ');
		expect(escapePdfText('ação')).toBe('ao');
	});

	it('aceita o corpo real do PmevRangeViewer', () => {
		const p = validarParametrosDoTratado({
			stack_bb: 18.5,
			bubble_factor: 1.3,
			time_to_blind: 3,
			pmev_threshold: 0.43,
			expanded_hands: ['AA', 'AKs', '72o'],
		});
		expect(p).toEqual({ stack: 18.5, bf: 1.3, time: 3, pmevThreshold: 0.43, expandedHands: ['AA', 'AKs', '72o'] });
	});

	it('usa padrões quando o corpo vem vazio', () => {
		expect(validarParametrosDoTratado({})).toMatchObject({ stack: 18.5, bf: 2.45, time: 3, expandedHands: null });
	});

	it.each([
		[{ stack_bb: '18) Tj' }],
		[{ bubble_factor: Number.NaN }],
		[{ pmev_threshold: 2 }],
		[{ expanded_hands: 'AKs' }],
		[{ expanded_hands: ['AKs', 'x) Tj ET'] }],
		[{ expanded_hands: Array.from({ length: MAX_MAOS_NO_TRATADO + 1 }, () => 'AA') }],
	])('recusa entrada inválida %j', (corpo) => {
		expect(validarParametrosDoTratado(corpo)).toBeNull();
	});
});

describe('validarParametrosDoAuditorPdf (Zero-PII & anti-injeção)', () => {
	const validPayload = {
		report_type: 'live_auditor',
		session_hash: 'a'.repeat(64),
		source_format: 'pokerstars',
		funnel: {
			maos_lidas: 14,
			maos_sanitizadas: 14,
			maos_icm_exato: 12,
			maos_excluidas_field_parcial: 2,
			tempo_ms: 42.5,
		},
		total_ev_loss_t_dollars: 5.2,
		total_ev_loss_pct_buyin: 52.0,
		top_leaks: [
			{
				hand_index: 1,
				hero_position: 'SB',
				hero_action: 'CALL',
				optimal_action: 'FOLD',
				primary_axis: 'risk_advantage',
				bubble_factor: 2.34,
				hero_rp_pct: 28.1,
				villain_rp_pct: 12.0,
				ev_loss_t_dollars: 1.84,
				ev_loss_pct_buyin: 18.4,
				hero_stack_bb: 14.0,
				active_players_in_pot: 3,
				seat_labels: ['Hero', 'Villain_1', 'Villain_2'],
			},
		],
	};

	it('aceita payload sanitizado e gera páginas ASCII paginadas', () => {
		const parsed = validarParametrosDoAuditorPdf(validPayload);
		expect(parsed).not.toBeNull();
		const pages = construirPaginasDoAuditorPdf(parsed!);
		expect(pages.length).toBeGreaterThanOrEqual(2);
		for (const page of pages) {
			expect(page.length).toBeLessThanOrEqual(32);
			for (const line of page) {
				expect(escapePdfText(line)).toBe(line);
			}
		}
	});

	it('rejeita qualquer seat_label que não seja Hero ou Villain_k (bloqueio PII)', () => {
		const leaky = {
			...validPayload,
			top_leaks: [
				{
					...validPayload.top_leaks[0],
					seat_labels: ['Hero', 'PlayerAlpha123'],
				},
			],
		};
		expect(validarParametrosDoAuditorPdf(leaky)).toBeNull();
	});

	it('isola selos ASSUMED_PAYOUT_SCENARIO e EXACT_FIELD_CLUSTER_N10 com aviso e separação Exato vs Triagem', () => {
		const payload3a1 = {
			...validPayload,
			funnel: {
				...validPayload.funnel,
				maos_icm_cluster_n10: 1,
				maos_cenario_assumido: 2,
			},
			top_leaks: [
				{
					...validPayload.top_leaks[0],
					regime_seal: 'ASSUMED_PAYOUT_SCENARIO',
					equity_source: 'deterministic_hand_model',
					fgs_applied: false,
					mdf_compression_pp: 12.4,
				},
				{
					...validPayload.top_leaks[0],
					hand_index: 2,
					regime_seal: 'EXACT_FIELD_CLUSTER_N10',
					equity_source: 'hrc_declared',
					fgs_applied: false,
					mdf_compression_pp: 8.1,
				},
			],
		};
		const parsed = validarParametrosDoAuditorPdf(payload3a1);
		expect(parsed).not.toBeNull();
		const pages = construirPaginasDoAuditorPdf(parsed!);
		const text = pages.flat().join('\n');
		expect(text).toContain('AVISO: inclui 2 mao-s sob ASSUMED_PAYOUT_SCENARIO');
		expect(text).toContain('EXACT_FIELD_CLUSTER_N10');
		expect(text).toContain('NUCLEO EXATO');
		expect(text).toContain('TRIAGEM');
		for (const page of pages) {
			expect(page.length).toBeLessThanOrEqual(32);
			for (const line of page) {
				expect(escapePdfText(line)).toBe(line);
			}
		}
	});

	it('exibe maos_excluidas_fora_escopo no funil do PDF mantendo ASCII puro', () => {
		const payloadOutOfScope = {
			...validPayload,
			funnel: {
				...validPayload.funnel,
				maos_excluidas_fora_escopo: 3,
			},
		};
		const parsed = validarParametrosDoAuditorPdf(payloadOutOfScope);
		expect(parsed).not.toBeNull();
		const pages = construirPaginasDoAuditorPdf(parsed!);
		const text = pages.flat().join('\n');
		expect(text).toContain('Bloqueadas fora de escopo NLHE MTT: 3');
		for (const page of pages) {
			expect(page.length).toBeLessThanOrEqual(32);
			for (const line of page) {
				expect(escapePdfText(line)).toBe(line);
			}
		}
	});
});

describe('validarParametrosDoB2bPdf (Zero-PII mensal B2B)', () => {
	const validB2b = {
		report_type: 'b2b_monthly',
		currency: 'USD',
		bankroll_bi: 100,
		forecast_backend: 'stationary_bootstrap',
		nominal_coverage_pct: 80,
		asymmetric_cqr_applied: false,
		cusum_threshold_h: 106.08,
		cusum_slack_k: 0.05,
		players: [
			{
				player_label: 'Player_1',
				n_tournaments: 260,
				observed_roi_pct: 12.4,
				q10_bi: -35.0,
				q50_bi: 28.0,
				q90_bi: 98.0,
				risk_of_ruin_pct: 4.5,
				traffic_light: 'VARIANCE_COMPATIBLE',
				cusum_stat: 14.2,
				cusum_threshold_h: 106.08,
				max_drawdown_bi: 22.0,
				mde_80_pct_roi: 48.2,
			},
		],
	};

	it('aceita Player_1..K e gera paginas ASCII puras <= 32 linhas', () => {
		const parsed = validarParametrosDoB2bPdf(validB2b);
		expect(parsed).not.toBeNull();
		const pages = construirPaginasDoB2bPdf(parsed!);
		expect(pages.length).toBeGreaterThanOrEqual(1);
		for (const page of pages) {
			expect(page.length).toBeLessThanOrEqual(32);
			for (const line of page) {
				expect(escapePdfText(line)).toBe(line);
			}
		}
	});

	it('rejeita nomes reais (PII) e traffic_light invalido', () => {
		expect(
			validarParametrosDoB2bPdf({
				...validB2b,
				players: [{ ...validB2b.players[0], player_label: 'RaphaelVitoi' }],
			}),
		).toBeNull();
		expect(
			validarParametrosDoB2bPdf({
				...validB2b,
				players: [{ ...validB2b.players[0], traffic_light: 'UNKNOWN_FLAG' }],
			}),
		).toBeNull();
	});
});
