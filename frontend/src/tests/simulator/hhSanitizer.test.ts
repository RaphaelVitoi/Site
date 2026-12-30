import {
  MAX_AUDITOR_FILE_BYTES,
  sanitizeAndParseHandHistory,
  sanitizeRawHandHistoryText,
} from '@/lib/hh-sanitizer';

const CANARIES = ['PlayerAlpha123', 'SuperSecretReg99', 'VillainBrazil777'];

const PS_EXACT = `PokerStars Hand #100200300: Tournament #900111, $9.20+$0.80 USD Hold'em No Limit - Level VII (100/200) - 2026/12/30 12:00:00 ET
Table '900111 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (5500 in chips)
Seat 2: SuperSecretReg99 (4200 in chips)
Seat 3: VillainBrazil777 (3800 in chips)
SuperSecretReg99: posts small blind 100
VillainBrazil777: posts big blind 200
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [7c 2d]
PlayerAlpha123: raises 400 to 600
SuperSecretReg99: calls 500
VillainBrazil777: folds
*** SUMMARY ***
Total pot 1400 | Rake 0`;

const GG_PARTIAL = `Poker Hand #TM112233: Tournament #445566, Daily Main $25 Hold'em No Limit - Level12(600/1200) - 2026/12/30 12:30:00
Table '77' 8-max Seat #4 is the button
Seat 1: PlayerAlpha123 (18000 in chips)
Seat 4: SuperSecretReg99 (27000 in chips)
Seat 8: VillainBrazil777 (15000 in chips)
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [Ah Qd]
SuperSecretReg99: raises 1200 to 2400
*** SUMMARY ***
Total pot 3000 | Rake 0`;

const HRC_JSON = JSON.stringify({
  spots: [
    {
      player_names: CANARIES,
      account_id: 'ACC-999-SECRET',
      stacks: [4200, 3100, 2700],
      total_chips: 10000,
      payouts: [50, 30, 20],
      blinds: [100, 200, 25],
      hero_idx: 1,
      hero_action: 'CALL',
      hero_equity: 0.31,
    },
    {
      stacks: [4200, 3100, 2700],
      total_chips: 90000,
      payouts: [50, 30, 20],
      blinds: [100, 200, 25],
      hero_action: 'CALL',
    },
  ],
});

describe('hh-sanitizer (Zero-PII & guarda de regime ICM)', () => {
  it('substitui todos os nomes reais por Hero e Villain_k em PokerStars', () => {
    const { sanitizedText, piiTokensRedacted } = sanitizeRawHandHistoryText(PS_EXACT);
    expect(piiTokensRedacted).toBe(3);
    expect(sanitizedText).toContain('Hero');
    expect(sanitizedText).toContain('Villain_1');
    for (const canary of CANARIES) {
      expect(sanitizedText).not.toContain(canary);
    }

    const batch = sanitizeAndParseHandHistory(PS_EXACT);
    expect(batch.sourceFormat).toBe('pokerstars');
    expect(batch.sanitizedHands[0]?.regimeSeal).toBe('EXACT_ICM_STATE');
    expect(batch.sanitizedHands[0]?.payouts.length).toBeGreaterThan(0);
  });

  it('marca mesa parcial de GGPoker como PARTIAL_FIELD_ESTIMATE sem payouts', () => {
    const batch = sanitizeAndParseHandHistory(GG_PARTIAL);
    expect(batch.sourceFormat).toBe('ggpoker');
    expect(batch.sanitizedHands[0]?.regimeSeal).toBe('PARTIAL_FIELD_ESTIMATE');
    expect(batch.sanitizedHands[0]?.payouts).toEqual([]);
    const serialized = JSON.stringify(batch);
    for (const canary of CANARIES) {
      expect(serialized).not.toContain(canary);
    }
  });

  it('processa lote HRC descartando nomes e detectando divergência de total_chips', () => {
    const batch = sanitizeAndParseHandHistory(HRC_JSON);
    expect(batch.sourceFormat).toBe('hrc');
    expect(batch.sanitizedHands).toHaveLength(2);
    expect(batch.sanitizedHands[0]?.regimeSeal).toBe('EXACT_ICM_STATE');
    expect(batch.sanitizedHands[1]?.regimeSeal).toBe('PARTIAL_FIELD_ESTIMATE');
    const serialized = JSON.stringify(batch);
    for (const secret of [...CANARIES, 'ACC-999-SECRET']) {
      expect(serialized).not.toContain(secret);
    }
  });

  it('rejeita entradas inválidas, vazias e acima do limite de 5 MB', () => {
    expect(() => sanitizeAndParseHandHistory('')).toThrow(/Formato não suportado/i);
    expect(() => sanitizeAndParseHandHistory('texto qualquer')).toThrow(/Formato não suportado/i);
    expect(() => sanitizeAndParseHandHistory('{quebrado')).toThrow(/Formato não suportado/i);
    expect(() => sanitizeAndParseHandHistory('a'.repeat(MAX_AUDITOR_FILE_BYTES + 1))).toThrow(/5 MB/i);
  });

  it('classifica HRC com N > 10 como EXACT_FIELD_CLUSTER_N10 (nunca EXACT_ICM_STATE)', () => {
    const hrc13p = JSON.stringify({
      handdata: {
        stacks: [5951000, 684700, 4757000, 3000000, 2100000, 1500000],
        blinds: [100000, 50000, 12500],
      },
      eqmodel: {
        id: 'mtticm',
        otherstacks: [57953.94, 40523.43, 31010.91, 24404.67, 19205.76, 14697.37, 10276.92],
        structure: {
          chips: 378000,
          prizes: { '1': 237.34, '2': 170.96, '3': 135.17, '4': 109.99, '5': 90.28 },
        },
      },
    });
    const batch = sanitizeAndParseHandHistory(hrc13p);
    expect(batch.sanitizedHands[0]?.regimeSeal).toBe('EXACT_FIELD_CLUSTER_N10');
    expect(batch.sanitizedHands[0]?.payouts.length).toBeGreaterThan(0);
  });
});
