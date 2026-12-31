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

  it('bloqueia Mystery Bounty, BB-ante e não-NLHE MTT (outliers) sem falso positivo em nicks', () => {
    const psMystery = `PokerStars Hand #2001001: Tournament #800100, $11 USD Mystery Bounty Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '800100 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (10000 in chips)
Seat 2: SuperSecretReg99 (10000 in chips)
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd]
*** SUMMARY ***
Total pot 300 | Rake 0`;
    const psBbAnte = `PokerStars Hand #2001002: Tournament #800102, $10+$1 USD Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '800102 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (10000 in chips)
Seat 2: SuperSecretReg99 (10000 in chips)
Seat 3: VillainBrazil777 (10000 in chips)
VillainBrazil777: posts big blind ante 200
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd]
*** SUMMARY ***
Total pot 500 | Rake 0`;
    const psBbAnteStruct = `PokerStars Hand #2001004: Tournament #800104, $10+$1 USD Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '800104 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (10000 in chips)
Seat 2: SuperSecretReg99 (10000 in chips)
Seat 3: VillainBrazil777 (10000 in chips)
VillainBrazil777: posts the ante 200
SuperSecretReg99: posts small blind 100
VillainBrazil777: posts big blind 200
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd]
*** SUMMARY ***
Total pot 500 | Rake 0`;
    const psPlo = `PokerStars Hand #2001005: Tournament #800105, $10+$1 USD Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '800105 1' 6-max Seat #1 is the button
Seat 1: PlayerAlpha123 (10000 in chips)
Seat 2: SuperSecretReg99 (10000 in chips)
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd Qh Jc]
*** SUMMARY ***
Total pot 300 | Rake 0`;
    const psZoom = `PokerStars Hand #2001007: Zoom Tournament #800107, $10+$1 USD Hold'em No Limit - Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '800107 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (10000 in chips)
Seat 2: SuperSecretReg99 (10000 in chips)
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd]
*** SUMMARY ***
Total pot 300 | Rake 0`;
    const psCash = `PokerStars Hand #2001010: Hold'em No Limit ($0.50/$1.00 USD) - 2026/12/30 12:00:00 ET
Table 'CashTable' 6-max Seat #1 is the button
Seat 1: PlayerAlpha123 ($100 in chips)
Seat 2: SuperSecretReg99 ($100 in chips)
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd]
*** SUMMARY ***
Total pot $1.50 | Rake $0.05`;
    const psMatch = `PokerStars Hand #2001008: Tournament #800108, $10+$1 USD Hold'em No Limit - Match Round I, Level IV (100/200) - 2026/12/30 12:00:00 ET
Table '800108 1' 9-max Seat #1 is the button
Seat 1: PlayerAlpha123 (10000 in chips)
Seat 2: SuperSecretReg99 (10000 in chips)
*** HOLE CARDS ***
Dealt to SuperSecretReg99 [As Kd]
*** SUMMARY ***
Total pot 300 | Rake 0`;

    expect(() => sanitizeAndParseHandHistory(psMystery)).toThrow(/Mystery Bounty/i);
    expect(() => sanitizeAndParseHandHistory(psBbAnte)).toThrow(/BB-ante/i);
    expect(() => sanitizeAndParseHandHistory(psBbAnteStruct)).toThrow(/BB-ante/i);
    expect(() => sanitizeAndParseHandHistory(psPlo)).toThrow(/fora de NLHE MTT/i);
    expect(() => sanitizeAndParseHandHistory(psZoom)).toThrow(/fora de NLHE MTT/i);
    expect(() => sanitizeAndParseHandHistory(psCash)).toThrow(/fora de NLHE MTT/i);
    expect(() => sanitizeAndParseHandHistory(psMatch)).toThrow(/fora de NLHE MTT/i);

    // Nick com "Mystery" em MTT NLHE normal não é falso positivo.
    const nickBatch = sanitizeAndParseHandHistory(PS_EXACT.replace('PlayerAlpha123', 'MysteryKing'));
    expect(nickBatch.sanitizedHands).toHaveLength(1);
    expect(nickBatch.outOfScopeExcluded).toBe(0);

    // Lote misto descarta outliers e contabiliza motivos.
    const mixed = [PS_EXACT, psMystery, psBbAnte, psPlo, psZoom, psCash].join('\n\n');
    const mixedBatch = sanitizeAndParseHandHistory(mixed);
    expect(mixedBatch.totalHandsRead).toBe(6);
    expect(mixedBatch.sanitizedHands).toHaveLength(1);
    expect(mixedBatch.outOfScopeExcluded).toBe(5);
    expect(mixedBatch.outOfScopeReasons).toEqual({
      unsupported_mystery_bounty: 1,
      unsupported_bb_ante: 1,
      unsupported_non_nlhe_mtt: 3,
    });
  });

  it('aceita cabeçalho PokerStars sem código de moeda explícito (paridade com Python)', () => {
    const noCurrency = PS_EXACT.replace('$9.20+$0.80 USD', '$9.20+$0.80');
    const freeroll = PS_EXACT.replace('$9.20+$0.80 USD', 'Freeroll');
    const playMoney = PS_EXACT.replace('$9.20+$0.80 USD', '500+50');
    expect(noCurrency).not.toContain('USD');
    expect(freeroll).not.toContain('USD');
    expect(playMoney).not.toContain('USD');

    const rNoCurr = sanitizeAndParseHandHistory(noCurrency);
    const rFree = sanitizeAndParseHandHistory(freeroll);
    const rPlay = sanitizeAndParseHandHistory(playMoney);
    expect(rNoCurr.sanitizedHands).toHaveLength(1);
    expect(rNoCurr.outOfScopeExcluded).toBe(0);
    expect(rNoCurr.sanitizedHands[0].regimeSeal).toBe('EXACT_ICM_STATE');
    expect(rFree.sanitizedHands).toHaveLength(1);
    expect(rFree.outOfScopeExcluded).toBe(0);
    expect(rFree.sanitizedHands[0].regimeSeal).toBe('PARTIAL_FIELD_ESTIMATE');
    expect(rPlay.sanitizedHands).toHaveLength(1);
    expect(rPlay.outOfScopeExcluded).toBe(0);
    expect(rPlay.sanitizedHands[0].regimeSeal).toBe('PARTIAL_FIELD_ESTIMATE');
  });
});
