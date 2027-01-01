/**
 * IDENTITY: Sanitizador Zero-PII & Parser Unificado HH/HRC (Client-First)
 * PATH: frontend/src/lib/hh-sanitizer.ts
 * ROLE: Anonimiza 100% dos nomes de jogadores no browser antes de qualquer calculo ou exportacao,
 *       suportando PokerStars (.txt), GGPoker (.txt) e HRC (.json/.txt) com guarda estrita
 *       EXACT_ICM_STATE vs PARTIAL_FIELD_ESTIMATE.
 */

export const MAX_AUDITOR_FILE_BYTES = 5 * 1024 * 1024; // 5 MiB
export const MAX_AUDITOR_HANDS = 2000;

export type IcmRegimeSeal =
  | 'EXACT_ICM_STATE'
  | 'EXACT_FIELD_CLUSTER_N10'
  | 'ASSUMED_PAYOUT_SCENARIO'
  | 'PARTIAL_FIELD_ESTIMATE';
export type SourceFormat = 'pokerstars' | 'ggpoker' | 'hrc' | 'unknown';
export type HeroAction = 'FOLD' | 'CALL' | 'RAISE_SHOVE';
export type StreetName = 'preflop' | 'flop' | 'turn' | 'river';

export interface SanitizedHandRecord {
  handIndex: number;
  sourceFormat: SourceFormat;
  regimeSeal: IcmRegimeSeal;
  exclusionReason: string | null;
  structureId: string | null;
  buyinUsd: number;
  isPko: boolean;
  smallBlind: number;
  bigBlind: number;
  ante: number;
  tableMax: number;
  buttonIdx: number;
  stacks: number[];
  tablePlayerCount: number;
  seatLabels: string[];
  heroIdx: number;
  primaryVillainIdx: number;
  heroPosition: string;
  villainPosition: string;
  payouts: number[];
  bounties: number[];
  heroCards: string | null;
  board: string;
  street: StreetName;
  activePlayersInPot: number;
  potChips: number;
  betToCallChips: number;
  heroInvestedChips: number;
  heroAction: HeroAction;
  hrcDeclaredEquity: number | null;
}

export interface ParsedBatchResult {
  sourceFormat: SourceFormat;
  totalHandsRead: number;
  sanitizedHands: SanitizedHandRecord[];
  truncatedByLimit: boolean;
  piiTokensRedacted: number;
  sanitizedFingerprint: string;
  outOfScopeExcluded: number;
  outOfScopeReasons: Record<string, number>;
}

interface CanonicalStructure {
  id: string;
  buyin: string;
  tableMax: number;
  field: number;
  startingStack: number;
  payoutFractions: readonly number[];
  referencePrizePool: number;
}

// Espelho exato de data/pmev_canonical_structures.json (sem PII, apenas numeros medidos).
const CANONICAL_STRUCTURES: readonly CanonicalStructure[] = [
  {
    id: 'ps-stt-9p-9.20-0.80',
    buyin: '$9.20+$0.80',
    tableMax: 9,
    field: 9,
    startingStack: 1500,
    payoutFractions: [0.5, 0.3, 0.19999999999999998],
    referencePrizePool: 82.8,
  },
  {
    id: 'ps-spin-3p-0.46-0.04',
    buyin: '$0.46+$0.04',
    tableMax: 3,
    field: 3,
    startingStack: 500,
    payoutFractions: [1.0],
    referencePrizePool: 1.25,
  },
  {
    id: 'ps-mtt-45p-0.91-0.09',
    buyin: '$0.91+$0.09',
    tableMax: 9,
    field: 45,
    startingStack: 1500,
    payoutFractions: [
      0.31062271062271063, 0.22368742368742367, 0.16117216117216115, 0.11623931623931623,
      0.084004884004884, 0.060561660561660555, 0.04371184371184371,
    ],
    referencePrizePool: 40.95,
  },
  {
    id: 'ps-spin-3p-3.68-0.32',
    buyin: '$3.68+$0.32',
    tableMax: 3,
    field: 3,
    startingStack: 500,
    payoutFractions: [1.0],
    referencePrizePool: 8.0,
  },
];

const UNSUPPORTED_MSG =
  'Formato não suportado: envie Hand History PokerStars (.txt), GGPoker (.txt) ou export HRC (.json/.txt).';
const PAYLOAD_LIMIT_MSG = 'Payload excede o limite máximo de 5 MB.';

const SAFE_LABEL_RE = /^(?:Hero|Villain_\d+)$/;
const ANY_HAND_START_RE = /^(?:PokerStars (?:Hand|Game) #|Poker Hand #|GGPoker Hand #)/;
const HAND_SPLIT_RE = /(?=^(?:PokerStars (?:Hand|Game) #|Poker Hand #|GGPoker Hand #))/m;
const PS_HEADER_RE =
  /^PokerStars (?:Hand|Game) #(\d+):[ \t]*Tournament #(\d+),[ \t]*([^,+\s]+(?:\+[^,+\s]+)*)[ \t]+([^\n]*)/m;
const CURRENCY_PREFIX_RE = /^(?:USD|EUR|GBP)[ \t]+/;
const GG_HEADER_RE = /^(?:Poker Hand|GGPoker Hand) #([\w-]+):\s*Tournament #([\w-]+),\s*([^\n]*)/m;
const BLINDS_RE = /\([$€£]?([\d,]+(?:\.\d+)?)\/[$€£]?([\d,]+(?:\.\d+)?)\)/;
const TABLE_RE = /^Table ['"]([^'"]+)['"]\s+(\d+)-max(?:\s+Seat #(\d+) is the button)?/m;
// Nome sem espaco/tab nas pontas + separador [ \t]+ explicito: fronteira deterministica
// (S8786) sem estreitar a classe -- nicks hostis contem "(" e ")" (Reg Pro (BR)).
// Parser linear em duas etapas (S5843/S8786): a linha de seat e capturada sem
// quantificadores ambiguos, e o parentese de stack/bounty e validado a parte.
const SEAT_PREFIX_RE = /^Seat (\d+):/;
const SEAT_STACK_MAIN_RE = /^[$€£]?([\d,]+(?:\.\d+)?)(?:[ \t]+in chips)?$/;
const SEAT_STACK_BOUNTY_RE = /^[$€£]?([\d,]+(?:\.\d+)?)[ \t]+bounty$/;
interface SeatLine {
  seatNum: string;
  name: string;
  stack: string;
  bounty?: string | undefined;
}
function parseSeatStack(body: string): { stack: string; bounty?: string | undefined } | null {
  const main = SEAT_STACK_MAIN_RE.exec(body);
  if (main) return { stack: main[1] ?? '0' };
  const comma = body.lastIndexOf(',');
  if (comma < 0) return null;
  const head = SEAT_STACK_MAIN_RE.exec(body.slice(0, comma));
  const tail = SEAT_STACK_BOUNTY_RE.exec(body.slice(comma + 1).trim());
  if (!head || !tail) return null;
  return { stack: head[1] ?? '0', bounty: tail[1] };
}
function parseSeatLines(preCards: string): SeatLine[] {
  const out: SeatLine[] = [];
  for (const line of preCards.split('\n')) {
    const prefix = SEAT_PREFIX_RE.exec(line);
    if (!prefix) continue;
    let pos = prefix[0].length;
    while (pos < line.length && (line[pos] === ' ' || line[pos] === '\t')) pos += 1;
    const rest = line.slice(pos);
    const open = rest.lastIndexOf('(');
    const close = rest.lastIndexOf(')');
    if (open < 0 || close <= open) continue;
    const parsed = parseSeatStack(rest.slice(open + 1, close));
    if (!parsed) continue;
    const name = rest.slice(0, open).trim();
    if (!name) continue;
    out.push({ seatNum: prefix[1] ?? '', name, stack: parsed.stack, bounty: parsed.bounty });
  }
  return out;
}
// Nome termina em nao-espaco: nicks hostis contem "[" ("[TAG]User_Secret_999") e as
// cartas "[As Td]" tem espaco interno; fronteira deterministica evita backtracking (S8786).
const DEALT_TO_RE = /^Dealt to ([^ \t]|.+?[^ \t])[ \t]+\[([2-9TJQKAshdc ]{4,6})\][ \t]*$/m;
const SB_RE = /:\s*posts small blind [$€£]?([\d,]+(?:\.\d+)?)/;
const BB_RE = /:\s*posts big blind [$€£]?([\d,]+(?:\.\d+)?)/;
const TOTAL_POT_RE = /^Total pot [$€£]?([\d,]+(?:\.\d+)?)/m;
const PKO_TAG_RE = /\b(?:bounty|pko|knockout)\b/i;
const MYSTERY_BOUNTY_RE = /(?:^|[^a-z0-9])mystery(?:[\s_-]+bounty)?(?=$|[^a-z0-9])/i;
const BB_ANTE_HEADER_RE = /\b(?:bb[\s_-]*ante|big[\s_-]+blind[\s_-]+ante)\b/i;
const BB_ANTE_POST_RE = /:\s*posts\s+(?:the\s+)?(?:big\s+blind|bb)\s+ante\b/i;
const NLHE_GAME_RE = /\b(?:hold'?em\s+no\s+limit|no\s+limit\s+(?:texas\s+)?hold'?em)\b/i;
// Alternacao original de OUTLIER_HEADER_RE particionada em regexes de baixa complexidade
// (S5843: 112 -> <=20 por padrao); mesma semantica: 6+ com lookaround ou palavras com \b.
const OUTLIER_HEADER_RES: readonly RegExp[] = [
  /(?<![a-z0-9])6\+(?![a-z0-9])/i,
  /\b(?:zoom\s+tournament|match\s+round|shootout)\b/i,
  /\b(?:spin\s*&\s*go|spin\s+and\s+go|jackpot)\b/i,
  /\b(?:hyper[\s-]*lottery|all[\s-]*in\s+or\s+fold|aof)\b/i,
  /\b(?:battle\s+royale|flip\s*&\s*go|flip\s+and\s+go)\b/i,
  /\b(?:short\s*deck|omaha|plo\d*)\b/i,
  /\b(?:pot\s+limit|fixed\s+limit|stud)\b/i,
  /\b(?:razz|draw|horse)\b/i,
  /\b(?:8[\s-]*game|mixed|badugi)\b/i,
  /\b(?:courchevel|showtime|tempest)\b/i,
  /\b(?:fusion|swap\s+hold'?em|split\s+hold'?em)\b/i,
];
const HRC_NON_NLHE_RES: readonly RegExp[] = [
  /(?<![a-z0-9])6\+(?![a-z0-9])/i,
  /\b(?:omaha|plo\d*|short[\s_-]*deck)\b/i,
  /\b(?:cash|ring|spin(?:_?and_?go)?)\b/i,
  /\b(?:shootout|zoom|aof)\b/i,
  /\b(?:all[\s_-]*in[\s_-]*or[\s_-]*fold|stud)\b/i,
  /\b(?:razz|draw|horse)\b/i,
  /\b(?:mixed|fixed[\s_-]*limit|match[\s_-]*round)\b/i,
  /\b(?:pot[\s_-]*limit|limit[\s_-]*hold)\b/i,
];
const HRC_BB_ANTE_RE = /\b(?:bb|bb[\s_-]*ante|big[\s_-]*blind(?:[\s_-]*ante)?)\b/i;
const DEALT_ANY_CARDS_RE = /^Dealt to (?:[^ \t]|.+?[^ \t])[ \t]+\[([^\]]+)\][ \t]*$/m;
const ANTE_ALL_RE = /:\s*posts (?:the )?ante [$€£]?([\d,]+(?:\.\d+)?)/g;

const SCOPE_REASON_LABELS: Readonly<Record<string, string>> = {
  unsupported_mystery_bounty: 'Mystery Bounty',
  unsupported_bb_ante: 'BB-ante',
  unsupported_non_nlhe_mtt: 'fora de NLHE MTT / outlier',
};

function buildScopeErrorMsg(counts: Record<string, number>): string {
  const parts = Object.entries(counts)
    .filter(([, v]) => v > 0)
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([k, v]) => `${SCOPE_REASON_LABELS[k] ?? k} (${v})`);
  const detail = parts.length > 0 ? parts.join(', ') : 'fora de escopo';
  return `Escopo atual aceita apenas Texas Hold'em No Limit MTT (sem Mystery Bounty e sem BB-ante). Bloqueado: ${detail}.`;
}

function classifyTextScopeViolation(block: string, summaryHeader: string | null): string | null {
  const firstLine = block.split('\n', 1)[0] ?? '';
  if (MYSTERY_BOUNTY_RE.test(firstLine) || (summaryHeader !== null && MYSTERY_BOUNTY_RE.test(summaryHeader))) {
    return 'unsupported_mystery_bounty';
  }
  const preCards = block.split('*** HOLE CARDS ***', 1)[0] ?? '';
  if (BB_ANTE_HEADER_RE.test(firstLine) || BB_ANTE_POST_RE.test(preCards)) {
    return 'unsupported_bb_ante';
  }
  if (!PS_HEADER_RE.test(firstLine) && !GG_HEADER_RE.test(firstLine)) {
    return 'unsupported_non_nlhe_mtt';
  }
  if (OUTLIER_HEADER_RES.some((re) => re.test(firstLine)) || !NLHE_GAME_RE.test(firstLine)) {
    return 'unsupported_non_nlhe_mtt';
  }
  return null;
}

function classifyHrcScopeViolation(obj: Record<string, unknown>): string | null {
  const handdata =
    typeof obj['handdata'] === 'object' && obj['handdata'] !== null ? (obj['handdata'] as Record<string, unknown>) : {};
  const eqmodel =
    typeof obj['eqmodel'] === 'object' && obj['eqmodel'] !== null ? (obj['eqmodel'] as Record<string, unknown>) : {};
  const structure =
    typeof eqmodel['structure'] === 'object' && eqmodel['structure'] !== null
      ? (eqmodel['structure'] as Record<string, unknown>)
      : {};

  const metaStrings = [
    obj['format'],
    obj['game'],
    obj['variant'],
    obj['game_type'],
    obj['tournament_type'],
    obj['bounty_type'],
    handdata['game'],
    handdata['variant'],
    eqmodel['id'],
    eqmodel['bountyType'],
    structure['bountyType'],
    structure['name'],
  ].filter((v): v is string => typeof v === 'string' && v.trim().length > 0);

  if (metaStrings.some((v) => MYSTERY_BOUNTY_RE.test(v))) {
    return 'unsupported_mystery_bounty';
  }

  const anteStrings = [
    obj['ante_type'],
    obj['ante_mode'],
    handdata['anteType'],
    handdata['ante_type'],
    eqmodel['anteType'],
  ].filter((v): v is string => typeof v === 'string' && v.trim().length > 0);

  if (obj['bb_ante'] === true || handdata['bb_ante'] === true || anteStrings.some((v) => HRC_BB_ANTE_RE.test(v))) {
    return 'unsupported_bb_ante';
  }

  if (metaStrings.some((v) => HRC_NON_NLHE_RES.some((re) => re.test(v)))) {
    return 'unsupported_non_nlhe_mtt';
  }

  const rawCards = obj['hero_cards'];
  if (typeof rawCards === 'string' && rawCards.trim().length > 0) {
    if (rawCards.replace(/\s+/g, '').length !== 4) {
      return 'unsupported_non_nlhe_mtt';
    }
  }

  return null;
}
const SUMMARY_HEADER_RE = /^(?:PokerStars|GGPoker)?[ \t]*Tournament #([\w-]+)[^\n]*/m;
const SUMMARY_POOL_RE = /^Total Prize Pool:\s*[$€£]?([\d,]+(?:\.\d+)?)/m;
const SUMMARY_CHIPS_RE = /^Total Chips:\s*([\d,]+(?:\.\d+)?)/m;
const SUMMARY_PAID_RE =
  /^[ \t]*(\d+):[ \t]*[^,\r\n \t][^,\r\n]*,[ \t]*[$€£]([\d,]+(?:\.\d+)?)/gm;
const SUMMARY_PAID_TAIL_RE = /^(?:[ \t]+[A-Z]{3})?(?:[ \t]+\([\d.]+%\))?[ \t]*$/;
const VALID_POSITIONS = new Set(['BTN', 'SB', 'BB', 'UTG', 'MP', 'HJ', 'CO']);
const VALID_ACTIONS = new Set<HeroAction>(['FOLD', 'CALL', 'RAISE_SHOVE']);
const VALID_STREETS = new Set<StreetName>(['preflop', 'flop', 'turn', 'river']);

const POSITION_NAMES: Readonly<Record<number, readonly string[]>> = {
  2: ['BTN', 'BB'],
  3: ['BTN', 'SB', 'BB'],
  4: ['BTN', 'SB', 'BB', 'CO'],
  5: ['BTN', 'SB', 'BB', 'UTG', 'CO'],
  6: ['BTN', 'SB', 'BB', 'UTG', 'HJ', 'CO'],
  7: ['BTN', 'SB', 'BB', 'UTG', 'MP', 'HJ', 'CO'],
  8: ['BTN', 'SB', 'BB', 'UTG', 'UTG', 'MP', 'HJ', 'CO'],
  9: ['BTN', 'SB', 'BB', 'UTG', 'UTG', 'MP', 'MP', 'HJ', 'CO'],
};

interface TournamentSummary {
  tournamentId: string | null;
  totalPrizePool: number | null;
  declaredTotalChips: number | null;
  fullPrizes: number[];
  summaryHeader: string | null;
}

function parseAmount(token: string): number {
  const cleaned = token.replaceAll(',', '').trim();
  if (!cleaned) throw new Error('Valor numérico vazio.');
  const val = Number(cleaned);
  if (!Number.isFinite(val) || val < 0) throw new Error('Valor numérico inválido.');
  return val;
}

function parseBuyinUsd(rawBuyin: string): number {
  const matches = [...rawBuyin.matchAll(/[$€£]?(\d+(?:\.\d+)?)/g)];
  if (matches.length === 0) return 10;
  const sum = matches.reduce((acc, m) => acc + Number(m[1] ?? 0), 0);
  return Math.max(0.5, sum);
}

function positionForSeat(seatIdx: number, buttonIdx: number, nPlayers: number): string {
  if (nPlayers <= 0) return 'BTN';
  if (nPlayers === 2) return seatIdx === buttonIdx ? 'BTN' : 'BB';
  const offset = (((seatIdx - buttonIdx) % nPlayers) + nPlayers) % nPlayers;
  const table = POSITION_NAMES[nPlayers];
  if (table?.[offset]) return table[offset];
  if (offset === 0) return 'BTN';
  if (offset === 1) return 'SB';
  if (offset === 2) return 'BB';
  if (offset === nPlayers - 1) return 'CO';
  if (offset === nPlayers - 2) return 'HJ';
  return 'MP';
}

function normalizeCards(rawCards: string | null | undefined): string | null {
  if (!rawCards) return null;
  const compact = rawCards.replace(/\s+/g, '');
  if (compact.length < 4 || compact.length % 2 !== 0) return null;
  let out = '';
  for (let i = 0; i < compact.length; i += 2) {
    const rank = (compact[i] ?? '').toUpperCase();
    const suit = (compact[i + 1] ?? '').toLowerCase();
    if (!'23456789TJQKA'.includes(rank) || !'shdc'.includes(suit)) return null;
    out += rank + suit;
  }
  return out;
}

// SHA-256 puro em TypeScript (funciona de forma sincrona em browser, Node e jsdom).
const SHA256_K = [
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
  0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
  0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
  0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
  0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
  0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
  0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
  0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
];

function rotr(x: number, n: number): number {
  return (x >>> n) | (x << (32 - n));
}

function utf8Bytes(input: string): Uint8Array {
  if (typeof TextEncoder !== 'undefined') {
    return new TextEncoder().encode(input);
  }
  const out: number[] = [];
  for (let i = 0; i < input.length; i++) {
    const code = input.codePointAt(i) ?? 0;
    if (code < 0x80) {
      out.push(code);
    } else if (code < 0x800) {
      out.push(0xc0 | (code >> 6), 0x80 | (code & 0x3f));
    } else if (code < 0x10000) {
      out.push(0xe0 | (code >> 12), 0x80 | ((code >> 6) & 0x3f), 0x80 | (code & 0x3f));
    } else {
      // par de surrogates consumido inteiro: avanca a segunda unidade UTF-16.
      out.push(
        0xf0 | (code >> 18),
        0x80 | ((code >> 12) & 0x3f),
        0x80 | ((code >> 6) & 0x3f),
        0x80 | (code & 0x3f),
      );
      i++;
    }
  }
  return new Uint8Array(out);
}

export function sha256HexSync(input: string): string {
  const bytes = utf8Bytes(input);
  const bitLen = bytes.length * 8;
  const paddedLen = Math.ceil((bytes.length + 9) / 64) * 64;
  const padded = new Uint8Array(paddedLen);
  padded.set(bytes);
  padded[bytes.length] = 0x80;
  const view = new DataView(padded.buffer);
  view.setUint32(paddedLen - 8, Math.floor(bitLen / 0x100000000), false);
  view.setUint32(paddedLen - 4, bitLen >>> 0, false);

  let h0 = 0x6a09e667;
  let h1 = 0xbb67ae85;
  let h2 = 0x3c6ef372;
  let h3 = 0xa54ff53a;
  let h4 = 0x510e527f;
  let h5 = 0x9b05688c;
  let h6 = 0x1f83d9ab;
  let h7 = 0x5be0cd19;

  const w = new Uint32Array(64);
  for (let i = 0; i < paddedLen; i += 64) {
    for (let j = 0; j < 16; j++) {
      w[j] = view.getUint32(i + j * 4, false);
    }
    for (let j = 16; j < 64; j++) {
      const w15 = w[j - 15] ?? 0;
      const w2 = w[j - 2] ?? 0;
      const w16 = w[j - 16] ?? 0;
      const w7 = w[j - 7] ?? 0;
      const s0 = rotr(w15, 7) ^ rotr(w15, 18) ^ (w15 >>> 3);
      const s1 = rotr(w2, 17) ^ rotr(w2, 19) ^ (w2 >>> 10);
      w[j] = (w16 + s0 + w7 + s1) >>> 0;
    }

    let a = h0;
    let b = h1;
    let c = h2;
    let d = h3;
    let e = h4;
    let f = h5;
    let g = h6;
    let h = h7;

    for (let j = 0; j < 64; j++) {
      const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
      const ch = (e & f) ^ (~e & g);
      const t1 = (h + S1 + ch + (SHA256_K[j] ?? 0) + (w[j] ?? 0)) >>> 0;
      const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
      const maj = (a & b) ^ (a & c) ^ (b & c);
      const t2 = (S0 + maj) >>> 0;

      h = g;
      g = f;
      f = e;
      e = (d + t1) >>> 0;
      d = c;
      c = b;
      b = a;
      a = (t1 + t2) >>> 0;
    }

    h0 = (h0 + a) >>> 0;
    h1 = (h1 + b) >>> 0;
    h2 = (h2 + c) >>> 0;
    h3 = (h3 + d) >>> 0;
    h4 = (h4 + e) >>> 0;
    h5 = (h5 + f) >>> 0;
    h6 = (h6 + g) >>> 0;
    h7 = (h7 + h) >>> 0;
  }

  return [h0, h1, h2, h3, h4, h5, h6, h7].map((v) => v.toString(16).padStart(8, '0')).join('');
}

function validateRawText(rawText: string): string {
  const withoutBom = rawText.replace(/^\uFEFF/, '');
  if (!withoutBom?.trim()) throw new Error(UNSUPPORTED_MSG);
  const byteLen = utf8Bytes(rawText).byteLength;
  if (byteLen > MAX_AUDITOR_FILE_BYTES) throw new Error(PAYLOAD_LIMIT_MSG);
  return withoutBom.replaceAll('\r\n', '\n');
}

function extractTournamentSummary(text: string): TournamentSummary | null {
  const hdr = SUMMARY_HEADER_RE.exec(text);
  if (!hdr) return null;
  const tail = text.slice(hdr.index);
  const poolM = SUMMARY_POOL_RE.exec(tail);
  const chipsM = SUMMARY_CHIPS_RE.exec(tail);
  const paidMatches = [...tail.matchAll(SUMMARY_PAID_RE)].filter((m) => {
    const pos = (m.index ?? 0) + m[0].length;
    const nl = tail.indexOf('\n', pos);
    return SUMMARY_PAID_TAIL_RE.test(nl === -1 ? tail.slice(pos) : tail.slice(pos, nl));
  });
  const positions = paidMatches.map((m) => Number(m[1]));
  let prizes = paidMatches.map((m) => parseAmount(m[2] ?? '0'));
  const poolVal = poolM?.[1] ? parseAmount(poolM[1]) : null;
  const chipsVal = chipsM?.[1] ? parseAmount(chipsM[1]) : null;
  if (poolVal !== null && prizes.length > 0) {
    const isContiguous = positions.every((pos, idx) => pos === idx + 1);
    const sum = prizes.reduce((acc, v) => acc + v, 0);
    if (!isContiguous || Math.abs(sum - poolVal) > Math.max(0.05, 0.005 * poolVal)) {
      prizes = [];
    }
  }
  return {
    tournamentId: hdr[1] ?? null,
    totalPrizePool: poolVal,
    declaredTotalChips: chipsVal,
    fullPrizes: prizes,
    summaryHeader: hdr[0] ?? null,
  };
}

function buildNameMap(
  seatMatches: SeatLine[],
  heroRawName: string | null,
): { nameMap: Map<string, string>; seatLabels: string[]; redactedCount: number } {
  const nameMap = new Map<string, string>();
  const seatLabels: string[] = [];
  let villainCounter = 0;

  for (const m of seatMatches) {
    const rawName = m.name.trim();
    const existing = nameMap.get(rawName);
    if (existing) {
      seatLabels.push(existing);
      continue;
    }
    const isHero =
      (heroRawName !== null && rawName === heroRawName) ||
      (heroRawName === null && rawName.toLowerCase() === 'hero');
    const label = isHero ? 'Hero' : `Villain_${++villainCounter}`;
    nameMap.set(rawName, label);
    seatLabels.push(label);
  }

  if (!seatLabels.includes('Hero') && seatMatches[0]) {
    const firstRaw = seatMatches[0]?.name.trim() ?? '';
    nameMap.set(firstRaw, 'Hero');
    seatLabels[0] = 'Hero';
  }

  let redactedCount = 0;
  for (const raw of nameMap.keys()) {
    if (!SAFE_LABEL_RE.test(raw)) redactedCount++;
  }
  return { nameMap, seatLabels, redactedCount };
}

function isChatLine(line: string): boolean {
  // Equivalente linear de `^[^\r\n:]+said,\s*"[^\r\n]*"[ \t]*$` (S8786): existe "said,"
  // precedido de prefixo nao-vazio sem ":", seguido de aspas abertas e de aspas fechando a linha.
  let end = line.length;
  while (end > 0 && (line[end - 1] === ' ' || line[end - 1] === '\t')) end -= 1;
  const trimmed = line.slice(0, end);
  if (!trimmed.endsWith('"')) return false;
  const colonIdx = line.indexOf(':');
  let searchFrom = 0;
  for (;;) {
    const p = line.indexOf('said,', searchFrom);
    if (p === -1) return false;
    searchFrom = p + 1;
    if (p === 0 || (colonIdx !== -1 && colonIdx < p)) continue;
    const tail = line.slice(p + 5);
    const strippedTail = tail.trimStart();
    if (!strippedTail.startsWith('"')) continue;
    const openingIdx = p + 5 + (tail.length - strippedTail.length);
    if (openingIdx < trimmed.length - 1) return true;
  }
}

function redactChatLines(block: string): string {
  if (!block.includes('said,')) return block;
  return block
    .split('\n')
    .map((ln) => (isChatLine(ln) ? '[chat redacted]' : ln))
    .join('\n');
}

function sanitizeBlockNames(block: string, nameMap: Map<string, string>): string {
  let sanitized = redactChatLines(block)
    .replace(/^([ \t]*\d+:[ \t]*)([^,\r\n \t][^,\r\n]*)(,.*)$/gm, '$1Redacted$3')
    .replace(/(Hand #|Game #)[\w-]+/g, '$1REDACTED')
    .replace(/(Tournament #)[\w-]+/g, '$1REDACTED');
  const sortedNames = [...nameMap.keys()].sort((a, b) => b.length - a.length);
  for (const rawName of sortedNames) {
    const replacement = nameMap.get(rawName);
    if (rawName && replacement) {
      sanitized = sanitized.split(rawName).join(replacement);
    }
  }
  return sanitized;
}

interface TextRegimeResult {
  regimeSeal: IcmRegimeSeal;
  exclusionReason: string | null;
  structureId: string | null;
  payouts: number[];
  buyinUsd: number;
}

function trySummaryCompleteRegime(
  summary: TournamentSummary | null,
  tourneyId: string | null,
  totalStack: number,
  nAlive: number,
  buyinUsd: number,
): TextRegimeResult | null {
  if (
    summary === null ||
    summary.fullPrizes.length === 0 ||
    summary.declaredTotalChips === null ||
    !(summary.tournamentId === null || tourneyId === null || summary.tournamentId === tourneyId)
  ) {
    return null;
  }
  const tol = Math.max(1, 0.005 * summary.declaredTotalChips);
  if (Math.abs(totalStack - summary.declaredTotalChips) <= tol && nAlive >= 2) {
    return {
      regimeSeal: 'EXACT_ICM_STATE',
      exclusionReason: null,
      structureId: 'summary-complete',
      payouts: summary.fullPrizes.slice(0, nAlive),
      buyinUsd,
    };
  }
  return null;
}

function tryInlineCompleteField(
  preCardsText: string,
  totalStack: number,
  nAlive: number,
  buyinUsd: number,
): TextRegimeResult | null {
  const inlineChips = /Total Chips:\s*([\d,]+(?:\.\d+)?)/i.exec(preCardsText);
  const inlinePayouts = /Payouts:\s*\[([^\]]+)\]/i.exec(preCardsText);
  if (!inlineChips?.[1] || !inlinePayouts?.[1] || nAlive < 2) return null;
  const declared = parseAmount(inlineChips[1]);
  const parsedPayouts = inlinePayouts[1]
    .split(',')
    .map((s) => s.trim())
    .filter(Boolean)
    .map((s) => parseAmount(s));
  const tol = Math.max(1, 0.005 * declared);
  if (parsedPayouts.length > 0 && Math.abs(totalStack - declared) <= tol) {
    return {
      regimeSeal: 'EXACT_ICM_STATE',
      exclusionReason: null,
      structureId: 'inline-complete-field',
      payouts: parsedPayouts.slice(0, nAlive),
      buyinUsd,
    };
  }
  return null;
}

function tryCanonicalStructure(
  sourceFormat: SourceFormat,
  buyinToken: string,
  tableMax: number,
  totalStack: number,
  nAlive: number,
  buyinUsd: number,
): TextRegimeResult | null {
  if (sourceFormat !== 'pokerstars' || !buyinToken) return null;
  const st = CANONICAL_STRUCTURES.find((item) => item.buyin === buyinToken && item.tableMax === tableMax);
  if (!st) return null;
  const expectedTotal = st.field * st.startingStack;
  const tol = Math.max(1, 0.001 * expectedTotal);
  if (Math.abs(totalStack - expectedTotal) <= tol && nAlive >= 2) {
    return {
      regimeSeal: 'EXACT_ICM_STATE',
      exclusionReason: null,
      structureId: st.id,
      payouts: st.payoutFractions.slice(0, nAlive).map((f) => f * st.referencePrizePool),
      buyinUsd,
    };
  }
  return null;
}

function resolveTextRegime(
  sourceFormat: SourceFormat,
  buyinToken: string,
  tableMax: number,
  stacks: number[],
  tourneyId: string | null,
  summary: TournamentSummary | null,
  preCardsText: string,
): TextRegimeResult {
  const totalStack = stacks.reduce((a, b) => a + b, 0);
  const nAlive = stacks.length;
  const buyinUsd = parseBuyinUsd(buyinToken);

  const summaryResult = trySummaryCompleteRegime(summary, tourneyId, totalStack, nAlive, buyinUsd);
  if (summaryResult !== null) return summaryResult;
  const inlineResult = tryInlineCompleteField(preCardsText, totalStack, nAlive, buyinUsd);
  if (inlineResult !== null) return inlineResult;
  const canonicalResult = tryCanonicalStructure(sourceFormat, buyinToken, tableMax, totalStack, nAlive, buyinUsd);
  if (canonicalResult !== null) return canonicalResult;

  return {
    regimeSeal: 'PARTIAL_FIELD_ESTIMATE',
    exclusionReason: 'incomplete_field_or_payouts',
    structureId: null,
    payouts: [],
    buyinUsd,
  };
}

function extractStreetAndBoard(postHole: string): { street: StreetName; board: string } {
  let street: StreetName = 'preflop';
  let board = '';
  const tags: readonly [string, StreetName][] = [
    ['*** FLOP ***', 'flop'],
    ['*** TURN ***', 'turn'],
    ['*** RIVER ***', 'river'],
  ];
  for (const [tag, name] of tags) {
    const idx = postHole.indexOf(tag);
    if (idx < 0) continue;
    street = name;
    const after = postHole.slice(idx + tag.length);
    const seg = after.split('***', 1)[0] ?? '';
    const matches = [...seg.matchAll(/\[([2-9TJQKAshdc ]+)\]/g)];
    const cards = matches
      .map((m) => normalizeCards(m[1]))
      .filter((c): c is string => c !== null)
      .join('');
    board = cards.slice(0, 10);
  }
  return { street, board };
}

function resolveRaiseAmount(act: string, bb: number): number {
  const toM = /to\s+([\d,]+(?:\.\d+)?)/.exec(act);
  if (toM?.[1]) return parseAmount(toM[1]);
  const amtM = /([\d,]+(?:\.\d+)?)/.exec(act);
  if (amtM?.[1]) return parseAmount(amtM[1]);
  return bb * 2;
}

interface HeroActionState {
  heroAction: HeroAction;
  heroInvested: number;
  currentBet: number;
  potEstimate: number;
  activeActors: Set<string>;
  foldedActors: Set<string>;
}

function applyActionLine(state: HeroActionState, actor: string, isHero: boolean, act: string, bb: number): void {
  if (act.startsWith('folds')) {
    state.foldedActors.add(actor);
    if (isHero) state.heroAction = 'FOLD';
  } else if (act.startsWith('calls')) {
    state.activeActors.add(actor);
    const amtM = /([\d,]+(?:\.\d+)?)/.exec(act);
    const amt = amtM?.[1] ? parseAmount(amtM[1]) : bb;
    state.potEstimate += amt;
    if (isHero) {
      state.heroAction = 'CALL';
      state.heroInvested += amt;
    }
  } else if (act.startsWith('raises') || act.startsWith('bets')) {
    state.activeActors.add(actor);
    const amt = resolveRaiseAmount(act, bb);
    state.potEstimate += Math.max(0, amt - state.currentBet) + state.currentBet * 0.25;
    state.currentBet = Math.max(state.currentBet, amt);
    if (isHero) {
      state.heroAction = 'RAISE_SHOVE';
      state.heroInvested = Math.max(state.heroInvested, amt);
    }
  } else if (act.startsWith('checks')) {
    state.activeActors.add(actor);
    if (isHero && state.heroAction === 'FOLD') state.heroAction = 'CALL';
  }
}

function extractHeroAction(
  postHole: string,
  heroRawName: string,
  stacks: number[],
  heroIdx: number,
  bb: number,
  sb: number,
  ante: number,
): {
  heroAction: HeroAction;
  potChips: number;
  betToCallChips: number;
  heroInvestedChips: number;
  activePlayersInPot: number;
} {
  const body = postHole.split('*** SUMMARY ***', 1)[0] ?? '';
  const state: HeroActionState = {
    heroAction: 'FOLD',
    heroInvested: ante,
    currentBet: bb,
    potEstimate: sb + bb + ante * stacks.length,
    activeActors: new Set<string>(),
    foldedActors: new Set<string>(),
  };

  for (const rawLine of body.split('\n')) {
    const ln = rawLine.trim();
    if (!ln || ln.startsWith('***') || ln.startsWith('Dealt to') || ln.startsWith('Uncalled bet')) continue;
    const sep = ln.indexOf(':');
    if (sep < 0) continue;
    const actor = ln.slice(0, sep).trim();
    const act = ln.slice(sep + 1).trim().toLowerCase();
    applyActionLine(state, actor, actor === heroRawName, act, bb);
  }

  const potM = TOTAL_POT_RE.exec(postHole);
  if (potM?.[1]) {
    const parsedPot = parseAmount(potM[1]);
    if (parsedPot > 0) state.potEstimate = parsedPot;
  }

  const heroStack = stacks[heroIdx] ?? bb * 10;
  const betToCall = Math.min(heroStack, Math.max(bb * 0.5, state.currentBet - Math.min(state.heroInvested, state.currentBet * 0.5)));
  const nonFolded = Math.max(2, stacks.length - state.foldedActors.size);
  const activeInPot = Math.max(2, Math.min(stacks.length, state.activeActors.size >= 2 ? state.activeActors.size : Math.min(nonFolded, 3)));
  return {
    heroAction: state.heroAction,
    potChips: Math.max(bb, state.potEstimate),
    betToCallChips: Math.max(bb * 0.5, betToCall),
    heroInvestedChips: Math.min(heroStack, state.heroInvested),
    activePlayersInPot: activeInPot,
  };
}

function resolveTextBlinds(headerRest: string, preCards: string): { sb: number; bb: number } {
  const blindsM = BLINDS_RE.exec(headerRest);
  if (blindsM?.[1] && blindsM?.[2]) {
    return { sb: parseAmount(blindsM[1]), bb: parseAmount(blindsM[2]) };
  }
  const sbM = SB_RE.exec(preCards);
  const bbM = BB_RE.exec(preCards);
  return {
    sb: sbM?.[1] ? parseAmount(sbM[1]) : 0.5,
    bb: bbM?.[1] ? parseAmount(bbM[1]) : 1,
  };
}

interface TextHandContext {
  sourceFormat: SourceFormat;
  headerRest: string;
  buyinToken: string;
  tourneyId: string | null;
  preCards: string;
  postHole: string;
  tableM: RegExpExecArray;
  seatMatches: SeatLine[];
}

function prepareTextHand(block: string, summary: TournamentSummary | null): TextHandContext | { violation: string } {
  const scopeViolation = classifyTextScopeViolation(block, summary?.summaryHeader ?? null);
  if (scopeViolation !== null) return { violation: scopeViolation };

  const psM = PS_HEADER_RE.exec(block);
  const ggM = psM ? null : GG_HEADER_RE.exec(block);
  if (!psM && !ggM) return { violation: 'unsupported_non_nlhe_mtt' };

  const sourceFormat: SourceFormat = psM ? 'pokerstars' : 'ggpoker';
  const tourneyId = (psM ? psM[2] : ggM?.[2]) ?? null;
  const buyinToken = psM?.[3] ?? '';
  const headerRest = ((psM ? psM[4] : ggM?.[3]) ?? '').replace(CURRENCY_PREFIX_RE, '');
  if (!NLHE_GAME_RE.test(headerRest)) return { violation: 'unsupported_non_nlhe_mtt' };

  const holeParts = block.split('*** HOLE CARDS ***');
  const preCards = holeParts[0] ?? '';
  const postHole = holeParts.slice(1).join('*** HOLE CARDS ***');

  const dealtAnyM = postHole ? DEALT_ANY_CARDS_RE.exec(postHole) : null;
  if (dealtAnyM?.[1] && dealtAnyM[1].replace(/\s+/g, '').length !== 4) {
    return { violation: 'unsupported_non_nlhe_mtt' };
  }

  const tableM = TABLE_RE.exec(preCards);
  const seatMatches = parseSeatLines(preCards);
  if (!tableM || seatMatches.length < 2) return { violation: 'unsupported_non_nlhe_mtt' };
  return { sourceFormat, headerRest, buyinToken, tourneyId, preCards, postHole, tableM, seatMatches };
}

interface CollectedSeats {
  nameMap: Map<string, string>;
  seatLabels: string[];
  stacks: number[];
  seatNums: number[];
  bounties: number[];
  isPko: boolean;
  redactedCount: number;
  aliveIdx: number[];
}

function collectTextSeats(
  seatMatches: SeatLine[],
  heroRawName: string | null,
  headerRest: string,
  buyinToken: string,
): CollectedSeats | null {
  const { nameMap, seatLabels: rawLabels, redactedCount } = buildNameMap(seatMatches, heroRawName);
  const stacksAll = seatMatches.map((m) => parseAmount(m.stack));
  const seatNumsAll = seatMatches.map((m) => Number(m.seatNum));
  const bountiesAll = seatMatches.map((m) => (m.bounty ? parseAmount(m.bounty) : 0));
  const isPko = bountiesAll.some((b) => b > 0) || PKO_TAG_RE.test(`${headerRest} ${buyinToken}`);

  const aliveIdx: number[] = [];
  for (let i = 0; i < stacksAll.length; i++) {
    if ((stacksAll[i] ?? 0) > 0) aliveIdx.push(i);
  }
  if (aliveIdx.length < 2) return null;

  return {
    nameMap,
    seatLabels: aliveIdx.map((i) => rawLabels[i] ?? 'Villain_1'),
    stacks: aliveIdx.map((i) => stacksAll[i] ?? 0),
    seatNums: aliveIdx.map((i) => seatNumsAll[i] ?? 1),
    bounties: aliveIdx.map((i) => bountiesAll[i] ?? 0),
    isPko,
    redactedCount,
    aliveIdx,
  };
}

function resolveButtonHeroPositions(
  stacks: number[],
  seatNums: number[],
  seatLabels: string[],
  tableM: RegExpExecArray,
): { buttonIdx: number; heroIdx: number; primaryVillainIdx: number } {
  const btnSeat = tableM[3] ? Number(tableM[3]) : (seatNums[0] ?? 1);
  const buttonIdx = Math.max(0, seatNums.indexOf(btnSeat));
  const heroIdx = Math.max(0, seatLabels.indexOf('Hero'));
  let primaryVillainIdx = heroIdx === 0 ? 1 : 0;
  for (let i = 0; i < stacks.length; i++) {
    if (i === heroIdx) continue;
    if ((stacks[i] ?? 0) > (stacks[primaryVillainIdx] ?? -1)) primaryVillainIdx = i;
  }
  return { buttonIdx, heroIdx, primaryVillainIdx };
}

function parseSingleTextHand(
  block: string,
  handIndex: number,
  summary: TournamentSummary | null,
): { record: SanitizedHandRecord; sanitizedBlock: string; redactedCount: number; violation: null } | { violation: string } {
  const prepared = prepareTextHand(block, summary);
  if ('violation' in prepared) return prepared;
  const { sourceFormat, headerRest, buyinToken, tourneyId, preCards, postHole, tableM, seatMatches } = prepared;

  const dealtM = postHole ? DEALT_TO_RE.exec(postHole) : null;
  const heroRawName = dealtM?.[1]?.trim() ?? null;
  const heroCards = normalizeCards(dealtM?.[2]);

  const seats = collectTextSeats(seatMatches, heroRawName, headerRest, buyinToken);
  if (seats === null) return { violation: 'unsupported_non_nlhe_mtt' };
  const { nameMap, seatLabels, stacks, seatNums, bounties, isPko, redactedCount, aliveIdx } = seats;

  const tableMax = Number(tableM[2] ?? stacks.length);
  const { buttonIdx, heroIdx, primaryVillainIdx } = resolveButtonHeroPositions(stacks, seatNums, seatLabels, tableM);

  const anteMatches = [...preCards.matchAll(ANTE_ALL_RE)];
  const { sb, bb: resolvedBb } = resolveTextBlinds(headerRest, preCards);
  let bb = resolvedBb;
  if (bb <= 0) bb = 1;
  const ante = anteMatches[0]?.[1] ? parseAmount(anteMatches[0][1]) : 0;
  if (anteMatches.length === 1 && stacks.length >= 3 && ante >= 0.5 * bb) {
    return { violation: 'unsupported_bb_ante' };
  }

  const regime = resolveTextRegime(sourceFormat, buyinToken, tableMax, stacks, tourneyId, summary, preCards);
  const { street, board } = extractStreetAndBoard(postHole);
  const fallbackHeroRaw = (seatMatches[aliveIdx[heroIdx] ?? 0]?.name ?? 'Hero').trim();
  const actionInfo = extractHeroAction(postHole, heroRawName ?? fallbackHeroRaw, stacks, heroIdx, bb, sb, ante);

  const record: SanitizedHandRecord = {
    handIndex,
    sourceFormat,
    regimeSeal: regime.regimeSeal,
    exclusionReason: regime.exclusionReason,
    structureId: regime.structureId,
    buyinUsd: regime.buyinUsd,
    isPko,
    smallBlind: sb,
    bigBlind: bb,
    ante,
    tableMax,
    buttonIdx,
    stacks,
    tablePlayerCount: stacks.length,
    seatLabels,
    heroIdx,
    primaryVillainIdx,
    heroPosition: positionForSeat(heroIdx, buttonIdx, stacks.length),
    villainPosition: positionForSeat(primaryVillainIdx, buttonIdx, stacks.length),
    payouts: regime.payouts,
    bounties,
    heroCards,
    board,
    street,
    activePlayersInPot: actionInfo.activePlayersInPot,
    potChips: actionInfo.potChips,
    betToCallChips: actionInfo.betToCallChips,
    heroInvestedChips: actionInfo.heroInvestedChips,
    heroAction: actionInfo.heroAction,
    hrcDeclaredEquity: null,
  };

  return { record, sanitizedBlock: sanitizeBlockNames(block, nameMap), redactedCount, violation: null };
}

function parseHrcPrizes(raw: unknown): number[] {
  if (Array.isArray(raw)) {
    return raw.filter((v): v is number => typeof v === 'number' && Number.isFinite(v) && v >= 0);
  }
  if (typeof raw === 'object' && raw !== null) {
    const entries: [number, number][] = [];
    for (const [k, v] of Object.entries(raw as Record<string, unknown>)) {
      const rank = Number(k);
      const val = Number(v);
      if (Number.isInteger(rank) && Number.isFinite(val) && val >= 0) entries.push([rank, val]);
    }
    entries.sort((a, b) => a[0] - b[0]);
    return entries.map((e) => e[1]);
  }
  return [];
}

function hrcStringField(obj: Record<string, unknown>, key: string, fallback: string): string {
  const v = obj[key];
  return typeof v === 'string' ? v : fallback;
}

function resolveHrcAction(obj: Record<string, unknown>): HeroAction {
  const rawAction = hrcStringField(obj, 'hero_action', 'CALL').toUpperCase() as HeroAction;
  return VALID_ACTIONS.has(rawAction) ? rawAction : 'CALL';
}

function resolveHrcEquity(obj: Record<string, unknown>): number | null {
  const rawEq = obj['hero_equity'];
  return typeof rawEq === 'number' && Number.isFinite(rawEq) ? Math.max(0.01, Math.min(0.99, rawEq)) : null;
}

function resolveHrcBuyinUsd(obj: Record<string, unknown>, payouts: number[], nPlayers: number): number {
  const buyinRaw = obj['buyin_usd'];
  if (typeof buyinRaw === 'number' && Number.isFinite(buyinRaw)) return Math.max(0.5, buyinRaw);
  const poolSum = payouts.reduce((a, b) => a + b, 0);
  if (poolSum > 0) return Math.max(1, Number((poolSum / Math.max(nPlayers, 1)).toFixed(2)));
  return 10;
}

interface HrcRegimeResult {
  regimeSeal: IcmRegimeSeal;
  exclusionReason: string | null;
  payouts: number[];
}

function resolveHrcRegime(
  payouts: number[],
  totalChips: number,
  declaredChips: number | null,
  nPlayers: number,
): HrcRegimeResult {
  if (payouts.length === 0) {
    return { regimeSeal: 'PARTIAL_FIELD_ESTIMATE', exclusionReason: 'missing_payout_structure', payouts: [] };
  }
  if (declaredChips !== null && Math.abs(totalChips - declaredChips) > Math.max(1, 0.01 * declaredChips)) {
    return { regimeSeal: 'PARTIAL_FIELD_ESTIMATE', exclusionReason: 'incomplete_field_chip_mismatch', payouts: [] };
  }
  const regimeSeal: IcmRegimeSeal = nPlayers <= 10 ? 'EXACT_ICM_STATE' : 'EXACT_FIELD_CLUSTER_N10';
  return { regimeSeal, exclusionReason: null, payouts };
}

function hrcBounties(rawBounties: unknown, nPlayers: number): number[] {
  if (Array.isArray(rawBounties) && rawBounties.length === nPlayers) {
    return rawBounties.map((b) => Math.max(0, Number(b) || 0));
  }
  return new Array<number>(nPlayers).fill(0);
}

function hrcCardsAndBoard(obj: Record<string, unknown>): { heroCards: string | null; board: string } {
  return {
    heroCards: typeof obj['hero_cards'] === 'string' ? normalizeCards(obj['hero_cards']) : null,
    board: typeof obj['board'] === 'string' ? (normalizeCards(obj['board']) ?? '') : '',
  };
}

function hrcStreet(obj: Record<string, unknown>): StreetName {
  const raw = hrcStringField(obj, 'street', 'preflop').toLowerCase() as StreetName;
  return VALID_STREETS.has(raw) ? raw : 'preflop';
}

function hrcExactPayouts(payouts: number[], regimeSeal: IcmRegimeSeal, limit: number): number[] {
  return regimeSeal === 'EXACT_ICM_STATE' || regimeSeal === 'EXACT_FIELD_CLUSTER_N10' ? payouts.slice(0, limit) : [];
}

function hrcStructureId(regimeSeal: IcmRegimeSeal, kind: 'hrc-native' | 'hrc-explicit'): string | null {
  return regimeSeal === 'EXACT_ICM_STATE' || regimeSeal === 'EXACT_FIELD_CLUSTER_N10' ? kind : null;
}

function hrcInvestedChips(obj: Record<string, unknown>, ante: number): number {
  return Math.max(0, Number(obj['hero_invested'] ?? ante) || 0);
}

function hrcRedactedFlag(obj: Record<string, unknown>): number {
  return obj['player_names'] || obj['account_id'] ? 1 : 0;
}

function reconcileHrcScale(rawTable: number[], rawOther: number[], declaredChips: number | null): number {
  if (declaredChips === null || rawTable.length === 0) return 1;
  const sumTable = rawTable.reduce((a, b) => a + b, 0);
  const sumOther = rawOther.reduce((a, b) => a + b, 0);
  return Math.abs(sumTable / 100 + sumOther - declaredChips) < Math.abs(sumTable + sumOther - declaredChips) ? 100 : 1;
}

function hrcNativeBlinds(rawBlinds: number[], scale: number): { sb: number; bb: number; ante: number } {
  const bb = rawBlinds[0] && rawBlinds[0] > 0 ? rawBlinds[0] / scale : 1;
  const sb = rawBlinds[1] && rawBlinds[1] >= 0 ? rawBlinds[1] / scale : bb * 0.5;
  const ante = rawBlinds[2] && rawBlinds[2] >= 0 ? rawBlinds[2] / scale : 0;
  return { sb, bb, ante };
}

function parseHrcNativeSpot(obj: Record<string, unknown>, handIndex: number): { record: SanitizedHandRecord; redactedCount: number } {
  const handdata = (obj['handdata'] ?? {}) as Record<string, unknown>;
  const eqmodel = (obj['eqmodel'] ?? {}) as Record<string, unknown>;
  const rawTable = Array.isArray(handdata['stacks']) ? (handdata['stacks'] as unknown[]).map(Number) : [];
  const rawOther = Array.isArray(eqmodel['otherstacks']) ? (eqmodel['otherstacks'] as unknown[]).map(Number) : [];
  const rawBlinds = Array.isArray(handdata['blinds']) ? (handdata['blinds'] as unknown[]).map(Number) : [1, 0.5, 0];
  const structure = (eqmodel['structure'] ?? {}) as Record<string, unknown>;
  const declaredChips = typeof structure['chips'] === 'number' && Number.isFinite(structure['chips']) ? structure['chips'] : null;

  const scale = reconcileHrcScale(rawTable, rawOther, declaredChips);
  const tableStacks = rawTable.map((s) => s / scale).filter((s) => Number.isFinite(s) && s > 0);
  const otherStacks = rawOther.filter((s) => Number.isFinite(s) && s > 0);
  const allStacks = [...tableStacks, ...otherStacks];
  if (allStacks.length < 2) throw new Error('Spot HRC inválido: menos de 2 stacks ativos.');

  const { sb, bb, ante } = hrcNativeBlinds(rawBlinds, scale);
  const regime = resolveHrcRegime(
    parseHrcPrizes(structure['prizes']),
    allStacks.reduce((a, b) => a + b, 0),
    declaredChips,
    allStacks.length,
  );

  const tableCount = tableStacks.length;
  const seatLabels = allStacks.map((_, i) => (i === 0 ? 'Hero' : `Villain_${i}`));
  const bounties = hrcBounties(eqmodel['bounties'] ?? obj['bounties'], allStacks.length);
  const isPko = hrcStringField(eqmodel, 'id', '').toLowerCase() === 'pko' || bounties.some((b) => b > 0);

  const heroAction: HeroAction = resolveHrcAction(obj);
  const hrcEq = resolveHrcEquity(obj);
  const buyinUsd = resolveHrcBuyinUsd(obj, regime.payouts, allStacks.length);
  const { heroCards, board } = hrcCardsAndBoard(obj);

  const record: SanitizedHandRecord = {
    handIndex,
    sourceFormat: 'hrc',
    regimeSeal: regime.regimeSeal,
    exclusionReason: regime.exclusionReason,
    structureId: hrcStructureId(regime.regimeSeal, 'hrc-native'),
    buyinUsd,
    isPko,
    smallBlind: sb,
    bigBlind: bb,
    ante,
    tableMax: Math.max(2, Math.min(9, tableCount)),
    buttonIdx: 0,
    stacks: allStacks,
    tablePlayerCount: tableCount,
    seatLabels,
    heroIdx: 0,
    primaryVillainIdx: 1,
    heroPosition: positionForSeat(0, 0, tableCount),
    villainPosition: positionForSeat(1, 0, tableCount),
    payouts: hrcExactPayouts(regime.payouts, regime.regimeSeal, allStacks.length),
    bounties,
    heroCards,
    board,
    street: hrcStreet(obj),
    activePlayersInPot: Math.max(2, Math.min(tableCount, Number(obj['active_players'] ?? 2) || 2)),
    potChips: Math.max(bb, Number(obj['pot'] ?? sb + bb + ante * tableCount) || bb),
    betToCallChips: Math.max(bb * 0.5, Number(obj['bet_to_call'] ?? Math.min(allStacks[0] ?? bb, bb * 2.5)) || bb),
    heroInvestedChips: hrcInvestedChips(obj, ante),
    heroAction,
    hrcDeclaredEquity: hrcEq,
  };
  return { record, redactedCount: hrcRedactedFlag(obj) };
}

function hrcSimpleBlinds(obj: Record<string, unknown>): { sb: number; bb: number; ante: number } {
  const blinds = obj['blinds'];
  let sb: number;
  let bb: number;
  let ante: number;
  if (Array.isArray(blinds) && blinds.length >= 2) {
    sb = Number(blinds[0]) || 0.5;
    bb = Number(blinds[1]) || 1;
    ante = Number(blinds[2] ?? 0) || 0;
  } else {
    sb = Number(obj['sb'] ?? 0.5) || 0.5;
    bb = Number(obj['bb'] ?? 1) || 1;
    ante = Number(obj['ante'] ?? 0) || 0;
  }
  if (bb <= 0) bb = 1;
  return { sb, bb, ante };
}

function hrcSimpleVillainIdx(obj: Record<string, unknown>, heroIdx: number, n: number): number {
  let villainIdx = Math.trunc(Number(obj['villain_idx'] ?? (heroIdx === 0 ? 1 : 0)) || 0);
  if (villainIdx === heroIdx || villainIdx < 0 || villainIdx >= n) villainIdx = (heroIdx + 1) % n;
  return villainIdx;
}

function hrcCountRedactedKeys(obj: Record<string, unknown>): number {
  let redactedCount = 0;
  if (Array.isArray(obj['player_names'])) {
    redactedCount += obj['player_names'].filter((nm) => typeof nm === 'string' && !SAFE_LABEL_RE.test(nm)).length;
  }
  if (Array.isArray(obj['players'])) redactedCount += obj['players'].length;
  for (const key of ['account_id', 'player_id', 'nick', 'screen_name']) {
    if (key in obj) redactedCount++;
  }
  return redactedCount;
}

function hrcSeatLabels(n: number, heroIdx: number): string[] {
  let vCount = 0;
  return Array.from({ length: n }, (_, i) => (i === heroIdx ? 'Hero' : `Villain_${++vCount}`));
}

function hrcPosition(posRaw: string, seatIdx: number, buttonIdx: number, n: number): string {
  return VALID_POSITIONS.has(posRaw) ? posRaw : positionForSeat(seatIdx, buttonIdx, n);
}

function parseHrcSimpleSpot(obj: Record<string, unknown>, handIndex: number): { record: SanitizedHandRecord; redactedCount: number } {
  const rawStacks = obj['stacks'];
  if (!Array.isArray(rawStacks) || rawStacks.length < 2) {
    throw new Error('Spot HRC estruturado requer ao menos 2 stacks.');
  }
  const stacks = rawStacks.map(Number);
  if (stacks.some((s) => !Number.isFinite(s) || s <= 0)) {
    throw new Error('Stacks HRC devem ser finitos e positivos.');
  }
  const declaredChips = typeof obj['total_chips'] === 'number' && Number.isFinite(obj['total_chips']) ? obj['total_chips'] : null;
  const regime = resolveHrcRegime(
    parseHrcPrizes(obj['payouts']),
    stacks.reduce((a, b) => a + b, 0),
    declaredChips,
    stacks.length,
  );

  const { sb, bb, ante } = hrcSimpleBlinds(obj);
  const n = stacks.length;
  const heroIdx = Math.max(0, Math.min(n - 1, Math.trunc(Number(obj['hero_idx'] ?? 0) || 0)));
  const villainIdx = hrcSimpleVillainIdx(obj, heroIdx, n);
  const buttonIdx = (((Math.trunc(Number(obj['button_idx'] ?? 0) || 0)) % n) + n) % n;

  const redactedCount = hrcCountRedactedKeys(obj);
  const seatLabels = hrcSeatLabels(n, heroIdx);
  const bounties = hrcBounties(obj['bounties'], n);
  const isPko = Boolean(obj['is_pko']) || bounties.some((b) => b > 0);

  const heroPosition = hrcPosition(hrcStringField(obj, 'hero_position', '').toUpperCase(), heroIdx, buttonIdx, n);
  const villainPosition = hrcPosition(hrcStringField(obj, 'villain_position', '').toUpperCase(), villainIdx, buttonIdx, n);

  const heroAction: HeroAction = resolveHrcAction(obj);
  const hrcEq = resolveHrcEquity(obj);
  const buyinUsd = resolveHrcBuyinUsd(obj, regime.payouts, n);
  const { heroCards, board } = hrcCardsAndBoard(obj);

  const record: SanitizedHandRecord = {
    handIndex,
    sourceFormat: 'hrc',
    regimeSeal: regime.regimeSeal,
    exclusionReason: regime.exclusionReason,
    structureId: hrcStructureId(regime.regimeSeal, 'hrc-explicit'),
    buyinUsd,
    isPko,
    smallBlind: sb,
    bigBlind: bb,
    ante,
    tableMax: Math.max(2, Math.min(9, n)),
    buttonIdx,
    stacks,
    tablePlayerCount: n,
    seatLabels,
    heroIdx,
    primaryVillainIdx: villainIdx,
    heroPosition,
    villainPosition,
    payouts: hrcExactPayouts(regime.payouts, regime.regimeSeal, n),
    bounties,
    heroCards,
    board,
    street: hrcStreet(obj),
    activePlayersInPot: Math.max(2, Math.min(n, Number(obj['active_players'] ?? 2) || 2)),
    potChips: Math.max(bb, Number(obj['pot'] ?? sb + bb + ante * n) || bb),
    betToCallChips: Math.max(bb * 0.5, Number(obj['bet_to_call'] ?? Math.min(stacks[heroIdx] ?? bb, bb * 2.5)) || bb),
    heroInvestedChips: hrcInvestedChips(obj, ante),
    heroAction,
    hrcDeclaredEquity: hrcEq,
  };
  return { record, redactedCount };
}

function fingerprintRecords(records: SanitizedHandRecord[]): string {
  const canonical = records.map((r) => [
    r.handIndex,
    r.sourceFormat,
    r.regimeSeal,
    r.structureId,
    Number(r.buyinUsd.toFixed(4)),
    r.isPko,
    Number(r.smallBlind.toFixed(4)),
    Number(r.bigBlind.toFixed(4)),
    Number(r.ante.toFixed(4)),
    r.buttonIdx,
    r.stacks.map((s) => Number(s.toFixed(4))),
    r.payouts.map((p) => Number(p.toFixed(4))),
    r.bounties.map((b) => Number(b.toFixed(4))),
    r.heroIdx,
    r.primaryVillainIdx,
    r.heroAction,
    r.activePlayersInPot,
    Number(r.potChips.toFixed(4)),
    Number(r.betToCallChips.toFixed(4)),
  ]);
  return sha256HexSync(JSON.stringify(canonical));
}

function extractHrcItems(parsed: unknown): unknown[] {
  if (
    typeof parsed === 'object' &&
    parsed !== null &&
    !Array.isArray(parsed) &&
    Array.isArray((parsed as Record<string, unknown>)['spots'])
  ) {
    return (parsed as Record<string, unknown>)['spots'] as unknown[];
  }
  if (Array.isArray(parsed)) return parsed;
  if (typeof parsed === 'object' && parsed !== null) return [parsed];
  throw new Error(UNSUPPORTED_MSG);
}

function parseHrcSpot(recObj: Record<string, unknown>, handIndex: number): { record: SanitizedHandRecord; redactedCount: number } {
  if ('handdata' in recObj && 'eqmodel' in recObj) return parseHrcNativeSpot(recObj, handIndex);
  if ('stacks' in recObj) return parseHrcSimpleSpot(recObj, handIndex);
  throw new Error(UNSUPPORTED_MSG);
}

function parseHrcJsonBatch(rawText: string, maxHands: number): ParsedBatchResult {
  let parsed: unknown;
  try {
    parsed = JSON.parse(rawText);
  } catch {
    throw new Error(UNSUPPORTED_MSG);
  }
  const items = extractHrcItems(parsed);

  const records: SanitizedHandRecord[] = [];
  const outOfScopeCounts: Record<string, number> = {};
  let totalRedacted = 0;
  for (const item of items.slice(0, maxHands)) {
    if (typeof item !== 'object' || item === null || Array.isArray(item)) throw new Error(UNSUPPORTED_MSG);
    const recObj = item as Record<string, unknown>;
    const violation = classifyHrcScopeViolation(recObj);
    if (violation !== null) {
      outOfScopeCounts[violation] = (outOfScopeCounts[violation] ?? 0) + 1;
      continue;
    }
    const res = parseHrcSpot(recObj, records.length + 1);
    records.push(res.record);
    totalRedacted += res.redactedCount;
  }
  const excludedTotal = Object.values(outOfScopeCounts).reduce((a, b) => a + b, 0);
  if (records.length === 0) {
    if (excludedTotal > 0) throw new Error(buildScopeErrorMsg(outOfScopeCounts));
    throw new Error(UNSUPPORTED_MSG);
  }

  return {
    sourceFormat: 'hrc',
    totalHandsRead: items.length,
    sanitizedHands: records,
    truncatedByLimit: items.length > maxHands,
    piiTokensRedacted: totalRedacted,
    sanitizedFingerprint: fingerprintRecords(records),
    outOfScopeExcluded: excludedTotal,
    outOfScopeReasons: outOfScopeCounts,
  };
}

function parseHrcTextBlock(block: string, handIndex: number): { record: SanitizedHandRecord; redactedCount: number } | null {
  const stacksM = /Stacks:\s*\[?([0-9.,\s]+)\]?/i.exec(block);
  if (!stacksM?.[1]) return null;
  const payoutsM = /Payouts:\s*\[?([0-9.,\s]+)\]?/i.exec(block);
  const blindsM = /Blinds:\s*([\d.]+)\s*\/\s*([\d.]+)(?:\s*\/\s*([\d.]+))?/i.exec(block);
  const actionM = /Action:\s*(FOLD|CALL|RAISE_SHOVE|SHOVE|PUSH|RAISE)/i.exec(block);
  const cardsM = /Hero(?:Cards)?:\s*([2-9TJQKAshdc ]{4,5})/i.exec(block);
  const eqM = /Equity:\s*([\d.]+)/i.exec(block);
  const potM = /Pot:\s*([\d.]+)/i.exec(block);
  const callM = /(?:ToCall|Call):\s*([\d.]+)/i.exec(block);
  const rawAct = (actionM?.[1] ?? 'CALL').toUpperCase();
  const normAct = rawAct === 'SHOVE' || rawAct === 'PUSH' || rawAct === 'RAISE' ? 'RAISE_SHOVE' : rawAct;
  const spot: Record<string, unknown> = {
    stacks: stacksM[1].split(',').map((s) => s.trim()).filter(Boolean).map(parseAmount),
    payouts: payoutsM?.[1] ? payoutsM[1].split(',').map((s) => s.trim()).filter(Boolean).map(parseAmount) : [],
    sb: blindsM?.[1] ? Number(blindsM[1]) : 0.5,
    bb: blindsM?.[2] ? Number(blindsM[2]) : 1,
    ante: blindsM?.[3] ? Number(blindsM[3]) : 0,
    hero_action: normAct,
  };
  if (cardsM?.[1]) spot['hero_cards'] = cardsM[1].trim();
  if (eqM?.[1]) {
    const v = Number(eqM[1]);
    spot['hero_equity'] = v > 1 ? v / 100 : v;
  }
  if (potM?.[1]) spot['pot'] = Number(potM[1]);
  if (callM?.[1]) spot['bet_to_call'] = Number(callM[1]);
  const redactedHere = /Players:|Names:/i.test(block) ? 1 : 0;
  const res = parseHrcSimpleSpot(spot, handIndex);
  return { record: res.record, redactedCount: redactedHere + res.redactedCount };
}

function splitHrcBlocks(rawText: string): string[] {
  const blocks: string[] = [];
  let current: string[] = [];
  for (const line of rawText.split('\n')) {
    if (/^[ \t]*-{3,}[ \t]*$/.test(line)) {
      const block = current.join('\n').trim();
      if (block) blocks.push(block);
      current = [];
    } else {
      current.push(line);
    }
  }
  const tail = current.join('\n').trim();
  if (tail) blocks.push(tail);
  return blocks;
}

function parseHrcTextBatch(rawText: string, maxHands: number): ParsedBatchResult {
  const blocks = splitHrcBlocks(rawText);
  const records: SanitizedHandRecord[] = [];
  let totalRedacted = 0;
  for (const [idx, block] of blocks.slice(0, maxHands).entries()) {
    const parsedBlock = parseHrcTextBlock(block, idx + 1);
    if (parsedBlock === null) continue;
    records.push(parsedBlock.record);
    totalRedacted += parsedBlock.redactedCount;
  }
  if (records.length === 0) throw new Error(UNSUPPORTED_MSG);
  return {
    sourceFormat: 'hrc',
    totalHandsRead: blocks.length,
    sanitizedHands: records,
    truncatedByLimit: blocks.length > maxHands,
    piiTokensRedacted: totalRedacted,
    sanitizedFingerprint: fingerprintRecords(records),
    outOfScopeExcluded: 0,
    outOfScopeReasons: {},
  };
}

export function sanitizeAndParseHandHistory(rawText: string, maxHands = MAX_AUDITOR_HANDS): ParsedBatchResult {
  const normalized = validateRawText(rawText);
  const limit = Math.max(1, Math.min(MAX_AUDITOR_HANDS, Math.trunc(maxHands) || MAX_AUDITOR_HANDS));
  const stripped = normalized.trimStart();

  if (stripped.startsWith('{') || stripped.startsWith('[')) {
    return parseHrcJsonBatch(stripped, limit);
  }

  const summary = extractTournamentSummary(normalized);
  const handBlocks = normalized
    .split(HAND_SPLIT_RE)
    .map((c) => c.trim())
    .filter((c) => c && ANY_HAND_START_RE.test(c));

  if (handBlocks.length === 0) {
    if (/Stacks:\s*\[?[0-9.,\s]+\]?/i.test(normalized)) {
      return parseHrcTextBatch(normalized, limit);
    }
    throw new Error(UNSUPPORTED_MSG);
  }

  const records: SanitizedHandRecord[] = [];
  const outOfScopeCounts: Record<string, number> = {};
  let totalRedacted = 0;
  let detectedFormat: SourceFormat = 'unknown';

  for (const block of handBlocks.slice(0, limit)) {
    const parsed = parseSingleTextHand(block, records.length + 1, summary);
    if (parsed.violation !== null) {
      outOfScopeCounts[parsed.violation] = (outOfScopeCounts[parsed.violation] ?? 0) + 1;
      continue;
    }
    if (detectedFormat === 'unknown') detectedFormat = parsed.record.sourceFormat;
    records.push(parsed.record);
    totalRedacted += parsed.redactedCount;
  }
  const excludedTotal = Object.values(outOfScopeCounts).reduce((a, b) => a + b, 0);
  if (records.length === 0) {
    if (excludedTotal > 0) throw new Error(buildScopeErrorMsg(outOfScopeCounts));
    throw new Error(UNSUPPORTED_MSG);
  }

  return {
    sourceFormat: detectedFormat,
    totalHandsRead: handBlocks.length,
    sanitizedHands: records,
    truncatedByLimit: handBlocks.length > limit,
    piiTokensRedacted: totalRedacted,
    sanitizedFingerprint: fingerprintRecords(records),
    outOfScopeExcluded: excludedTotal,
    outOfScopeReasons: outOfScopeCounts,
  };
}

export function sanitizeRawHandHistoryText(rawText: string): { sanitizedText: string; piiTokensRedacted: number } {
  const normalized = validateRawText(rawText);
  const stripped = normalized.trimStart();
  if (stripped.startsWith('{') || stripped.startsWith('[')) {
    const batch = parseHrcJsonBatch(stripped, MAX_AUDITOR_HANDS);
    return {
      sanitizedText: JSON.stringify({
        source_format: batch.sourceFormat,
        total_hands_read: batch.totalHandsRead,
        spots: batch.sanitizedHands.map((h) => ({
          hand_index: h.handIndex,
          regime_seal: h.regimeSeal,
          seat_labels: h.seatLabels,
          stacks: h.stacks,
          payouts: h.payouts,
          bounties: h.bounties,
          hero_position: h.heroPosition,
          hero_action: h.heroAction,
        })),
      }),
      piiTokensRedacted: batch.piiTokensRedacted,
    };
  }

  const summary = extractTournamentSummary(normalized);
  const handBlocks = normalized
    .split(HAND_SPLIT_RE)
    .map((c) => c.trim())
    .filter((c) => c && ANY_HAND_START_RE.test(c));

  if (handBlocks.length === 0) {
    const batch = parseHrcTextBatch(normalized, MAX_AUDITOR_HANDS);
    return {
      sanitizedText: JSON.stringify({ source_format: 'hrc', spots: batch.sanitizedHands.length }),
      piiTokensRedacted: batch.piiTokensRedacted,
    };
  }

  const sanitizedBlocks: string[] = [];
  const outOfScopeCounts: Record<string, number> = {};
  let totalRedacted = 0;
  for (const block of handBlocks.slice(0, MAX_AUDITOR_HANDS)) {
    const parsed = parseSingleTextHand(block, sanitizedBlocks.length + 1, summary);
    if (parsed.violation !== null) {
      outOfScopeCounts[parsed.violation] = (outOfScopeCounts[parsed.violation] ?? 0) + 1;
      continue;
    }
    sanitizedBlocks.push(parsed.sanitizedBlock);
    totalRedacted += parsed.redactedCount;
  }
  const excludedTotal = Object.values(outOfScopeCounts).reduce((a, b) => a + b, 0);
  if (sanitizedBlocks.length === 0 && excludedTotal > 0) {
    throw new Error(buildScopeErrorMsg(outOfScopeCounts));
  }
  return { sanitizedText: sanitizedBlocks.join('\n\n'), piiTokensRedacted: totalRedacted };
}
