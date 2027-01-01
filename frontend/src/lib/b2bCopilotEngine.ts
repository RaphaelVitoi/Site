/**
 * IDENTITY: B2B Variance, Bankroll & Late-Reg (H9) Client Engine (Zero-PII)
 * PATH: src/lib/b2bCopilotEngine.ts
 * ROLE: Espelho deterministico client-side de tourney_csv_ingestor.py, bankroll_drift.py
 *       (presets calibrados Sprint 2: h_known=174.89 / h_baseline=106.08, k=0.05, cap=20 BI)
 *       e pmev_late_registration.py (conservacao ICM exata H9 em fields pequenos).
 */

import { calculateMalmuthHarville } from '@/lib/icmMatrix';

export type B2bTrafficLight =
  | 'VARIANCE_COMPATIBLE'
  | 'WATCH_DOWNSWING'
  | 'INSUFFICIENT_SAMPLE'
  | 'DRIFT_DETECTED';

export type B2bForecastBackend =
  | 'timesfm-weights'
  | 'stationary_bootstrap'
  | 'analytic-linear-extrapolation';

export interface CalibratedMttPreset {
  readonly mode: 'known_expected_roi' | 'baseline_window_winsorized';
  readonly cusumSlackK: number;
  readonly cusumThresholdH: number;
  readonly watchThresholdRatio: number;
  readonly winsorizeCapBi: number;
  readonly minSampleSize: number;
  readonly baselineWindow: number;
  readonly minMonitorSize: number;
  readonly minSigmaBi: number;
  readonly alpha: number;
}

export const MTT_CALIBRATED_PRESETS: Readonly<Record<'known_expected_roi' | 'baseline_window', CalibratedMttPreset>> = {
  known_expected_roi: {
    mode: 'known_expected_roi',
    cusumSlackK: 0.05,
    cusumThresholdH: 174.89,
    watchThresholdRatio: 0.7,
    winsorizeCapBi: 20.0,
    minSampleSize: 200,
    baselineWindow: 200,
    minMonitorSize: 50,
    minSigmaBi: 0.5,
    alpha: 0.05,
  },
  baseline_window: {
    mode: 'baseline_window_winsorized',
    cusumSlackK: 0.05,
    cusumThresholdH: 106.08,
    watchThresholdRatio: 0.7,
    winsorizeCapBi: 20.0,
    minSampleSize: 200,
    baselineWindow: 200,
    minMonitorSize: 50,
    minSigmaBi: 0.5,
    alpha: 0.05,
  },
};

export interface B2bTournamentRow {
  playerLabel: string;
  buyIn: number;
  rake: number;
  prize: number;
  bounty: number;
  fieldSize: number;
  entries: number;
  currency: string;
  roi: number;
  timestamp: string | null;
}

export interface B2bCsvIngestResult {
  rows: B2bTournamentRow[];
  rowsRead: number;
  rowsValid: number;
  malformedRows: number;
  malformedReasons: Record<string, number>;
  currenciesFound: string[];
  mixedCurrencyDetected: boolean;
  playerLabels: string[];
  piiTokensRedacted: number;
  zeroPiiVerified: true;
  delimiterUsed: string;
}

export interface B2bPowerAssessment {
  nSamples: number;
  roiStdBi: number;
  winsorizedStdBi: number;
  alpha: number;
  mde80PctRoi: number | null;
  mde80WinsorizedPctRoi: number | null;
  powerDrop5pp: number;
  powerDrop10pp: number;
  powerDrop20pp: number;
  underpoweredFor5pp: boolean;
  underpoweredFor10pp: boolean;
}

export interface B2bHorizonBand {
  horizon: number;
  q10Bi: number;
  q50Bi: number;
  q90Bi: number;
}

export interface B2bDriftAnalysis {
  trafficLight: B2bTrafficLight;
  mode: 'known_expected_roi' | 'baseline_window_winsorized';
  nTotal: number;
  nBaseline: number;
  nMonitored: number;
  baselineRoiPct: number;
  observedRoiPct: number;
  roiDeltaPp: number;
  totalProfitBi: number;
  maxDrawdownBi: number;
  maxCusumStat: number;
  finalCusumStat: number;
  cusumThresholdH: number;
  watchThresholdH: number;
  cusumSlackK: number;
  alarmIndex: number | null;
  riskOfRuinPct: number;
  bands: B2bHorizonBand[];
  power: B2bPowerAssessment;
  nominalCoveragePct: 80;
  asymmetricCqrApplied: false;
  forecastBackend: B2bForecastBackend;
  note: string;
}

export interface B2bPlayerReportRow {
  playerLabel: string;
  analysis: B2bDriftAnalysis;
}

export interface LateRegH9Input {
  incumbentStacks: number[];
  payoutsBefore: number[];
  entrantStack: number;
  netContribution: number;
  hasRake?: boolean;
  hasBounty?: boolean;
  hasOverlay?: boolean;
  largeField?: boolean;
}

export interface LateRegH9Result {
  incumbentEquitiesBefore: number[];
  incumbentEquitiesAfter: number[];
  incumbentDeltas: number[];
  payoutsAfter: number[];
  entrantEquity: number;
  entrantBonus: number;
  conservationResidual: number;
  conserved: boolean;
  outsideConservativeScope: boolean;
  scopeWarnings: string[];
}

const HEADER_ALIASES: Readonly<Record<string, readonly string[]>> = {
  date: ['date', 'timestamp', 'start_time', 'started', 'tourney_date', 'played_at'],
  buy_in: ['buy_in', 'buyin', 'buy_in_usd', 'stake', 'cost', 'total_buy_in'],
  rake: ['rake', 'fee', 'entry_fee', 'juice'],
  prize: ['prize', 'won', 'winnings', 'cashed', 'payout', 'prize_won', 'total_won'],
  bounty: ['bounty', 'bounties', 'ko', 'knockout', 'pko_bounty'],
  field_size: ['field_size', 'entrants', 'players', 'field', 'total_entrants'],
  entries: ['entries', 'reentries', 're_entries', 'bullets'],
  player: ['player', 'player_name', 'screen_name', 'nick', 'nickname', 'horse', 'group', 'grade', 'stable_player'],
  currency: ['currency', 'curr'],
};

const CURRENCY_PATTERNS: ReadonlyArray<[string, string]> = [
  ['R$', 'BRL'],
  ['EUR', 'EUR'],
  ['€', 'EUR'],
  ['GBP', 'GBP'],
  ['£', 'GBP'],
  ['BRL', 'BRL'],
  ['USD', 'USD'],
  ['$', 'USD'],
];

const Z_ALPHA_05 = 1.6448536269514722;
const Z_BETA_80 = 0.8416212335729143;
const COMPOUND_BUYIN_RE = /^\s*([+-]?\d+(?:[.,]\d+)?)\s*\+\s*([+-]?\d+(?:[.,]\d+)?)\s*$/;

function roundTo(val: number, digits: number): number {
  const factor = 10 ** digits;
  return Math.round(val * factor) / factor;
}

function erf(x: number): number {
  const sign = x < 0 ? -1 : 1;
  const ax = Math.abs(x);
  const t = 1 / (1 + 0.3275911 * ax);
  const y =
    1 -
    (((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t) *
      Math.exp(-ax * ax);
  return sign * y;
}

function normalCdf(x: number): number {
  return 0.5 * (1 + erf(x / Math.SQRT2));
}

function createMulberry32(seed: number): () => number {
  let state = seed >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function normalizeHeader(raw: string): string {
  const normalized = raw
    .replace(/^\ufeff/, '')
    .trim()
    .toLowerCase()
    .replace(/[\s/-]+/g, '_');
  return trimUnderscores(normalized);
}

function trimUnderscores(raw: string): string {
  let start = 0;
  let end = raw.length;
  while (start < end && raw[start] === '_') start += 1;
  while (end > start && raw[end - 1] === '_') end -= 1;
  return raw.slice(start, end);
}

function detectCurrency(raw: string): string | null {
  const upper = raw.trim().toUpperCase();
  if (!upper) return null;
  for (const [token, code] of CURRENCY_PATTERNS) {
    if (upper.includes(token.toUpperCase())) return code;
  }
  return null;
}

function splitCsvLine(line: string, delimiter: string): string[] {
  const cells: string[] = [];
  let current = '';
  let inQuotes = false;
  for (let i = 0; i < line.length; i += 1) {
    const ch = line[i] ?? '';
    if (ch === '"') {
      if (inQuotes && line[i + 1] === '"') {
        current += '"';
        i += 1;
      } else {
        inQuotes = !inQuotes;
      }
    } else if (ch === delimiter && !inQuotes) {
      cells.push(current.trim());
      current = '';
    } else {
      current += ch;
    }
  }
  cells.push(current.trim());
  return cells;
}

function parseMoney(raw: string): { value: number; currency: string | null } {
  const text = raw.trim();
  if (!text) throw new Error('empty_value');
  const currency = detectCurrency(text);
  let cleaned = text.replace(/[^\d.,+-]/g, '');
  if (!cleaned) throw new Error('non_numeric');
  if (cleaned.includes(',') && cleaned.includes('.')) {
    cleaned = cleaned.lastIndexOf(',') > cleaned.lastIndexOf('.')
      ? cleaned.replaceAll('.', '').replace(',', '.')
      : cleaned.replaceAll(',', '');
  } else if (cleaned.includes(',')) {
    const parts = cleaned.split(',');
    const last = parts.at(-1) ?? '';
    cleaned = last.length === 1 || last.length === 2 ? cleaned.replace(',', '.') : cleaned.replaceAll(',', '');
  }
  const value = Number(cleaned);
  if (!Number.isFinite(value)) throw new Error('non_finite');
  return { value, currency };
}

function parseBuyinAndRake(rawBuyin: string, rawRake: string | undefined): {
  buyIn: number;
  rake: number;
  currency: string | null;
} {
  let currency = detectCurrency(rawBuyin);
  const stripped = rawBuyin.replace(/(?:R\$|USD|EUR|GBP|BRL|[$€£])/gi, '').trim();
  const compound = COMPOUND_BUYIN_RE.exec(stripped);
  if (compound) {
    const base = parseMoney(compound[1] ?? '').value;
    let fee = parseMoney(compound[2] ?? '').value;
    if (rawRake?.trim()) {
      const explicit = parseMoney(rawRake);
      currency = currency ?? explicit.currency;
      fee = explicit.value;
    }
    return { buyIn: base + fee, rake: fee, currency };
  }
  const bi = parseMoney(rawBuyin);
  currency = currency ?? bi.currency;
  if (!rawRake?.trim()) {
    return { buyIn: bi.value, rake: 0, currency };
  }
  const rk = parseMoney(rawRake);
  currency = currency ?? rk.currency;
  return { buyIn: bi.value, rake: rk.value, currency };
}

function bumpReason(reasons: Record<string, number>, key: string): void {
  reasons[key] = (reasons[key] ?? 0) + 1;
}

function detectDelimiter(firstLine: string): string {
  const semiCount = (firstLine.match(/;/g) ?? []).length;
  const commaCount = (firstLine.match(/,/g) ?? []).length;
  const tabCount = (firstLine.match(/\t/g) ?? []).length;
  if (semiCount > commaCount) return ';';
  if (tabCount > commaCount) return '\t';
  return ',';
}

function buildColMap(headers: string[]): Record<string, number> {
  const colMap: Record<string, number> = {};
  for (const [canonical, aliases] of Object.entries(HEADER_ALIASES)) {
    for (const alias of aliases) {
      const idx = headers.indexOf(alias);
      if (idx >= 0) {
        colMap[canonical] = idx;
        break;
      }
    }
  }
  return colMap;
}

function emptyCsvResult(delimiter: string, reasons: Record<string, number>): B2bCsvIngestResult {
  return {
    rows: [],
    rowsRead: 0,
    rowsValid: 0,
    malformedRows: 0,
    malformedReasons: reasons,
    currenciesFound: [],
    mixedCurrencyDetected: false,
    playerLabels: [],
    piiTokensRedacted: 0,
    zeroPiiVerified: true,
    delimiterUsed: delimiter,
  };
}

function cellAt(cells: string[], idx?: number): string | undefined {
  return idx === undefined ? undefined : cells[idx];
}

function parseOptionalInt(raw: string | undefined, fallback: number): number {
  return raw?.trim() ? Math.round(Number(raw.replace(',', '.'))) : fallback;
}

function labelForPlayer(rawPlayer: string, playerMap: Map<string, string>): string {
  const tokenKey = rawPlayer || '__default_player__';
  let label = playerMap.get(tokenKey);
  if (!label) {
    label = `Player_${playerMap.size + 1}`;
    playerMap.set(tokenKey, label);
  }
  return label;
}

function parseB2bRow(
  cells: string[],
  colMap: Record<string, number>,
  playerMap: Map<string, string>,
): B2bTournamentRow {
  const biParsed = parseBuyinAndRake(cellAt(cells, colMap['buy_in']) ?? '', cellAt(cells, colMap['rake']));
  const prParsed = parseMoney(cellAt(cells, colMap['prize']) ?? '');
  const rawBounty = cellAt(cells, colMap['bounty']);
  const bounty = rawBounty?.trim() ? parseMoney(rawBounty).value : 0;
  const entries = parseOptionalInt(cellAt(cells, colMap['entries']), 1);
  const fieldSize = parseOptionalInt(cellAt(cells, colMap['field_size']), 180);
  const currency = detectCurrency(cellAt(cells, colMap['currency']) ?? '')
    ?? biParsed.currency
    ?? prParsed.currency
    ?? 'USD';

  if (!Number.isFinite(entries) || entries < 1 || !Number.isFinite(fieldSize) || fieldSize < 2) {
    throw new Error('invalid_int');
  }
  const effBuyIn = biParsed.buyIn * entries;
  const effRake = biParsed.rake * entries;
  if (effBuyIn <= 0 || prParsed.value < 0 || bounty < 0 || effRake < 0 || effRake >= effBuyIn) {
    throw new Error('invalid_record');
  }

  const rawTimestamp = cellAt(cells, colMap['date'])?.trim();
  return {
    playerLabel: labelForPlayer((cellAt(cells, colMap['player']) ?? '').trim(), playerMap),
    buyIn: effBuyIn,
    rake: effRake,
    prize: prParsed.value,
    bounty,
    fieldSize,
    entries,
    currency,
    roi: (prParsed.value + bounty - effBuyIn) / effBuyIn,
    timestamp: rawTimestamp || null,
  };
}

export function parseB2bTournamentCsv(rawCsv: string): B2bCsvIngestResult {
  const cleaned = rawCsv.replace(/^\ufeff/, '');
  const lines = cleaned.split(/\r?\n/).filter((line) => line.trim().length > 0);
  const firstLine = lines[0] ?? '';
  const delimiter = detectDelimiter(firstLine);
  if (lines.length === 0) return emptyCsvResult(delimiter, { empty_csv: 1 });

  const colMap = buildColMap(splitCsvLine(firstLine, delimiter).map(normalizeHeader));
  if (colMap['buy_in'] === undefined || colMap['prize'] === undefined) {
    const missing = ['buy_in', 'prize'].filter((k) => colMap[k] === undefined);
    return emptyCsvResult(delimiter, { [`missing_column_${missing.join('_')}`]: 1 });
  }

  const playerMap = new Map<string, string>();
  const currencies = new Set<string>();
  const rows: B2bTournamentRow[] = [];
  const reasons: Record<string, number> = {};
  let rowsRead = 0;
  let malformedRows = 0;

  for (let li = 1; li < lines.length; li += 1) {
    const line = lines[li];
    if (!line) continue;
    rowsRead += 1;
    const cells = splitCsvLine(line, delimiter);
    const rawBi = cells[colMap['buy_in'] ?? -1];
    const rawPr = cells[colMap['prize'] ?? -1];
    if (rawBi === undefined || rawPr === undefined) {
      malformedRows += 1;
      bumpReason(reasons, 'missing_required_cell');
      continue;
    }
    try {
      const row = parseB2bRow(cells, colMap, playerMap);
      currencies.add(row.currency);
      rows.push(row);
    } catch (err) {
      malformedRows += 1;
      const code = err instanceof Error && ['empty_value', 'non_numeric', 'non_finite', 'invalid_int'].includes(err.message)
        ? err.message
        : 'invalid_record';
      bumpReason(reasons, code);
    }
  }

  const piiRedacted = Array.from(playerMap.keys()).filter((k) => k !== '__default_player__').length;
  const currenciesFound = Array.from(currencies).sort((a, b) => a.localeCompare(b));
  return {
    rows,
    rowsRead,
    rowsValid: rows.length,
    malformedRows,
    malformedReasons: reasons,
    currenciesFound,
    mixedCurrencyDetected: currenciesFound.length > 1,
    playerLabels: Array.from(playerMap.values()),
    piiTokensRedacted: piiRedacted,
    zeroPiiVerified: true,
    delimiterUsed: delimiter,
  };
}

function sampleStd(values: number[]): number {
  if (values.length < 2) return 0;
  const mean = values.reduce((a, b) => a + b, 0) / values.length;
  let sumSq = 0;
  for (const v of values) sumSq += (v - mean) ** 2;
  return Math.sqrt(sumSq / (values.length - 1));
}

function maxDrawdownBi(rois: number[]): number {
  let cum = 0;
  let peak = 0;
  let maxDd = 0;
  for (const r of rois) {
    cum += r;
    if (cum > peak) peak = cum;
    const dd = peak - cum;
    if (dd > maxDd) maxDd = dd;
  }
  return maxDd;
}

export function estimateDriftPowerTs(rois: number[], minSigmaBi = 0.5, alpha = 0.05): B2bPowerAssessment {
  const n = rois.length;
  if (n < 2) {
    return {
      nSamples: n,
      roiStdBi: 0,
      winsorizedStdBi: 0,
      alpha,
      mde80PctRoi: null,
      mde80WinsorizedPctRoi: null,
      powerDrop5pp: 0,
      powerDrop10pp: 0,
      powerDrop20pp: 0,
      underpoweredFor5pp: true,
      underpoweredFor10pp: true,
    };
  }
  const sigma = Math.max(minSigmaBi, sampleStd(rois));
  const se = sigma / Math.sqrt(n);
  const mde = (Z_ALPHA_05 + Z_BETA_80) * se;

  const wRois = rois.map((r) => Math.min(r, 20.0));
  const wSigma = Math.max(minSigmaBi, sampleStd(wRois));
  const wMde = (Z_ALPHA_05 + Z_BETA_80) * (wSigma / Math.sqrt(n));

  const powerFor = (delta: number) => Math.max(0, Math.min(1, normalCdf(delta / se - Z_ALPHA_05)));
  const p5 = powerFor(0.05);
  const p10 = powerFor(0.10);
  const p20 = powerFor(0.20);
  return {
    nSamples: n,
    roiStdBi: roundTo(sigma, 4),
    winsorizedStdBi: roundTo(wSigma, 4),
    alpha,
    mde80PctRoi: roundTo(mde * 100, 2),
    mde80WinsorizedPctRoi: roundTo(wMde * 100, 2),
    powerDrop5pp: roundTo(p5, 4),
    powerDrop10pp: roundTo(p10, 4),
    powerDrop20pp: roundTo(p20, 4),
    underpoweredFor5pp: p5 < 0.8,
    underpoweredFor10pp: p10 < 0.8,
  };
}

function runLowerCusum(
  monitorValues: number[],
  mu0: number,
  sigma0: number,
  slackK: number,
  thresholdH: number,
  indexOffset: number,
): { maxS: number; finalS: number; alarmIdx: number | null } {
  let s = 0;
  let maxS = 0;
  let alarmIdx: number | null = null;
  const invSigma = 1 / Math.max(sigma0, 1e-6);
  for (let i = 0; i < monitorValues.length; i += 1) {
    const val = monitorValues[i] ?? 0;
    const zDrop = (mu0 - val) * invSigma - slackK;
    s = Math.max(0, s + zDrop);
    if (s > maxS) maxS = s;
    if (alarmIdx === null && s >= thresholdH) alarmIdx = indexOffset + i;
  }
  return { maxS, finalS: s, alarmIdx };
}

function quantileSorted(sorted: number[], q: number): number {
  if (sorted.length === 0) return 0;
  const pos = (sorted.length - 1) * q;
  const lo = Math.floor(pos);
  const hi = Math.ceil(pos);
  const vLo = sorted[lo] ?? 0;
  const vHi = sorted[hi] ?? vLo;
  return vLo + (vHi - vLo) * (pos - lo);
}

function runBootstrapPath(
  rois: number[],
  rng: () => number,
  maxH: number,
  pRestart: number,
  ruinLevel: number,
  cols: Map<number, number[]>,
): boolean {
  const n = rois.length;
  let idx = Math.floor(rng() * n);
  let cum = 0;
  let ruined = false;
  for (let step = 1; step <= maxH; step += 1) {
    if (step > 1) idx = rng() < pRestart ? Math.floor(rng() * n) : (idx + 1) % n;
    cum += rois[idx] ?? 0;
    if (cum <= ruinLevel) ruined = true;
    cols.get(step)?.push(cum);
  }
  return ruined;
}

function buildBands(horizons: readonly number[], cols: Map<number, number[]>): B2bHorizonBand[] {
  return horizons.map((h) => {
    const arr = (cols.get(h) ?? []).slice().sort((a, b) => a - b);
    return {
      horizon: h,
      q10Bi: roundTo(quantileSorted(arr, 0.1), 2),
      q50Bi: roundTo(quantileSorted(arr, 0.5), 2),
      q90Bi: roundTo(quantileSorted(arr, 0.9), 2),
    };
  });
}

export function computeStationaryBootstrapBands(
  rois: number[],
  bankrollBi: number,
  seed = 20261213,
  nPaths = 250,
  meanBlockLen = 5,
  horizons: readonly number[] = [50, 100, 250],
): { bands: B2bHorizonBand[]; riskOfRuinPct: number } {
  const n = rois.length;
  if (n < 2) {
    return {
      bands: horizons.map((h) => ({ horizon: h, q10Bi: 0, q50Bi: 0, q90Bi: 0 })),
      riskOfRuinPct: 0,
    };
  }
  const rng = createMulberry32(seed);
  const maxH = Math.max(...horizons);
  const pRestart = 1 / Math.max(1, meanBlockLen);
  const cols = new Map<number, number[]>();
  for (const h of horizons) cols.set(h, []);
  const ruinLevel = -Math.abs(bankrollBi);
  let ruinCount = 0;
  for (let p = 0; p < nPaths; p += 1) {
    if (runBootstrapPath(rois, rng, maxH, pRestart, ruinLevel, cols)) ruinCount += 1;
  }
  return { bands: buildBands(horizons, cols), riskOfRuinPct: roundTo((ruinCount / nPaths) * 100, 2) };
}

export function computeCalibratedDriftAndPower(
  rows: readonly B2bTournamentRow[],
  options: {
    expectedRoiPct: number | null;
    bankrollBi: number;
    seed?: number;
  },
): B2bDriftAnalysis {
  const rois = rows.map((r) => r.roi);
  const preset = options.expectedRoiPct !== null
    ? MTT_CALIBRATED_PRESETS.known_expected_roi
    : MTT_CALIBRATED_PRESETS.baseline_window;
  const power = estimateDriftPowerTs(rois, preset.minSigmaBi, preset.alpha);
  const totalProfitBi = roundTo(rois.reduce((a, b) => a + b, 0), 2);
  const observedRoi = rois.length > 0 ? rois.reduce((a, b) => a + b, 0) / rois.length : 0;
  const mdd = roundTo(maxDrawdownBi(rois), 2);
  const watchH = roundTo(preset.cusumThresholdH * preset.watchThresholdRatio, 2);
  const { bands, riskOfRuinPct } = computeStationaryBootstrapBands(
    rois,
    options.bankrollBi,
    options.seed ?? 20261213,
  );

  if (rois.length < preset.minSampleSize) {
    return {
      trafficLight: 'INSUFFICIENT_SAMPLE',
      mode: preset.mode,
      nTotal: rois.length,
      nBaseline: 0,
      nMonitored: 0,
      baselineRoiPct: 0,
      observedRoiPct: roundTo(observedRoi * 100, 2),
      roiDeltaPp: 0,
      totalProfitBi,
      maxDrawdownBi: mdd,
      maxCusumStat: 0,
      finalCusumStat: 0,
      cusumThresholdH: preset.cusumThresholdH,
      watchThresholdH: watchH,
      cusumSlackK: preset.cusumSlackK,
      alarmIndex: null,
      riskOfRuinPct,
      bands,
      power,
      nominalCoveragePct: 80,
      asymmetricCqrApplied: false,
      forecastBackend: 'stationary_bootstrap',
      note: `Amostra insuficiente (N=${rois.length} < ${preset.minSampleSize}). Fail-closed estatistico ativo.`,
    };
  }

  let mu0: number;
  let sigma0: number;
  let monitorVals: number[];
  let nBaseline: number;
  let indexOffset: number;

  if (options.expectedRoiPct !== null) {
    mu0 = options.expectedRoiPct / 100;
    const baseSlice = rois.slice(0, Math.min(preset.baselineWindow, rois.length));
    sigma0 = Math.max(preset.minSigmaBi, sampleStd(baseSlice));
    monitorVals = rois;
    nBaseline = 0;
    indexOffset = 0;
  } else {
    nBaseline = Math.min(preset.baselineWindow, rois.length - preset.minMonitorSize);
    if (nBaseline < preset.minMonitorSize) {
      return {
        trafficLight: 'INSUFFICIENT_SAMPLE',
        mode: preset.mode,
        nTotal: rois.length,
        nBaseline: 0,
        nMonitored: 0,
        baselineRoiPct: 0,
        observedRoiPct: roundTo(observedRoi * 100, 2),
        roiDeltaPp: 0,
        totalProfitBi,
        maxDrawdownBi: mdd,
        maxCusumStat: 0,
        finalCusumStat: 0,
        cusumThresholdH: preset.cusumThresholdH,
        watchThresholdH: watchH,
        cusumSlackK: preset.cusumSlackK,
        alarmIndex: null,
        riskOfRuinPct,
        bands,
        power,
        nominalCoveragePct: 80,
        asymmetricCqrApplied: false,
        forecastBackend: 'stationary_bootstrap',
        note: 'Janela de monitoramento abaixo do minimo exigido apos reservar a baseline.',
      };
    }
    const baseW = rois.slice(0, nBaseline).map((v) => Math.min(v, preset.winsorizeCapBi));
    mu0 = baseW.reduce((a, b) => a + b, 0) / baseW.length;
    sigma0 = Math.max(preset.minSigmaBi, sampleStd(baseW));
    monitorVals = rois.slice(nBaseline).map((v) => Math.min(v, preset.winsorizeCapBi));
    indexOffset = nBaseline;
  }

  const { maxS, finalS, alarmIdx } = runLowerCusum(
    monitorVals,
    mu0,
    sigma0,
    preset.cusumSlackK,
    preset.cusumThresholdH,
    indexOffset,
  );

  const monRaw = rois.slice(indexOffset);
  const monMean = monRaw.length > 0 ? monRaw.reduce((a, b) => a + b, 0) / monRaw.length : observedRoi;

  let trafficLight: B2bTrafficLight = 'VARIANCE_COMPATIBLE';
  let note = 'Trajetoria compativel com variancia natural de MTT sob o limiar calibrado do Sprint 2.';
  if (alarmIdx !== null) {
    trafficLight = 'DRIFT_DETECTED';
    note = `Drift estrutural detectado em t=${alarmIdx} (CUSUM=${maxS.toFixed(2)} >= h=${preset.cusumThresholdH.toFixed(2)}).`;
  } else if (maxS >= watchH) {
    trafficLight = 'WATCH_DOWNSWING';
    note = `Downswing em observacao (CUSUM=${maxS.toFixed(2)} entre ${watchH.toFixed(2)} e ${preset.cusumThresholdH.toFixed(2)}).`;
  }

  return {
    trafficLight,
    mode: preset.mode,
    nTotal: rois.length,
    nBaseline,
    nMonitored: monitorVals.length,
    baselineRoiPct: roundTo(mu0 * 100, 2),
    observedRoiPct: roundTo(monMean * 100, 2),
    roiDeltaPp: roundTo((monMean - mu0) * 100, 2),
    totalProfitBi,
    maxDrawdownBi: mdd,
    maxCusumStat: roundTo(maxS, 2),
    finalCusumStat: roundTo(finalS, 2),
    cusumThresholdH: preset.cusumThresholdH,
    watchThresholdH: watchH,
    cusumSlackK: preset.cusumSlackK,
    alarmIndex: alarmIdx,
    riskOfRuinPct,
    bands,
    power,
    nominalCoveragePct: 80,
    asymmetricCqrApplied: false,
    forecastBackend: 'stationary_bootstrap',
    note,
  };
}

export function evaluateConservativeLateRegH9(input: LateRegH9Input): LateRegH9Result {
  const { incumbentStacks, payoutsBefore, entrantStack, netContribution } = input;
  const scopeWarnings: string[] = [];
  if (input.hasRake) scopeWarnings.push('Rake ativo: reduz o pool liquido adicionado; modelo H9 base assume contribuicao 100% liquida.');
  if (input.hasBounty) scopeWarnings.push('Bounty/PKO ativo: exige operador especifico fora da conservacao ICM pura H9.');
  if (input.hasOverlay) scopeWarnings.push('Overlay garantido: distorce o crescimento proporcional de payouts exigido por H9.');
  if (input.largeField || incumbentStacks.length > 9) {
    scopeWarnings.push('Field grande (N>10): H9 exato via Malmuth-Harville aplica-se apenas a fields pequenos.');
  }

  const poolBefore = payoutsBefore.reduce((a, b) => a + b, 0);
  if (
    incumbentStacks.length === 0 ||
    payoutsBefore.length === 0 ||
    poolBefore <= 0 ||
    entrantStack <= 0 ||
    netContribution < 0
  ) {
    return {
      incumbentEquitiesBefore: [],
      incumbentEquitiesAfter: [],
      incumbentDeltas: [],
      payoutsAfter: [],
      entrantEquity: 0,
      entrantBonus: 0,
      conservationResidual: 0,
      conserved: false,
      outsideConservativeScope: true,
      scopeWarnings: ['Entradas invalidas: stacks/payouts devem ser positivos e contribuicao >= 0.', ...scopeWarnings],
    };
  }

  const poolAfter = poolBefore + netContribution;
  const scale = poolAfter / poolBefore;
  const payoutsAfter = payoutsBefore.map((p) => p * scale);

  const beforeEq = calculateMalmuthHarville([...incumbentStacks], [...payoutsBefore]);
  const afterEq = calculateMalmuthHarville([...incumbentStacks, entrantStack], payoutsAfter);
  const incumbentAfter = afterEq.slice(0, incumbentStacks.length);
  const incumbentDeltas = incumbentAfter.map((after, i) => after - (beforeEq[i] ?? 0));
  const entrantEquity = afterEq[incumbentStacks.length] ?? 0;
  const entrantBonus = entrantEquity - netContribution;
  const conservationResidual = incumbentDeltas.reduce((a, b) => a + b, 0) + entrantBonus;

  return {
    incumbentEquitiesBefore: beforeEq,
    incumbentEquitiesAfter: incumbentAfter,
    incumbentDeltas,
    payoutsAfter,
    entrantEquity,
    entrantBonus,
    conservationResidual,
    conserved: Math.abs(conservationResidual) <= 1e-9,
    outsideConservativeScope: scopeWarnings.length > 0,
    scopeWarnings,
  };
}

/** Gera CSV sintetico deterministico (600 MTTs, 3 jogadores com nomes canarios anonimizados na ingestao). */
function sampleDemoPrize(
  roiMode: 'healthy' | 'small_watch' | 'drift',
  u: number,
  i: number,
  buyIn: number,
  rng: () => number,
): number {
  if (roiMode === 'healthy') return u > 0.85 ? roundTo(buyIn * (1.8 + rng() * 6.5), 2) : 0;
  if (roiMode === 'small_watch') return u > 0.86 ? roundTo(buyIn * (1.7 + rng() * 4.5), 2) : 0;
  // Primeiros 200 saudaveis, depois queda estrutural severa para acionar DRIFT_DETECTED.
  const healthyPhase = i < 200;
  const cashCut = healthyPhase ? 0.84 : 0.985;
  if (u <= cashCut) return 0;
  const multiplier = healthyPhase ? 3.5 + rng() * 4.5 : 1.1;
  return roundTo(buyIn * multiplier, 2);
}

export const DEMO_B2B_STABLE_CSV = (() => {
  const rng = createMulberry32(20261213);
  const rows: string[] = ['date,player,buy_in,rake,prize,bounty,field_size,entries,currency'];

  const makePlayerRows = (
    rawName: string,
    count: number,
    roiMode: 'healthy' | 'small_watch' | 'drift',
  ) => {
    for (let i = 0; i < count; i += 1) {
      const day = String((i % 28) + 1).padStart(2, '0');
      const month = String((Math.floor(i / 28) % 12) + 1).padStart(2, '0');
      const buyIn = 22;
      const rake = 2;
      const prize = sampleDemoPrize(roiMode, rng(), i, buyIn, rng);
      rows.push(`2026-${month}-${day},${rawName},${buyIn},${rake},${prize},0,360,1,USD`);
    }
  };

  makePlayerRows('StableHorseA', 260, 'healthy');
  makePlayerRows('StableHorseB', 140, 'small_watch');
  makePlayerRows('StableHorseC', 320, 'drift');
  return rows.join('\n');
})();
