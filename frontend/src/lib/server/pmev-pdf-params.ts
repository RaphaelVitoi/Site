/**
 * IDENTITY: Validação e escape da entrada do tratado PDF PMev
 * PATH: src/lib/server/pmev-pdf-params.ts
 * ROLE: Garante que só números finitos e mãos canônicas cheguem ao content stream do PDF.
 *
 * BK-17 (auditoria 2026-09-16). A rota é pública e interpolava campos do corpo sem tipo nem teto
 * em strings literais PDF `( ... )`. Parênteses já eram removidos; a barra invertida não, e `\`
 * no fim da linha escapava o `)` de fechamento, corrompendo o arquivo. `expanded_hands` não tinha
 * limite de tamanho.
 */

/** Neutraliza texto para string literal PDF: sem delimitadores, sem escape, só ASCII imprimível. */
export function escapePdfText(texto: string): string {
	return texto.replace(/[()\\]/g, '').replace(/[^\x20-\x7e]/g, '');
}

const MAO_CANONICA = /^[2-9TJQKA]{2}[so]?$/;
export const MAX_MAOS_NO_TRATADO = 169;
const TETO_NUMERICO = 1_000_000;

function numeroFinito(valor: unknown, padrao: number, min: number, max: number): number | null {
	if (valor === undefined || valor === null) return padrao;
	return typeof valor === 'number' && Number.isFinite(valor) && valor >= min && valor <= max ? valor : null;
}

export interface ParametrosDoTratado {
	stack: number;
	bf: number;
	time: number;
	pmevThreshold: number | null;
	expandedHands: string[] | null;
}

/** Valida o corpo por tipo e faixa. `null` significa pedido inválido. */
export function validarParametrosDoTratado(body: unknown): ParametrosDoTratado | null {
	const b = (typeof body === 'object' && body !== null && !Array.isArray(body) ? body : {}) as Record<string, unknown>;
	const stack = numeroFinito(b['stack_bb'], 18.5, 0, TETO_NUMERICO);
	const bf = numeroFinito(b['bubble_factor'], 2.45, 0, TETO_NUMERICO);
	const time = numeroFinito(b['time_to_blind'], 3, 0, TETO_NUMERICO);
	if (stack === null || bf === null || time === null) return null;

	let pmevThreshold: number | null = null;
	if (b['pmev_threshold'] !== undefined && b['pmev_threshold'] !== null) {
		pmevThreshold = numeroFinito(b['pmev_threshold'], 0, 0, 1);
		if (pmevThreshold === null) return null;
	}

	let expandedHands: string[] | null = null;
	const maos = b['expanded_hands'];
	if (maos !== undefined && maos !== null) {
		if (!Array.isArray(maos) || maos.length > MAX_MAOS_NO_TRATADO) return null;
		if (!maos.every((m) => typeof m === 'string' && MAO_CANONICA.test(m))) return null;
		expandedHands = maos as string[];
	}
	return { stack, bf, time, pmevThreshold, expandedHands };
}

const LARGURA_MAXIMA_DE_LINHA = 95;

function quebrarEmLinhas(prefixo: string, itens: string[]): string[] {
	const linhas: string[] = [];
	let atual = prefixo;
	for (const item of itens) {
		const pedaco = atual === prefixo ? item : `, ${item}`;
		if ((atual + pedaco).length > LARGURA_MAXIMA_DE_LINHA && atual !== prefixo) {
			linhas.push(`${atual},`);
			atual = prefixo + item;
		} else {
			atual += pedaco;
		}
	}
	linhas.push(atual);
	return linhas;
}

/**
 * Seções 5 a 7 do tratado, derivadas SÓ do que a exportação conhece.
 *
 * Até 2026-09-17 estas seções afirmavam números fixos — limiar ICM 49.5%, "Delta -6.33%",
 * "Monte Carlo 100.000 iterações" com EV, taxa de sucesso e vantagem por decisão — ao lado dos
 * dados do usuário, como se fossem do cenário dele. Nenhum tinha fonte no repositório, e o
 * blocker "reduz AA/AK/AQ em 50%" contradiz a combinatória (AK e AQ caem 25%). Número sem medição
 * não entra no documento; o que não foi calculado é declarado como não calculado.
 */
export function linhasDoCenario(p: ParametrosDoTratado): string[] {
	const limiarPmev =
		p.pmevThreshold !== null
			? `   * Limiar PMev informado: ${(p.pmevThreshold * 100).toFixed(1)}% de equidade requerida.`
			: '   * Limiar PMev: nao informado nesta exportacao.';
	const classes = p.expandedHands?.length
		? quebrarEmLinhas('     ', p.expandedHands)
		: ['     Nenhuma classe expandida foi enviada nesta exportacao.'];

	return [
		'# 5. SEU CENARIO: DADOS ENVIADOS NESTA EXPORTACAO',
		`Stack efetivo: ${p.stack} BB * Bubble factor: ${p.bf} * Minutos ate o proximo nivel: ${p.time}`,
		limiarPmev,
		'   * Limiar ICM classico: nao calculado nesta exportacao. O comparativo exige rodar os dois',
		'     modelos sobre o mesmo spot; um valor fixo aqui descreveria outro cenario.',
		'',
		'# 6. VALIDACAO EMPIRICA',
		'   * Nenhuma simulacao Monte Carlo foi executada para gerar este documento.',
		'   * EV e risco de eliminacao dependem de stacks, estrutura de premios e ranges, e nao se',
		'     transferem entre cenarios. Rode o seu spot no simulador antes de usar um numero.',
		'',
		'# 7. CLASSES EXPANDIDAS NO SEU CENARIO',
		...classes,
		'   * Blocker de As: com um As na mao, AA cai de 6 para 3 combos, -50%; AK e AQ caem de',
		'     16 para 12 combos cada, -25%.',
		'   * Pares pequenos e conectores suited: a equidade realizada quando pagos depende do range',
		'     de call do adversario e nao tem valor unico.',
	];
}

// ============================================================================
// EXTENSAO: RELATORIO PDF DO PMEV LIVE AUDITOR (ZERO-PII & ANTI-INJECAO)
// ============================================================================

const SESSION_HASH_RE = /^[0-9a-f]{16,64}$/;
const ANONYMOUS_SEAT_LABEL_RE = /^(?:Hero|Villain_\d+)$/;
const AUDITOR_SOURCE_FORMATS = new Set(['pokerstars', 'ggpoker', 'hrc']);
const AUDITOR_REGIME_SEALS = new Set(['EXACT_ICM_STATE', 'EXACT_FIELD_CLUSTER_N10', 'ASSUMED_PAYOUT_SCENARIO']);
const AUDITOR_EQUITY_SOURCES = new Set(['hrc_declared', 'deterministic_hand_model', 'neutral_baseline']);
const AUDITOR_POSITIONS = new Set(['BTN', 'SB', 'BB', 'UTG', 'MP', 'HJ', 'CO']);
const AUDITOR_ACTIONS = new Set(['FOLD', 'CALL', 'RAISE_SHOVE']);
const AUDITOR_AXES = new Set(['risk_advantage', 'rio_multiway', 'bounty_offset', 'edge_collapse']);

export interface LiveAuditorPdfLeak {
	hand_index: number;
	regime_seal: 'EXACT_ICM_STATE' | 'EXACT_FIELD_CLUSTER_N10' | 'ASSUMED_PAYOUT_SCENARIO';
	hero_position: string;
	hero_action: string;
	optimal_action: string;
	primary_axis: string;
	bubble_factor: number;
	hero_rp_pct: number;
	villain_rp_pct: number;
	ev_loss_t_dollars: number;
	ev_loss_pct_buyin: number;
	hero_stack_bb: number;
	active_players_in_pot: number;
	seat_labels: string[];
	equity_source?: 'hrc_declared' | 'deterministic_hand_model' | 'neutral_baseline';
	fgs_applied?: boolean;
	mdf_compression_pp?: number;
}

export interface LiveAuditorPdfPayload {
	report_type: 'live_auditor';
	session_hash: string;
	source_format: 'pokerstars' | 'ggpoker' | 'hrc';
	funnel: {
		maos_lidas: number;
		maos_sanitizadas: number;
		maos_icm_exato: number;
		maos_icm_cluster_n10: number;
		maos_cenario_assumido: number;
		maos_excluidas_field_parcial: number;
		maos_excluidas_fora_escopo: number;
		tempo_ms: number;
	};
	total_ev_loss_t_dollars: number;
	total_ev_loss_pct_buyin: number;
	top_leaks: LiveAuditorPdfLeak[];
}

function isFiniteInRange(val: unknown, min: number, max: number): val is number {
	return typeof val === 'number' && Number.isFinite(val) && val >= min && val <= max;
}

interface ValidatedLeakCore {
	handIndex: number;
	heroPos: string;
	heroAct: string;
	optAct: string;
	primaryAxis: string;
	bf: number;
	heroRp: number;
	vilRp: number;
	evLossT: number;
	evLossBi: number;
	stackBb: number;
	activePot: number;
	rawSeats: string[];
}

function validateLeakCoreFields(rec: Record<string, unknown>): ValidatedLeakCore | null {
	const handIndex = rec['hand_index'];
	const heroPos = rec['hero_position'];
	const heroAct = rec['hero_action'];
	const optAct = rec['optimal_action'];
	const primaryAxis = rec['primary_axis'];
	const bf = rec['bubble_factor'];
	const heroRp = rec['hero_rp_pct'];
	const vilRp = rec['villain_rp_pct'];
	const evLossT = rec['ev_loss_t_dollars'];
	const evLossBi = rec['ev_loss_pct_buyin'];
	const stackBb = rec['hero_stack_bb'];
	const activePot = rec['active_players_in_pot'];
	const rawSeats = rec['seat_labels'];

	if (!isFiniteInRange(handIndex, 1, 100_000) || !Number.isInteger(handIndex)) return null;
	if (typeof heroPos !== 'string' || !AUDITOR_POSITIONS.has(heroPos)) return null;
	if (typeof heroAct !== 'string' || !AUDITOR_ACTIONS.has(heroAct)) return null;
	if (typeof optAct !== 'string' || !AUDITOR_ACTIONS.has(optAct)) return null;
	if (typeof primaryAxis !== 'string' || !AUDITOR_AXES.has(primaryAxis)) return null;
	if (!isFiniteInRange(bf, 0, 1000)) return null;
	if (!isFiniteInRange(heroRp, -100, 100)) return null;
	if (!isFiniteInRange(vilRp, -100, 100)) return null;
	if (!isFiniteInRange(evLossT, 0, TETO_NUMERICO)) return null;
	if (!isFiniteInRange(evLossBi, 0, 100_000)) return null;
	if (!isFiniteInRange(stackBb, 0, 100_000)) return null;
	if (!isFiniteInRange(activePot, 2, 10) || !Number.isInteger(activePot)) return null;
	if (!Array.isArray(rawSeats) || rawSeats.length > 10) return null;
	if (!rawSeats.every((s): s is string => typeof s === 'string' && ANONYMOUS_SEAT_LABEL_RE.test(s))) {
		return null;
	}
	return {
		handIndex: handIndex as number,
		heroPos,
		heroAct,
		optAct,
		primaryAxis,
		bf: bf as number,
		heroRp: heroRp as number,
		vilRp: vilRp as number,
		evLossT: evLossT as number,
		evLossBi: evLossBi as number,
		stackBb: stackBb as number,
		activePot: activePot as number,
		rawSeats,
	};
}

function validateLeakOptionalFields(rec: Record<string, unknown>): {
	regimeSeal: string;
	rawEqSrc: unknown;
	rawFgs: boolean | undefined;
	rawMdfComp: number | undefined;
} | null {
	const rawSeal = rec['regime_seal'];
	const regimeSeal = rawSeal === undefined ? 'EXACT_ICM_STATE' : rawSeal;
	if (typeof regimeSeal !== 'string' || !AUDITOR_REGIME_SEALS.has(regimeSeal)) return null;

	const rawEqSrc = rec['equity_source'];
	if (rawEqSrc !== undefined && (typeof rawEqSrc !== 'string' || !AUDITOR_EQUITY_SOURCES.has(rawEqSrc))) return null;

	const rawFgs = rec['fgs_applied'];
	if (rawFgs !== undefined && typeof rawFgs !== 'boolean') return null;

	const rawMdfComp = rec['mdf_compression_pp'];
	if (rawMdfComp !== undefined && !isFiniteInRange(rawMdfComp, 0, 100)) return null;
	return { regimeSeal, rawEqSrc, rawFgs: rawFgs as boolean | undefined, rawMdfComp: rawMdfComp as number | undefined };
}

function validateLeakItem(item: unknown): LiveAuditorPdfLeak | null {
	if (typeof item !== 'object' || item === null || Array.isArray(item)) return null;
	const rec = item as Record<string, unknown>;
	const core = validateLeakCoreFields(rec);
	if (core === null) return null;
	const opt = validateLeakOptionalFields(rec);
	if (opt === null) return null;

	return {
		hand_index: core.handIndex,
		regime_seal: opt.regimeSeal as LiveAuditorPdfLeak['regime_seal'],
		hero_position: core.heroPos,
		hero_action: core.heroAct,
		optimal_action: core.optAct,
		primary_axis: core.primaryAxis,
		bubble_factor: core.bf,
		hero_rp_pct: core.heroRp,
		villain_rp_pct: core.vilRp,
		ev_loss_t_dollars: core.evLossT,
		ev_loss_pct_buyin: core.evLossBi,
		hero_stack_bb: core.stackBb,
		active_players_in_pot: core.activePot,
		seat_labels: core.rawSeats,
		...(opt.rawEqSrc !== undefined
			? { equity_source: opt.rawEqSrc as NonNullable<LiveAuditorPdfLeak['equity_source']> }
			: {}),
		...(opt.rawFgs !== undefined ? { fgs_applied: opt.rawFgs } : {}),
		...(opt.rawMdfComp !== undefined ? { mdf_compression_pp: opt.rawMdfComp } : {}),
	};
}

function validateFunnelFields(f: Record<string, unknown>): {
	maosLidas: number;
	maosSanitizadas: number;
	maosIcmExato: number;
	fieldParcial: number;
	tempoMs: number;
	clusterN10: number;
	cenarioAssumido: number;
	foraEscopo: number;
} | null {
	const maosLidas = f['maos_lidas'];
	const maosSanitizadas = f['maos_sanitizadas'];
	const maosIcmExato = f['maos_icm_exato'];
	const fieldParcial = f['maos_excluidas_field_parcial'];
	const tempoMs = f['tempo_ms'];
	if (
		!isFiniteInRange(maosLidas, 0, 100_000) ||
		!isFiniteInRange(maosSanitizadas, 0, 100_000) ||
		!isFiniteInRange(maosIcmExato, 0, 100_000) ||
		!isFiniteInRange(fieldParcial, 0, 100_000) ||
		!isFiniteInRange(tempoMs, 0, 600_000)
	) {
		return null;
	}

	const clusterN10 = f['maos_icm_cluster_n10'] === undefined ? 0 : f['maos_icm_cluster_n10'];
	const cenarioAssumido = f['maos_cenario_assumido'] === undefined ? 0 : f['maos_cenario_assumido'];
	const foraEscopo = f['maos_excluidas_fora_escopo'] === undefined ? 0 : f['maos_excluidas_fora_escopo'];
	if (
		!isFiniteInRange(clusterN10, 0, 100_000) ||
		!isFiniteInRange(cenarioAssumido, 0, 100_000) ||
		!isFiniteInRange(foraEscopo, 0, 100_000)
	) {
		return null;
	}
	return {
		maosLidas: maosLidas as number,
		maosSanitizadas: maosSanitizadas as number,
		maosIcmExato: maosIcmExato as number,
		fieldParcial: fieldParcial as number,
		tempoMs: tempoMs as number,
		clusterN10: clusterN10 as number,
		cenarioAssumido: cenarioAssumido as number,
		foraEscopo: foraEscopo as number,
	};
}

/** Valida estritamente o payload do Live Auditor PDF (recusa qualquer PII ou campo livre). */
export function validarParametrosDoAuditorPdf(body: unknown): LiveAuditorPdfPayload | null {
	if (typeof body !== 'object' || body === null || Array.isArray(body)) return null;
	const b = body as Record<string, unknown>;
	if (b['report_type'] !== 'live_auditor') return null;

	const sessionHash = b['session_hash'];
	const sourceFormat = b['source_format'];
	const rawFunnel = b['funnel'];
	const totalEvLossT = b['total_ev_loss_t_dollars'];
	const totalEvLossBi = b['total_ev_loss_pct_buyin'];
	const rawLeaks = b['top_leaks'];

	if (typeof sessionHash !== 'string' || !SESSION_HASH_RE.test(sessionHash)) return null;
	if (typeof sourceFormat !== 'string' || !AUDITOR_SOURCE_FORMATS.has(sourceFormat)) return null;
	if (typeof rawFunnel !== 'object' || rawFunnel === null || Array.isArray(rawFunnel)) return null;
	if (!isFiniteInRange(totalEvLossT, 0, TETO_NUMERICO)) return null;
	if (!isFiniteInRange(totalEvLossBi, 0, 1_000_000)) return null;
	if (!Array.isArray(rawLeaks) || rawLeaks.length > 10) return null;

	const f = rawFunnel as Record<string, unknown>;
	const funnel = validateFunnelFields(f);
	if (funnel === null) return null;

	const topLeaks: LiveAuditorPdfLeak[] = [];
	for (const item of rawLeaks) {
		const validated = validateLeakItem(item);
		if (!validated) return null;
		topLeaks.push(validated);
	}

	return {
		report_type: 'live_auditor',
		session_hash: sessionHash,
		source_format: sourceFormat as 'pokerstars' | 'ggpoker' | 'hrc',
		funnel: {
			maos_lidas: funnel.maosLidas,
			maos_sanitizadas: funnel.maosSanitizadas,
			maos_icm_exato: funnel.maosIcmExato,
			maos_icm_cluster_n10: funnel.clusterN10,
			maos_cenario_assumido: funnel.cenarioAssumido,
			maos_excluidas_field_parcial: funnel.fieldParcial,
			maos_excluidas_fora_escopo: funnel.foraEscopo,
			tempo_ms: funnel.tempoMs,
		},
		total_ev_loss_t_dollars: totalEvLossT,
		total_ev_loss_pct_buyin: totalEvLossBi,
		top_leaks: topLeaks,
	};
}

const AUDITOR_AXIS_LABELS: Readonly<Record<string, string>> = {
	risk_advantage: 'Risk Advantage / BF',
	rio_multiway: 'RIO Multiway',
	bounty_offset: 'Bounty Offset PKO',
	edge_collapse: 'Colapso de Edge / MDF',
};

/** Constroi paginas ASCII seguras (<= 32 linhas/pagina, <= 94 chars/linha) para o PDF do Live Auditor. */
export function construirPaginasDoAuditorPdf(payload: LiveAuditorPdfPayload): string[][] {
	const eqSourceLabel: Readonly<Record<string, string>> = {
		hrc_declared: 'HRC declarada',
		deterministic_hand_model: 'modelo 169-maos',
		neutral_baseline: 'baseline neutro',
	};
	const page1: string[] = [
		'# 1. RESUMO DA AUDITORIA DETERMINISTICA - ZERO-PII',
		`Formato de origem: ${payload.source_format.toUpperCase()} | Hash SHA-256: ${payload.session_hash.slice(0, 24)}`,
		'Privacidade: 0 nomes reais de jogadores enviados ou persistidos - Hero / Villain_k.',
		'',
		'## Funil de Elegibilidade ICM - 4 Selos Epistemicos',
		`   * Maos lidas: ${payload.funnel.maos_lidas} | Sanitizadas: ${payload.funnel.maos_sanitizadas}`,
		`   * ICM exato N<=10 - EXACT_ICM_STATE: ${payload.funnel.maos_icm_exato}`,
		`   * Field completo N>10 - EXACT_FIELD_CLUSTER_N10: ${payload.funnel.maos_icm_cluster_n10}`,
		`   * Cenario assumido - ASSUMED_PAYOUT_SCENARIO: ${payload.funnel.maos_cenario_assumido}`,
		`   * Excluidas parcial - PARTIAL_FIELD_ESTIMATE: ${payload.funnel.maos_excluidas_field_parcial}`,
		`   * Tempo total medido: ${payload.funnel.tempo_ms.toFixed(1)} ms`,
		'',
		'## Impacto Agregado no Top 10',
		`     [FORMULA] Perda Total = -${payload.total_ev_loss_t_dollars.toFixed(2)} T$ | -${payload.total_ev_loss_pct_buyin.toFixed(1)}% Buy-in`,
		'',
		'# 2. METODOLOGIA: NUCLEO EXATO VS TRIAGEM',
		'   * NUCLEO EXATO: Malmuth-Harville ICM, FGS d=1 em 3-4p, BF, RP canonico e MDF.',
		'   * TRIAGEM: equidade sem range do vilao + FE parametrica. Zero estimativas via LLM.',
		'   * Mesas parciais sem cenario explicito ficam fora do ranking exato.',
	];
	if (payload.funnel.maos_excluidas_fora_escopo > 0) {
		page1.splice(
			10,
			0,
			`   * Bloqueadas fora de escopo NLHE MTT: ${payload.funnel.maos_excluidas_fora_escopo}`,
		);
	}
	if (payload.funnel.maos_cenario_assumido > 0) {
		page1.splice(
			3,
			0,
			`AVISO: inclui ${payload.funnel.maos_cenario_assumido} mao-s sob ASSUMED_PAYOUT_SCENARIO - nao medido da HH.`,
		);
	}

	const pages: string[][] = [page1];
	if (payload.top_leaks.length === 0) {
		page1.push('', 'Nenhum vazamento elegivel encontrado neste lote.');
		return pages;
	}

	let current: string[] = ['# 3. TOP VAZAMENTOS DE PMEV RANQUEADOS - PARTE 1'];
	let chunkIndex = 1;
	payload.top_leaks.forEach((leak, idx) => {
		const fgsLabel = leak.fgs_applied ? 'FGS d=1 ativo' : 'FGS inativo';
		const eqLabel = leak.equity_source ? (eqSourceLabel[leak.equity_source] ?? leak.equity_source) : 'nao informado';
		const mdfStr = leak.mdf_compression_pp !== undefined ? ` | dMDF ${leak.mdf_compression_pp.toFixed(1)} p.p.` : '';
		const block: string[] = [
			`## #${idx + 1} Mao #${leak.hand_index} | ${leak.hero_position} ${leak.hero_stack_bb.toFixed(1)} BB | ${leak.active_players_in_pot}p | [${leak.regime_seal}]`,
			`   * Nucleo Exato: BF ${leak.bubble_factor.toFixed(2)} | RP ${leak.hero_rp_pct.toFixed(1)}% vs ${leak.villain_rp_pct.toFixed(1)}% | ${fgsLabel}${mdfStr}`,
			`   * Triagem: ${leak.hero_action} -> ${leak.optimal_action} | -${leak.ev_loss_t_dollars.toFixed(2)} T$ | -${leak.ev_loss_pct_buyin.toFixed(1)}% BI | Eq: ${eqLabel}`,
			`   * Eixo principal: ${AUDITOR_AXIS_LABELS[leak.primary_axis] ?? leak.primary_axis}`,
			'',
		];
		if (current.length + block.length > 30) {
			pages.push(current);
			chunkIndex += 1;
			current = [`# 3. TOP VAZAMENTOS DE PMEV RANQUEADOS - PARTE ${chunkIndex}`];
		}
		current.push(...block);
	});
	if (current.length > 0) pages.push(current);
	return pages;
}

// ============================================================================
// EXTENSAO: RELATORIO MENSAL B2B DE VARIANCIA & DRIFT (ZERO-PII: Player_1..K)
// ============================================================================

const ANONYMOUS_PLAYER_LABEL_RE = /^Player_\d+$/;
const B2B_TRAFFIC_LIGHTS = new Set([
	'VARIANCE_COMPATIBLE',
	'WATCH_DOWNSWING',
	'INSUFFICIENT_SAMPLE',
	'DRIFT_DETECTED',
]);
const B2B_BACKENDS = new Set([
	'timesfm-weights',
	'stationary_bootstrap',
	'analytic-linear-extrapolation',
]);

export interface B2bMonthlyPdfPlayerRow {
	player_label: string;
	n_tournaments: number;
	observed_roi_pct: number;
	q10_bi: number;
	q50_bi: number;
	q90_bi: number;
	risk_of_ruin_pct: number;
	traffic_light: 'VARIANCE_COMPATIBLE' | 'WATCH_DOWNSWING' | 'INSUFFICIENT_SAMPLE' | 'DRIFT_DETECTED';
	cusum_stat: number;
	cusum_threshold_h: number;
	max_drawdown_bi: number;
	mde_80_pct_roi: number | null;
}

export interface B2bMonthlyPdfPayload {
	report_type: 'b2b_monthly';
	currency: string;
	bankroll_bi: number;
	forecast_backend: 'timesfm-weights' | 'stationary_bootstrap' | 'analytic-linear-extrapolation';
	nominal_coverage_pct: number;
	asymmetric_cqr_applied: boolean;
	cusum_threshold_h: number;
	cusum_slack_k: number;
	players: B2bMonthlyPdfPlayerRow[];
}

function validateB2bPlayerRow(item: unknown): B2bMonthlyPdfPlayerRow | null {
	if (typeof item !== 'object' || item === null || Array.isArray(item)) return null;
	const r = item as Record<string, unknown>;
	const label = r['player_label'];
	const light = r['traffic_light'];
	const n = r['n_tournaments'];
	const roi = r['observed_roi_pct'];
	const q10 = r['q10_bi'];
	const q50 = r['q50_bi'];
	const q90 = r['q90_bi'];
	const ror = r['risk_of_ruin_pct'];
	const cusum = r['cusum_stat'];
	const h = r['cusum_threshold_h'];
	const mdd = r['max_drawdown_bi'];
	const mde = r['mde_80_pct_roi'];

	if (typeof label !== 'string' || !ANONYMOUS_PLAYER_LABEL_RE.test(label)) return null;
	if (typeof light !== 'string' || !B2B_TRAFFIC_LIGHTS.has(light)) return null;
	if (!isFiniteInRange(n, 0, 1_000_000) || !Number.isInteger(n)) return null;
	if (!isFiniteInRange(roi, -1000, 100_000)) return null;
	if (!isFiniteInRange(q10, -100_000, 100_000) || !isFiniteInRange(q50, -100_000, 100_000) || !isFiniteInRange(q90, -100_000, 100_000)) return null;
	if (!isFiniteInRange(ror, 0, 100)) return null;
	if (!isFiniteInRange(cusum, 0, 100_000) || !isFiniteInRange(h, 0, 10_000)) return null;
	if (!isFiniteInRange(mdd, 0, 100_000)) return null;
	if (mde !== null && !isFiniteInRange(mde, 0, 100_000)) return null;

	return {
		player_label: label,
		n_tournaments: n,
		observed_roi_pct: roi,
		q10_bi: q10,
		q50_bi: q50,
		q90_bi: q90,
		risk_of_ruin_pct: ror,
		traffic_light: light as B2bMonthlyPdfPlayerRow['traffic_light'],
		cusum_stat: cusum,
		cusum_threshold_h: h,
		max_drawdown_bi: mdd,
		mde_80_pct_roi: mde,
	};
}

/** Valida estritamente o payload B2B mensal (Zero-PII: aceita apenas Player_1..K). */
export function validarParametrosDoB2bPdf(body: unknown): B2bMonthlyPdfPayload | null {
	if (typeof body !== 'object' || body === null || Array.isArray(body)) return null;
	const b = body as Record<string, unknown>;
	if (b['report_type'] !== 'b2b_monthly') return null;

	const currency = b['currency'];
	const bankroll = b['bankroll_bi'];
	const backend = b['forecast_backend'];
	const coverage = b['nominal_coverage_pct'];
	const cqr = b['asymmetric_cqr_applied'];
	const h = b['cusum_threshold_h'];
	const k = b['cusum_slack_k'];
	const rawPlayers = b['players'];

	if (typeof currency !== 'string' || !/^[A-Z]{3}$/.test(currency)) return null;
	if (!isFiniteInRange(bankroll, 1, 1_000_000)) return null;
	if (typeof backend !== 'string' || !B2B_BACKENDS.has(backend)) return null;
	if (!isFiniteInRange(coverage, 50, 99)) return null;
	if (typeof cqr !== 'boolean') return null;
	if (!isFiniteInRange(h, 1, 10_000) || !isFiniteInRange(k, 0, 10)) return null;
	if (!Array.isArray(rawPlayers) || rawPlayers.length === 0 || rawPlayers.length > 100) return null;

	const players: B2bMonthlyPdfPlayerRow[] = [];
	for (const item of rawPlayers) {
		const valid = validateB2bPlayerRow(item);
		if (!valid) return null;
		players.push(valid);
	}

	return {
		report_type: 'b2b_monthly',
		currency,
		bankroll_bi: bankroll,
		forecast_backend: backend as B2bMonthlyPdfPayload['forecast_backend'],
		nominal_coverage_pct: coverage,
		asymmetric_cqr_applied: cqr,
		cusum_threshold_h: h,
		cusum_slack_k: k,
		players,
	};
}

/** Constroi paginas ASCII seguras (<= 30 linhas/pagina) para o PDF mensal B2B. */
export function construirPaginasDoB2bPdf(payload: B2bMonthlyPdfPayload): string[][] {
	const page1: string[] = [
		'# 1. RELATORIO MENSAL B2B - VARIANCIA, BANKROLL & DRIFT - ZERO-PII',
		`Moeda unica: ${payload.currency} | Bankroll ref: ${payload.bankroll_bi.toFixed(1)} BI | Jogadores: ${payload.players.length}`,
		'Privacidade: apenas rotulos anonimizados Player_1..K - zero nomes reais persistidos.',
		'',
		'## Configuracao Calibrada Sprint 2',
		`   * Backend das bandas: ${payload.forecast_backend}`,
		`   * Cobertura nominal: ${payload.nominal_coverage_pct}% | CQR assimetrico: ${payload.asymmetric_cqr_applied ? 'sim' : 'nao'}`,
		`   * Lower CUSUM: k=${payload.cusum_slack_k.toFixed(2)} | h=${payload.cusum_threshold_h.toFixed(2)} | cap=20 BI`,
		'   * Licenca: TimesFM 3.0 non-commercial bloqueado comercialmente.',
		'',
		'# 2. RESUMO POR JOGADOR ANONIMIZADO',
	];

	const pages: string[][] = [];
	let current = page1;
	let part = 1;
	for (const p of payload.players) {
		const mdeText = p.mde_80_pct_roi !== null ? `${p.mde_80_pct_roi.toFixed(1)}%` : 'N/A';
		const block = [
			`## ${p.player_label} | N=${p.n_tournaments} | [${p.traffic_light}]`,
			`   * ROI obs: ${p.observed_roi_pct.toFixed(2)}% | MDD: ${p.max_drawdown_bi.toFixed(1)} BI | RoR: ${p.risk_of_ruin_pct.toFixed(1)}%`,
			`   * Banda Q10/Q50/Q90 - H=250: ${p.q10_bi.toFixed(1)} / ${p.q50_bi.toFixed(1)} / ${p.q90_bi.toFixed(1)} BI`,
			`   * CUSUM ${p.cusum_stat.toFixed(2)} / ${p.cusum_threshold_h.toFixed(2)} | MDE 80%: ${mdeText}`,
			'',
		];
		if (current.length + block.length > 30) {
			pages.push(current);
			part += 1;
			current = [`# 2. RESUMO POR JOGADOR ANONIMIZADO - PARTE ${part}`];
		}
		current.push(...block);
	}
	pages.push(current);
	return pages;
}
