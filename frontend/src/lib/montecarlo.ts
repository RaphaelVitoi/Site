/**
 * IDENTITY: Motor Monte Carlo ICM (Aproximação Estocástica O(N))
 * ROLE: Substitui a explosão combinatória O(2^N) do Malmuth-Harville
 *       para fields grandes (N > 10), permitindo simulações de MTT.
 * FONTE: Adaptado de algoritmos Open Source (poker-mtt-icm / poker-apprentice).
 */

export interface MonteCarloConfig {
  iterations?: number;
  /**
   * Semente de 32 bits sem sinal. Omitir NAO significa "sem semente": significa
   * "sorteie uma e me devolva". O valor efetivo volta em `MonteCarloIcmResult.seed`
   * e reexecutar com ele reproduz a corrida bit a bit.
   */
  seed?: number;
}

export interface MonteCarloIcmResult {
  /** Equity monetária média por jogador (mesma unidade de `prizes`). */
  equities: number[];
  /** Erro padrão real da média amostral por jogador: SE(E_i) = s_i / √N. */
  stdErrorPerPlayer: number[];
  /**
   * Semente efetivamente usada — nunca nula, inclusive quando `config.seed` foi
   * omitido. É o que torna a corrida replayável depois do fato.
   */
  seed: number;
  iterations: number;
  /** Variância amostral não-viesada por jogador s²_i (correção de Bessel). */
  variancePerPlayer?: number[];
  /** Matriz de distribuição de colocação: P[playerIdx][placementIdx] (0-indexed). */
  placementDistribution?: number[][];
}

/**
 * Sorteia uma semente de 32 bits para uma corrida que não declarou a sua.
 *
 * Fonte única desta derivação no repositório: o `IcmWorkerPool` a importa daqui
 * em vez de manter cópia própria. Preferimos `crypto.getRandomValues` por ser a
 * fonte de entropia disponível nos dois runtimes (browser e Node >= 19); o
 * fallback por relógio existe só para ambientes sem WebCrypto e nunca protege
 * nada — o valor sorteado é publicado no resultado.
 */
export function deriveSeed(): number {
  if (typeof globalThis.crypto?.getRandomValues === 'function') {
    const buf = new Uint32Array(1);
    globalThis.crypto.getRandomValues(buf);
    const val = buf.at(0);
    if (val !== undefined) return val >>> 0;
  }
  const perfTime = typeof performance !== 'undefined' ? performance.now() * 1000 : 0;
  return (Date.now() ^ Math.floor(perfTime)) >>> 0 || 0xdeadbeef;
}

/**
 * mulberry32 — gerador determinístico de 32 bits, ciclo único de 2^32.
 *
 * Exportado para que o teste possa congelar um vetor conhecido: trocar o gerador
 * muda todo resultado já publicado com uma dada semente, e essa troca tem que
 * reprovar um teste em vez de passar silenciosa.
 *
 * O nome no comentário anterior dizia "SplitMix32"; é mulberry32. A aritmética
 * está correta, o rótulo não estava.
 */
export function seededRandom(seed: number): () => number {
  let state = seed >>> 0;
  return () => {
    // Wrap signed 32-bit com | 0 é exigência matemática estrita do algoritmo mulberry32
    state = (state + 0x6d2b79f5) | 0; // NOSONAR
    let value = Math.imul(state ^ (state >>> 15), 1 | state);
    value ^= value + Math.imul(value ^ (value >>> 7), 61 | value);
    return ((value ^ (value >>> 14)) >>> 0) / 4294967296;
  };
}

function pickWinnerWithBusted(numPlayers: number, stacks: number[], isBusted: Uint8Array, r: number): number {
  let cumulative = 0;
  let lastActiveIdx = -1;
  for (let playerIdx = 0; playerIdx < numPlayers; playerIdx++) {
    if (isBusted[playerIdx] === 0) {
      lastActiveIdx = playerIdx;
      cumulative += stacks[playerIdx] ?? 0;
      if (r <= cumulative) return playerIdx;
    }
  }
  return lastActiveIdx;
}

function pickWinnerWithMask(numPlayers: number, stacks: number[], availablePlayers: number, r: number): number {
  let cumulative = 0;
  let lastActiveIdx = -1;
  for (let playerIdx = 0; playerIdx < numPlayers; playerIdx++) {
    if ((availablePlayers & (1 << playerIdx)) !== 0) {
      lastActiveIdx = playerIdx;
      cumulative += stacks[playerIdx] ?? 0;
      if (r <= cumulative) return playerIdx;
    }
  }
  return lastActiveIdx;
}

function pickWinner(
  numPlayers: number,
  stacks: number[],
  availablePlayers: number,
  isBusted: Uint8Array | null,
  remainingTotalChips: number,
  random: () => number,
): number {
  // `random` aqui e sempre `seededRandom`: nao ha mais caminho que caia em
  // Math.random, que era o gatilho do typescript:S2245 neste arquivo. Continua
  // valendo por que nao e um CSPRNG: este e o sorteio de vencedor de uma
  // simulacao de Monte Carlo para ICM — nao protege nada, nao gera token, nao
  // deriva chave. E o oposto do que um CSPRNG oferece: aqui a reprodutibilidade
  // e o requisito, e um CSPRNG a destruiria por construcao.
  const r = random() * remainingTotalChips;
  if (isBusted) {
    return pickWinnerWithBusted(numPlayers, stacks, isBusted, r);
  }
  return pickWinnerWithMask(numPlayers, stacks, availablePlayers, r);
}

interface MonteCarloAccumulators {
  totalEquity: Float64Array;
  sumSquares: Float64Array;
  placementCounts: Uint32Array;
}

function runSingleMonteCarloIteration(
  numPlayers: number,
  stacks: number[],
  activePrizes: number[],
  totalChips: number,
  accumulators: MonteCarloAccumulators,
  isBusted: Uint8Array | null,
  random: () => number,
) {
  let remainingTotalChips = totalChips;
  let availablePlayers = (1 << numPlayers) - 1; // Bitmask (funciona rápido até 31 jogadores)
  const k = activePrizes.length;

  if (isBusted) {
    isBusted.fill(0);
  }

  for (let j = 0; j < k; j++) {
    if (remainingTotalChips <= 0) break;

    const winnerIdx = pickWinner(numPlayers, stacks, availablePlayers, isBusted, remainingTotalChips, random);

    // Distribui o prêmio e remove o jogador da pool
    if (winnerIdx !== -1) {
      const prize = activePrizes[j] ?? 0;
      // TypedArrays garantem acesso rápido, evitando check nullish em cada look up
      accumulators.totalEquity[winnerIdx] = (accumulators.totalEquity[winnerIdx] as number) + prize;
      accumulators.sumSquares[winnerIdx] = (accumulators.sumSquares[winnerIdx] as number) + prize * prize;

      // Flat TypedArray com índices matemáticos em vez de multi-dimensional number[][] para redução de alocação de objetos e GC (Performance Optimzation)
      const flatIndex = winnerIdx * k + j;
      accumulators.placementCounts[flatIndex] = (accumulators.placementCounts[flatIndex] as number) + 1;

      remainingTotalChips -= stacks[winnerIdx] || 0;

      if (isBusted) {
        isBusted[winnerIdx] = 1;
      } else {
        availablePlayers &= ~(1 << winnerIdx); // Limpa o bit
      }
    }
  }
}

/**
 * Calcula o ICM usando o método de Monte Carlo (Random Walk).
 * Sorteia o 1º colocado baseado na proporção de fichas.
 * Remove o vencedor, recalcula as proporções, sorteia o 2º, e assim por diante.
 *
 * A corrida é sempre determinística: dada a mesma `seed`, os mesmos `stacks`,
 * os mesmos `prizes` e o mesmo `iterations`, o resultado é idêntico bit a bit.
 * Omitir `config.seed` sorteia uma semente e a devolve em `result.seed`, de modo
 * que qualquer corrida possa ser reexecutada depois do fato.
 *
 * SOTA v8.0 GOLD:
 * - Estimador de variância amostral real s²_i e erro padrão da média SE = s / √N.
 * - Tratamento canônico de stacks zero com partição terminal equitativa (100% conservação de massa).
 * - Matriz de distribuição de colocação completa P(jogador i termina em colocação j).
 *
 * @param stacks Array com os stacks dos jogadores
 * @param prizes Array com a estrutura de premiação
 * @param config Configurações de iteração (default: 10000 para velocidade web)
 * @returns `MonteCarloIcmResult` com equities, stdErrorPerPlayer, seed, iterations, variancePerPlayer e placementDistribution.
 */
export function calculateIcmMonteCarlo(
  stacks: number[],
  prizes: number[],
  config: MonteCarloConfig = {},
): MonteCarloIcmResult {
  const iterations = config.iterations ?? 10000;
  if (!Number.isSafeInteger(iterations) || iterations < 1)
    throw new RangeError('Iterations must be a positive integer');
  if (
    config.seed !== undefined &&
    (!Number.isSafeInteger(config.seed) || config.seed < 0 || config.seed > 0xffffffff)
  ) {
    throw new RangeError('Seed must be an unsigned 32-bit integer');
  }
  const resolvedSeed = config.seed ?? deriveSeed();
  const random = seededRandom(resolvedSeed);
  const numPlayers = stacks.length;

  // Se há mais prêmios que jogadores, trunca os prêmios
  const activePrizes = prizes.slice(0, numPlayers);
  const k = activePrizes.length;
  const totalChips = stacks.reduce((a, b) => a + b, 0);

  // Se todos os stacks são 0, ou não há prêmios
  if (totalChips <= 0 || k === 0) {
    return {
      equities: new Array(numPlayers).fill(0),
      stdErrorPerPlayer: new Array(numPlayers).fill(0),
      variancePerPlayer: new Array(numPlayers).fill(0),
      placementDistribution: Array.from({ length: numPlayers }, () => new Array(k).fill(0)),
      seed: resolvedSeed,
      iterations: 0,
    };
  }

  // Identifica jogadores ativos com fichas vs. jogadores com stack zero
  const activeIndices: number[] = [];
  const zeroIndices: number[] = [];
  for (let i = 0; i < numPlayers; i++) {
    if ((stacks[i] ?? 0) > 0) {
      activeIndices.push(i);
    } else {
      zeroIndices.push(i);
    }
  }

  // Caso com stacks zero: convenção terminal canônica (idêntica ao kernel exato)
  // Jogadores ativos disputam os kActive primeiros prêmios. Prêmios excedentes
  // são divididos equitativamente entre os jogadores com stack zero.
  if (zeroIndices.length > 0) {
    return calculateIcmMonteCarloWithZeros({
      stacks,
      activePrizes,
      totalChips,
      numPlayers,
      k,
      activeIndices,
      zeroIndices,
      iterations,
      resolvedSeed,
      random,
    });
  }

  return calculateIcmMonteCarloStandard({
    stacks,
    activePrizes,
    totalChips,
    numPlayers,
    k,
    iterations,
    resolvedSeed,
    random,
  });
}

interface MonteCarloWithZerosParams {
  stacks: number[];
  activePrizes: number[];
  totalChips: number;
  numPlayers: number;
  k: number;
  activeIndices: number[];
  zeroIndices: number[];
  iterations: number;
  resolvedSeed: number;
  random: () => number;
}

interface ActiveResultsAggregationParams {
  numActive: number;
  activeIndices: number[];
  totalActiveEquity: Float64Array;
  sumActiveSquares: Float64Array;
  placementActiveCounts: Uint32Array;
  iterations: number;
  kActive: number;
  equities: number[];
  variancePerPlayer: number[];
  stdErrorPerPlayer: number[];
  placementDistribution: number[][];
}

function populateActivePlayerResults(params: ActiveResultsAggregationParams): void {
  const {
    numActive,
    activeIndices,
    totalActiveEquity,
    sumActiveSquares,
    placementActiveCounts,
    iterations,
    kActive,
    equities,
    variancePerPlayer,
    stdErrorPerPlayer,
    placementDistribution,
  } = params;

  for (let a = 0; a < numActive; a++) {
    const origIdx = activeIndices[a]!;
    const totalEq = totalActiveEquity[a] as number;
    const eq = totalEq / iterations;
    equities[origIdx] = eq;

    if (iterations > 1) {
      const sumSq = sumActiveSquares[a] as number;
      const s2 = Math.max(0, (sumSq - (totalEq * totalEq) / iterations) / (iterations - 1));
      variancePerPlayer[origIdx] = Number(s2.toFixed(4));
      stdErrorPerPlayer[origIdx] = Number(Math.sqrt(s2 / iterations).toFixed(4));
    }

    const targetRow = placementDistribution[origIdx];
    if (targetRow) {
      for (let j = 0; j < kActive; j++) {
        targetRow[j] = (placementActiveCounts[a * kActive + j] as number) / iterations;
      }
    }
  }
}

interface ZeroResultsAggregationParams {
  zeroIndices: number[];
  terminalPrize: number;
  kActive: number;
  k: number;
  equities: number[];
  variancePerPlayer: number[];
  stdErrorPerPlayer: number[];
  placementDistribution: number[][];
}

function populateZeroPlayerResults(params: ZeroResultsAggregationParams): void {
  const {
    zeroIndices,
    terminalPrize,
    kActive,
    k,
    equities,
    variancePerPlayer,
    stdErrorPerPlayer,
    placementDistribution,
  } = params;

  const zeroPlacementShare = 1 / zeroIndices.length;
  for (const z of zeroIndices) {
    equities[z] = terminalPrize;
    variancePerPlayer[z] = 0;
    stdErrorPerPlayer[z] = 0;
    const targetRow = placementDistribution[z];
    if (targetRow) {
      for (let j = kActive; j < k; j++) {
        targetRow[j] = zeroPlacementShare;
      }
    }
  }
}

function calculateIcmMonteCarloWithZeros(params: MonteCarloWithZerosParams): MonteCarloIcmResult {
  const {
    stacks,
    activePrizes,
    totalChips,
    numPlayers,
    k,
    activeIndices,
    zeroIndices,
    iterations,
    resolvedSeed,
    random,
  } = params;

  const kActive = Math.min(activeIndices.length, k);
  const activePrizesForSim = activePrizes.slice(0, kActive);
  const remainingPrizes = activePrizes.slice(kActive);
  const terminalPrize =
    remainingPrizes.length > 0 ? remainingPrizes.reduce((a, b) => a + b, 0) / zeroIndices.length : 0;

  const activeStacks = activeIndices.map((i) => stacks[i] ?? 0);
  const numActive = activeIndices.length;
  const totalActiveEquity = new Float64Array(numActive);
  const sumActiveSquares = new Float64Array(numActive);
  const placementActiveCounts = new Uint32Array(numActive * kActive);
  const isBusted = numActive > 30 ? new Uint8Array(numActive) : null;

  const activeAccumulators: MonteCarloAccumulators = {
    totalEquity: totalActiveEquity,
    sumSquares: sumActiveSquares,
    placementCounts: placementActiveCounts,
  };

  for (let i = 0; i < iterations; i++) {
    runSingleMonteCarloIteration(
      numActive,
      activeStacks,
      activePrizesForSim,
      totalChips,
      activeAccumulators,
      isBusted,
      random,
    );
  }

  const equities = new Array(numPlayers).fill(0);
  const variancePerPlayer = new Array(numPlayers).fill(0);
  const stdErrorPerPlayer = new Array(numPlayers).fill(0);
  const placementDistribution: number[][] = Array.from({ length: numPlayers }, () => new Array(k).fill(0));

  populateActivePlayerResults({
    numActive,
    activeIndices,
    totalActiveEquity,
    sumActiveSquares,
    placementActiveCounts,
    iterations,
    kActive,
    equities,
    variancePerPlayer,
    stdErrorPerPlayer,
    placementDistribution,
  });

  populateZeroPlayerResults({
    zeroIndices,
    terminalPrize,
    kActive,
    k,
    equities,
    variancePerPlayer,
    stdErrorPerPlayer,
    placementDistribution,
  });

  return {
    equities,
    stdErrorPerPlayer,
    variancePerPlayer,
    placementDistribution,
    seed: resolvedSeed,
    iterations,
  };
}

interface MonteCarloStandardParams {
  stacks: number[];
  activePrizes: number[];
  totalChips: number;
  numPlayers: number;
  k: number;
  iterations: number;
  resolvedSeed: number;
  random: () => number;
}

function calculateIcmMonteCarloStandard(params: MonteCarloStandardParams): MonteCarloIcmResult {
  const { stacks, activePrizes, totalChips, numPlayers, k, iterations, resolvedSeed, random } = params;

  const totalEquity = new Float64Array(numPlayers);
  const sumSquares = new Float64Array(numPlayers);
  const placementCounts = new Uint32Array(numPlayers * k);

  const isBusted = numPlayers > 30 ? new Uint8Array(numPlayers) : null;
  if (numPlayers > 30 && !isBusted) {
    throw new RangeError(`Monte Carlo ICM: numPlayers=${numPlayers} requer isBusted=Uint8Array para N > 30.`);
  }

  const accumulators: MonteCarloAccumulators = {
    totalEquity,
    sumSquares,
    placementCounts,
  };

  for (let i = 0; i < iterations; i++) {
    runSingleMonteCarloIteration(numPlayers, stacks, activePrizes, totalChips, accumulators, isBusted, random);
  }

  const equities = Array.from(totalEquity).map((e) => (e as number) / iterations);
  const variancePerPlayer = Array.from(totalEquity).map((tot, i) => {
    if (iterations <= 1) return 0;
    const sumSq = sumSquares[i] as number;
    const s2 = Math.max(0, (sumSq - ((tot as number) * (tot as number)) / iterations) / (iterations - 1));
    return Number(s2.toFixed(4));
  });
  const stdErrorPerPlayer = variancePerPlayer.map((s2) => {
    if (iterations <= 1) return 0;
    return Number(Math.sqrt(s2 / iterations).toFixed(4));
  });

  const placementDistribution: number[][] = [];
  for (let i = 0; i < numPlayers; i++) {
    const row = [];
    for (let j = 0; j < k; j++) {
      row.push((placementCounts[i * k + j] as number) / iterations);
    }
    placementDistribution.push(row);
  }

  return {
    equities,
    stdErrorPerPlayer,
    variancePerPlayer,
    placementDistribution,
    seed: resolvedSeed,
    iterations,
  };
}
