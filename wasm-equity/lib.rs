/// IDENTIDADE: Motor Combinatório Quântico SOTA (Rust/WASM)
/// PATH: wasm-equity/src/lib.rs
/// ROLE: Resolvedor O(1) de Equidade, Matriz de Insolvência e Distorção ICM.
use wasm_bindgen::prelude::*;

pub mod equilibrium;

// SOTA v7.0 GOLD: Precomputed Mathematical Constants for O(1) Latency Optimization
const LN_100: f64 = 4.605170185988092;
const INV_LN_60: f64 = 0.24423939986381665;
const INV_7_5: f64 = 0.13333333333333333;
const INV_15: f64 = 0.06666666666666667;
const INV_100: f64 = 0.01;
const PLURIBUS_OUTPUT_LEN: usize = 19;

#[inline(always)]
fn round_four(value: f64) -> f64 {
    (value * 10_000.0).round() / 10_000.0
}

/// Kernel deterministico do adaptador multiway inspirado em Pluribus.
///
/// Isto NAO implementa blueprint self-play, busca de subjogo em tempo real ou
/// uma arvore extensiva. Ele porta para Rust/WASM o mesmo molde heuristico que
/// ja existe em Python e TypeScript para permitir paridade e fallback medidos.
#[allow(clippy::too_many_arguments)]
fn solve_pluribus_multiway_core(
    pot: f64,
    num_players: u32,
    active_stacks: &[f64],
    lambda_factor: f64,
    nominal_equity: f64,
    hero_position: u32,
    street: u32,
    depth_streets: u32,
    iterations: u32,
) -> Result<[f64; PLURIBUS_OUTPUT_LEN], &'static str> {
    if !pot.is_finite() || pot <= 0.0 {
        return Err("pot must be finite and positive");
    }
    if !(2..=10).contains(&num_players) {
        return Err("num_players must be between 2 and 10");
    }
    if active_stacks.len() != num_players as usize {
        return Err("active_stacks length must equal num_players");
    }
    if active_stacks
        .iter()
        .any(|stack| !stack.is_finite() || *stack <= 0.0)
    {
        return Err("active_stacks must contain only finite positive values");
    }
    if !lambda_factor.is_finite() || lambda_factor < 0.0 {
        return Err("lambda_factor must be finite and non-negative");
    }
    if !nominal_equity.is_finite() || !(0.0..=1.0).contains(&nominal_equity) {
        return Err("nominal_equity must be finite and between 0 and 1");
    }
    if hero_position > 5 {
        return Err("hero_position code must be between 0 and 5");
    }
    let maximum_depth = match street {
        0 => 4,
        1 => 3,
        2 => 2,
        3 => 1,
        _ => return Err("street code must be between 0 and 3"),
    };
    if depth_streets == 0 || depth_streets > maximum_depth {
        return Err("depth_streets exceeds the selected street horizon");
    }
    if iterations == 0 {
        return Err("iterations must be positive");
    }

    let k_opponents = (num_players - 1).max(1);
    let structural_liability = if k_opponents <= 1 {
        0.0
    } else {
        round_four(lambda_factor * ((k_opponents * k_opponents - 1) as f64) * (pot * 0.05))
    };
    let pos_multiplier = match hero_position {
        0 | 1 => 1.15,
        3..=5 => 0.88,
        _ => 1.0,
    };
    let penalty_fraction = structural_liability / pot.max(1.0);
    let effective_equity = (nominal_equity * pos_multiplier - penalty_fraction).clamp(0.0, 1.0);
    let effective_stack = active_stacks.iter().copied().fold(f64::INFINITY, f64::min);
    let stack_to_pot_ratio = effective_stack / pot;
    let call_cost = (pot * 0.5).min(effective_stack);
    let raise_cost = pot.min(effective_stack);
    let future_streets = depth_streets - 1;
    let call_future_exposure = (effective_stack - call_cost)
        .max(0.0)
        .min(pot * 0.25 * future_streets as f64);
    let raise_future_exposure = (effective_stack - raise_cost)
        .max(0.0)
        .min(pot * 0.5 * future_streets as f64);
    let horizon_liability = structural_liability * 0.1 * future_streets as f64;
    let future_edge = 2.0 * effective_equity - 1.0;
    let utilities = [
        0.0,
        effective_equity * pot - (1.0 - effective_equity) * call_cost
            + future_edge * call_future_exposure
            - horizon_liability * 0.5,
        effective_equity * pot * 1.5 - (1.0 - effective_equity) * raise_cost - structural_liability
            + future_edge * raise_future_exposure
            - horizon_liability,
    ];

    let mut cumulative_regrets = [0.0_f64; 3];
    let mut strategy_sum = [0.0_f64; 3];
    for iteration in 1..=iterations {
        let positive_total: f64 = cumulative_regrets
            .iter()
            .map(|regret| regret.max(0.0))
            .sum();
        let strategy = if positive_total > 1e-12 {
            cumulative_regrets.map(|regret| regret.max(0.0) / positive_total)
        } else {
            [1.0 / 3.0; 3]
        };
        let node_ev = strategy[0] * utilities[0]
            + strategy[1] * utilities[1]
            + strategy[2] * utilities[2];
        for action in 0..3 {
            cumulative_regrets[action] =
                (cumulative_regrets[action] + utilities[action] - node_ev).max(0.0);
            strategy_sum[action] += iteration as f64 * strategy[action];
        }
    }
    let strategy_total: f64 = strategy_sum.iter().sum();
    let strategy = if strategy_total > 1e-12 {
        strategy_sum.map(|value| value / strategy_total)
    } else {
        [1.0 / 3.0; 3]
    };
    let optimal_action = strategy
        .iter()
        .enumerate()
        .max_by(|left, right| left.1.total_cmp(right.1))
        .map_or(0, |(index, _)| index) as f64;

    Ok([
        round_four(strategy[0]),
        round_four(strategy[1]),
        round_four(strategy[2]),
        optimal_action,
        structural_liability,
        round_four(effective_equity),
        pos_multiplier,
        k_opponents as f64,
        iterations as f64,
        depth_streets as f64,
        round_four(effective_stack),
        round_four(stack_to_pot_ratio),
        round_four(call_cost),
        round_four(raise_cost),
        future_streets as f64,
        round_four(horizon_liability),
        0.0,
        round_four(utilities[1]),
        round_four(utilities[2]),
    ])
}

/// ABI WASM do adaptador heuristico multiway. Posicoes: BTN=0, CO=1, MP=2,
/// UTG=3, SB=4, BB=5. Streets: preflop=0, flop=1, turn=2, river=3.
#[wasm_bindgen]
#[allow(clippy::too_many_arguments)]
pub fn solve_pluribus_multiway_adapter_wasm(
    pot: f64,
    num_players: u32,
    active_stacks: &[f64],
    lambda_factor: f64,
    nominal_equity: f64,
    hero_position: u32,
    street: u32,
    depth_streets: u32,
    iterations: u32,
) -> Result<js_sys::Float64Array, JsValue> {
    let output = solve_pluribus_multiway_core(
        pot,
        num_players,
        active_stacks,
        lambda_factor,
        nominal_equity,
        hero_position,
        street,
        depth_streets,
        iterations,
    )
    .map_err(JsValue::from_str)?;
    Ok(js_sys::Float64Array::from(output.as_slice()))
}

fn pack_equilibrium_solution(sol: equilibrium::EquilibriumSolution) -> js_sys::Float64Array {
    let mut out = Vec::with_capacity(4 + sol.hero_strategy.len() + sol.villain_strategy.len());
    out.push(sol.game_value);
    out.push(sol.duality_gap);
    out.push(sol.iterations_run as f64);
    out.push(sol.spectral_norm);
    out.extend_from_slice(&sol.hero_strategy);
    out.extend_from_slice(&sol.villain_strategy);
    js_sys::Float64Array::from(out.as_slice())
}

/// Matrix-Free Last-Iterate OGDA equilibrium solver over zero-sum payoff matrix.
#[wasm_bindgen]
pub fn solve_matrix_game_ogda_wasm(
    payoffs: &[f64],
    rows: u32,
    cols: u32,
    max_iters: u32,
    tol: f64,
    step_scale: f64,
) -> Result<js_sys::Float64Array, JsValue> {
    let sol = equilibrium::solve_matrix_game_ogda_core(
        payoffs,
        rows as usize,
        cols as usize,
        max_iters,
        tol,
        step_scale,
    )
    .map_err(JsValue::from_str)?;
    Ok(pack_equilibrium_solution(sol))
}

/// Matrix-Free Last-Iterate PDHG (Chambolle-Pock) equilibrium solver over dense payoff matrix.
#[wasm_bindgen]
pub fn solve_matrix_game_pdhg_wasm(
    payoffs: &[f64],
    rows: u32,
    cols: u32,
    max_iters: u32,
    tol: f64,
    theta: f64,
) -> Result<js_sys::Float64Array, JsValue> {
    let sol = equilibrium::solve_matrix_game_pdhg_core(
        payoffs,
        rows as usize,
        cols as usize,
        max_iters,
        tol,
        theta,
    )
    .map_err(JsValue::from_str)?;
    Ok(pack_equilibrium_solution(sol))
}

/// Matrix-Free Last-Iterate PDHG equilibrium solver over Sparse CSR matrix in O(nnz).
#[wasm_bindgen]
#[allow(clippy::too_many_arguments)]
pub fn solve_sparse_game_pdhg_wasm(
    row_ptr: &[u32],
    col_idx: &[u32],
    values: &[f64],
    rows: u32,
    cols: u32,
    max_iters: u32,
    tol: f64,
    theta: f64,
) -> Result<js_sys::Float64Array, JsValue> {
    let sol = equilibrium::solve_sparse_game_pdhg_core(
        row_ptr,
        col_idx,
        values,
        rows as usize,
        cols as usize,
        max_iters,
        tol,
        theta,
    )
    .map_err(JsValue::from_str)?;
    Ok(pack_equilibrium_solution(sol))
}

/// SOTA: XorShift64* PRNG.
/// Aniquila viés de amostragem na bolha do ICM e previne exaustão de ciclo (2^64-1).
#[inline(always)]
fn next_u32(state: &mut u64) -> u32 {
    let mut x = *state;
    if x == 0 {
        x = 0xBAD5EED1BAD5EED1;
    } // Proteção absoluta contra estado zero
    x ^= x >> 12;
    x ^= x << 25;
    x ^= x >> 27;
    *state = x;
    (x.wrapping_mul(0x2545F4914F6CDD1D) >> 32) as u32
}

/// SOTA: Expansão Vetorial Bayesiana (Axioma Lipe Piv / Credibilidade)
/// Muta a máscara de bits do Vilão em tempo real de forma O(1).
/// Se kappa < 1.0 (baixa credibilidade/Alta entropia de bluff), injeta combos marginais.
#[inline(always)]
fn apply_kappa_mutation(villain_mask: &[u8], kappa: f64, seed: u32) -> Vec<u8> {
    let mut effective_mask = villain_mask.to_vec();

    // Kappa 1.0 = Certeza Absoluta (GTO Puro, sem vazamento de informação).
    if kappa >= 1.0 {
        return effective_mask;
    }

    let noise_factor = 1.0 - kappa;
    let threshold = (noise_factor * 255.0) as u8;
    let mut rng_state = (seed as u64) | ((seed as u64) << 32);

    for byte in effective_mask.iter_mut() {
        // Extrator de 8 bits (high bits) do XorShift32
        let pseudo_rand = (next_u32(&mut rng_state) >> 24) as u8;

        // Se o ruído probabilístico atinge o limiar, alargamos o espectro de blefe ativando bits.
        if pseudo_rand < threshold {
            *byte |= 0b01010101; // Injeção bit a bit simétrica SOTA
        }
    }

    effective_mask
}

/// SOTA: Extrator Pseudoaleatório Uniforme (Latência zero, sem modulo bias)
#[inline(always)]
fn draw_card(rng_state: &mut u64, dead_cards: &mut u64) -> u8 {
    loop {
        // SOTA: Fast range mapping evitando divisão/modulo bias na CPU do WASM
        let rand_val = next_u32(rng_state);
        let card = ((rand_val as u64 * 52) >> 32) as u8;
        if (*dead_cards & (1u64 << card)) == 0 {
            *dead_cards |= 1u64 << card;
            return card;
        }
    }
}

/// SOTA: Filtro Bayesiano de Máscara de Range (1326 combos)
#[inline(always)]
fn is_combo_valid(mask: &[u8], c1: u8, c2: u8) -> bool {
    if mask.is_empty() {
        return true;
    }
    if mask.len() < 338 {
        return false; // Fail-closed: ABI exige 338 bytes (idx max = 51*52+50 = 2702)
    }
    let (h, l) = if c1 > c2 { (c1, c2) } else { (c2, c1) };
    let idx = (h as usize) * 52 + (l as usize);
    let byte_idx = idx / 8;
    let bit_idx = idx % 8;
    if byte_idx < mask.len() {
        return (mask[byte_idx] & (1 << bit_idx)) != 0;
    }
    false
}

/// SOTA: Precomputação O(1) de Combos Válidos (Erradicação do Rejection Sampling)
#[inline(always)]
fn precompute_combos(mask: &[u8], dead_cards: u64) -> Vec<(u8, u8)> {
    let mut combos = Vec::with_capacity(1326);
    for c1 in 1..52 {
        if (dead_cards & (1u64 << c1)) != 0 {
            continue;
        }
        for c2 in 0..c1 {
            if (dead_cards & (1u64 << c2)) != 0 {
                continue;
            }
            if is_combo_valid(mask, c1, c2) {
                combos.push((c1, c2));
            }
        }
    }
    // Fallback Estrito: Se dead_cards bloquearem tudo ou mascara falhar, fallback para open range
    if combos.is_empty() {
        for c1 in 1..52 {
            for c2 in 0..c1 {
                if (dead_cards & (1u64 << c1)) == 0 && (dead_cards & (1u64 << c2)) == 0 {
                    combos.push((c1, c2));
                }
            }
        }
    }
    if combos.is_empty() {
        combos.push((1, 0));
    }
    combos
}

/// SOTA: Parser Linear O(n) do Board ("AhKd2s")
#[inline(always)]
fn parse_board(board: &str) -> (Vec<u8>, u64) {
    let mut cards = Vec::with_capacity(5);
    let mut dead = 0u64;
    let chars: Vec<char> = board.chars().collect();
    for chunk in chars.chunks(2) {
        if chunk.len() == 2 {
            let r = match chunk[0] {
                '2' => 0,
                '3' => 1,
                '4' => 2,
                '5' => 3,
                '6' => 4,
                '7' => 5,
                '8' => 6,
                '9' => 7,
                'T' | 't' => 8,
                'J' | 'j' => 9,
                'Q' | 'q' => 10,
                'K' | 'k' => 11,
                'A' | 'a' => 12,
                _ => continue,
            };
            let s = match chunk[1] {
                's' | 'S' => 0,
                'h' | 'H' => 1,
                'd' | 'D' => 2,
                'c' | 'C' => 3,
                _ => continue,
            };
            let card = (r << 2) | s;
            cards.push(card);
            dead |= 1u64 << card;
        }
    }
    (cards, dead)
}

/// SOTA: Resolvedor O(1) de Straight Bitwise
#[inline(always)]
fn check_straight(mut mask: u16) -> u32 {
    if (mask & 0x100F) == 0x100F {
        mask |= 0x2000;
    } // Permite A-2-3-4-5 (Virtual low Ace no bit 13)
    for i in (0..=8).rev() {
        // Max check é 8..12 (T-J-Q-K-A)
        if (mask >> i) & 0x1F == 0x1F {
            return i as u32 + 4;
        }
    }
    if (mask & 0x100F) == 0x100F {
        return 3;
    } // Retorna High Card 5 (index 3)
    0
}

/// SOTA: Classificador de Kickers Top N
#[inline(always)]
fn get_top_n(mask: u16, n: u8) -> u32 {
    let mut score = 0;
    let mut count = 0;
    for i in (0..=12).rev() {
        if (mask & (1 << i)) != 0 {
            score = (score << 4) | i;
            count += 1;
            if count == n {
                break;
            }
        }
    }
    score as u32
}

/// SOTA: Motor Térmico Avaliador de 7 Cartas
/// Categoriza em escalas matemáticas com isolamento rigoroso de milhões para evitar overflow de kicker
#[inline(always)]
fn evaluate_7cards(cards: &[u8; 7]) -> u32 {
    let mut suits = [0u8; 4];
    let mut ranks = [0u8; 13];
    let mut rank_mask = 0u16;

    for &c in cards {
        let s = (c & 3) as usize;
        let r = (c >> 2) as usize;
        suits[s] += 1;
        ranks[r] += 1;
        rank_mask |= 1 << r;
    }

    let mut flush_suit = 4;
    for (s, &count) in suits.iter().enumerate() {
        if count >= 5 {
            flush_suit = s;
            break;
        }
    }

    if flush_suit < 4 {
        let mut flush_mask = 0u16;
        for &c in cards {
            if (c & 3) as usize == flush_suit {
                flush_mask |= 1 << (c >> 2);
            }
        }
        let sf = check_straight(flush_mask);
        if sf > 0 {
            return 16000000 + sf;
        }
        return 10000000 + get_top_n(flush_mask, 5);
    }

    let mut quads = 15;
    let mut trips = 15;
    let mut pairs = Vec::with_capacity(3);

    for r in (0..13).rev() {
        if ranks[r] == 4 {
            quads = r;
        } else if ranks[r] == 3 {
            if trips == 15 {
                trips = r;
            } else {
                pairs.push(r);
            } // Trips excedentes atuam como par
        } else if ranks[r] == 2 {
            pairs.push(r);
        }
    }

    if quads != 15 {
        return 14000000 + ((quads as u32) << 4) + get_top_n(rank_mask & !(1 << quads), 1);
    }
    if trips != 15 && !pairs.is_empty() {
        return 12000000 + ((trips as u32) << 4) + pairs[0] as u32;
    }

    let st = check_straight(rank_mask);
    if st > 0 {
        return 8000000 + st;
    }

    if trips != 15 {
        return 6000000 + ((trips as u32) << 8) + get_top_n(rank_mask & !(1 << trips), 2);
    }
    if pairs.len() >= 2 {
        return 4000000
            + ((pairs[0] as u32) << 8)
            + ((pairs[1] as u32) << 4)
            + get_top_n(rank_mask & !(1 << pairs[0]) & !(1 << pairs[1]), 1);
    }
    if pairs.len() == 1 {
        return 2000000 + ((pairs[0] as u32) << 12) + get_top_n(rank_mask & !(1 << pairs[0]), 3);
    }

    get_top_n(rank_mask, 5)
}

/// Interface FFI para Monte Carlo de Equidade
#[wasm_bindgen]
pub fn calculate_equity_monte_carlo_binary(
    hero_mask: &[u8],
    villain_mask: &[u8],
    board: &str,
    iterations: u32,
    seed: u32,
    kappa: f64,
) -> f64 {
    let effective_villain = apply_kappa_mutation(villain_mask, kappa, seed);
    let (board_cards, mut dead_cards_base) = parse_board(board);

    // Pre-calculo Exato fora do Loop MC
    let hero_combos = precompute_combos(hero_mask, dead_cards_base);
    if hero_combos.len() == 1 {
        dead_cards_base |= 1u64 << hero_combos[0].0;
        dead_cards_base |= 1u64 << hero_combos[0].1;
    }
    let villain_combos = precompute_combos(&effective_villain, dead_cards_base);

    let mut hero_wins = 0;
    let mut ties = 0;
    let mut valid_iterations: u32 = 0;
    let mut rng_state = (seed as u64) | ((seed as u64) << 32);

    for _ in 0..iterations {
        let mut dead = dead_cards_base;

        // Sorteio O(1) do Range Pre-Calculado do Hero
        let (h1, h2) = if hero_combos.len() == 1 {
            hero_combos[0]
        } else {
            hero_combos[(next_u32(&mut rng_state) as usize) % hero_combos.len()]
        };
        dead |= 1u64 << h1;
        dead |= 1u64 << h2;

        // SOTA: Hybrid Collision Resolution (HCR)
        let mut collision_attempts = 0;
        let maybe_villain = loop {
            let v = villain_combos[(next_u32(&mut rng_state) as usize) % villain_combos.len()];
            if (dead & (1u64 << v.0)) == 0 && (dead & (1u64 << v.1)) == 0 {
                break Some(v);
            }
            collision_attempts += 1;
            if collision_attempts > 16 {
                // FALLBACK O(N) DETERMINÍSTICO: O Rejection Sampling colapsou devido à densidade extrema.
                let mut fallback_v: Option<(u8, u8)> = None;
                for &fv in villain_combos.iter() {
                    if (dead & (1u64 << fv.0)) == 0 && (dead & (1u64 << fv.1)) == 0 {
                        fallback_v = Some(fv);
                        break;
                    }
                }
                break fallback_v;
            }
        };
        let Some((v1, v2)) = maybe_villain else {
            continue;
        };
        dead |= 1u64 << v1;
        dead |= 1u64 << v2;

        let mut b = [0u8; 5];
        for i in 0..5 {
            b[i] = if i < board_cards.len() {
                board_cards[i]
            } else {
                draw_card(&mut rng_state, &mut dead)
            };
        }

        let hero_power = evaluate_7cards(&[h1, h2, b[0], b[1], b[2], b[3], b[4]]);
        let villain_power = evaluate_7cards(&[v1, v2, b[0], b[1], b[2], b[3], b[4]]);

        valid_iterations += 1;
        if hero_power > villain_power {
            hero_wins += 1;
        } else if hero_power == villain_power {
            ties += 1;
        }
    }

    if valid_iterations == 0 {
        return 0.5;
    }
    (hero_wins as f64 + (ties as f64 * 0.5)) / (valid_iterations as f64)
}

/// SOTA v7.0 GOLD: Calculo de Probabilidade Bayesiana
#[inline(always)]
fn calculate_bayesian_win_prob(prior_equity: f64, action_strength: f64, range_density: f64) -> f64 {
    let likelihood = action_strength.powf(range_density.max(0.05));
    let numerator = likelihood * prior_equity;
    let denominator =
        (likelihood * prior_equity) + ((1.0 - action_strength) * (1.0 - prior_equity));
    let posterior = numerator / denominator.max(0.0001);
    posterior.clamp(0.01, 0.99)
}

/// SOTA v7.0 GOLD: Curva de Utilidade (Kahneman/VITOI)
#[inline(always)]
fn calculate_utility_ev(
    raw_ev: f64,
    stack_eff: f64,
    fgs_health: f64,
    reference_status: u32,
) -> f64 {
    if raw_ev.is_nan() || raw_ev.is_infinite() {
        return 0.0;
    }
    #[allow(clippy::approx_constant)]
    // piso calibrado em 2.718; trocar por E muda a saida publicada
    let safe_stack = stack_eff.max(2.718);
    let stack_modifier = LN_100 / safe_stack.ln();
    let fgs_modifier = 1.0 / (fgs_health * fgs_health).max(0.1);
    let mut lambda_val = 2.25 * stack_modifier * fgs_modifier;
    let mut alpha = 0.88;
    let mut beta = 0.88;

    // reference_status: 0 = baseline, 1 = tilt, 2 = protecting, 3 = bubble
    match reference_status {
        1 => {
            // tilt
            lambda_val *= 0.66;
            beta = 0.95;
        }
        2 => {
            // protecting
            lambda_val *= 1.33;
            alpha = 0.75;
        }
        3 => {
            // bubble
            lambda_val *= 2.0;
        }
        _ => {} // baseline / default
    }

    if raw_ev >= 0.0 {
        raw_ev.powf(alpha)
    } else {
        -lambda_val * raw_ev.abs().powf(beta)
    }
}

/// Nucleo nativo da Perspectiva Matematica, sem js_sys: roda fora do navegador.
///
/// `vitoi_engine_cli` (depuracao LLDB) chama este nucleo diretamente; `js_sys::Float64Array`
/// entra em panico fora de wasm32, entao a interface FFI abaixo so copia o resultado.
/// Ordem do retorno: perspectiva, expectativa, risk_advantage, rio_mw, thresh_eq, ci,
/// amortized_edge, bayesian_win_prob em pontos percentuais.
#[allow(clippy::too_many_arguments)]
pub fn calculate_perspectiva_core(
    current_equity_pct: f64,
    delta_win_pct: f64,
    delta_lose_pct: f64,
    dynamic_ev_fold: f64,
    realization_factor: f64,
    fgs_health: f64,
    active_players: u32,
    _hero_invested: f64,
    current_pot: f64,
    stack_eff: f64,
    hero_rp: f64,
    villain_rp: f64,
    bounty_value: f64,
    edge_base: f64,
    human_noise_factor: f64,
    reference_status: u32,
) -> [f64; 8] {
    // 1. Bounty Offset & Risk Advantage
    let bounty_rp_offset = (bounty_value / current_pot.max(1.0)) * 10.0;
    let effective_hero_rp = (hero_rp - bounty_rp_offset).max(0.01);
    let risk_advantage = villain_rp - effective_hero_rp;
    let advantage_multiplier = 1.0 + (risk_advantage * INV_100);

    // 2. Amortização de Edge
    #[allow(clippy::approx_constant)]
    // piso calibrado em 2.718; trocar por E muda a saida publicada
    let safe_stack_edge = stack_eff.max(2.718);
    let edge_scale = (safe_stack_edge.ln() * INV_LN_60) * advantage_multiplier;
    let amortized_edge = edge_base * edge_scale;

    // 3. Bayesian Win Prob
    let eq = if current_equity_pct > 1.0 {
        current_equity_pct * INV_100
    } else {
        current_equity_pct
    };
    let bayesian_win_prob = calculate_bayesian_win_prob(eq, 0.5, 0.5);

    // 4. RIO MW (Exponencial x^(2+f))
    let rio_mw = if active_players <= 2 {
        0.0
    } else {
        let opponents = (active_players - 1) as f64;
        let rio_penalty_factor = opponents.powf(2.0 + human_noise_factor);
        let base_ratio = active_players as f64 / (stack_eff * 0.2).max(1.0);
        let volatility_multiplier = base_ratio * base_ratio;
        let damping = 0.15 + (human_noise_factor * 0.05);
        // Constante de ICM por chip (Baseline 0.05)
        let icm_per_chip = 0.05;
        let rio_penalty_chips = current_pot
            * rio_penalty_factor
            * (damping + (volatility_multiplier * 0.05))
            * (effective_hero_rp * INV_15);
        rio_penalty_chips * icm_per_chip
    };

    // 5. Prospect Theory Logic
    let base_delta_lose = delta_lose_pct * (1.0 / fgs_health.max(0.1));
    let prospect_delta_lose =
        calculate_utility_ev(base_delta_lose, stack_eff, fgs_health, reference_status);

    // 6. A EQUAÇÃO UNIFICADA
    let valuation = 1.0; // Baseline
    let chip_win_expectativa =
        (bayesian_win_prob * delta_win_pct * realization_factor * valuation * fgs_health)
            * amortized_edge;
    let chip_lose_expectativa = (1.0 - bayesian_win_prob) * prospect_delta_lose;
    let bounty_expectativa = bayesian_win_prob * bounty_value * realization_factor;

    let expectativa = chip_win_expectativa + chip_lose_expectativa + bounty_expectativa;
    let perspectiva = expectativa - (rio_mw + dynamic_ev_fold);

    // 7. Teto de Equidade (Indiferença)
    let denom = (delta_win_pct * realization_factor * valuation * fgs_health) * amortized_edge
        - prospect_delta_lose
        + (bounty_value * realization_factor);
    let thresh_eq = if denom.abs() > 1e-6 {
        ((dynamic_ev_fold + rio_mw - prospect_delta_lose) / denom).clamp(0.0, 0.99)
    } else {
        0.5
    };

    let ci = if thresh_eq > 1e-6 {
        bayesian_win_prob / thresh_eq
    } else {
        1.5
    };

    [
        perspectiva,
        expectativa,
        risk_advantage,
        rio_mw,
        thresh_eq,
        ci,
        amortized_edge,
        bayesian_win_prob * 100.0,
    ]
}

/// Interface FFI para Perspectiva Matemática SOTA v7.0 GOLD
#[wasm_bindgen]
#[allow(clippy::too_many_arguments)]
pub fn calculate_perspectiva_vitoi_wasm(
    current_equity_pct: f64,
    delta_win_pct: f64,
    delta_lose_pct: f64,
    dynamic_ev_fold: f64,
    realization_factor: f64,
    fgs_health: f64,
    active_players: u32,
    _hero_invested: f64,
    current_pot: f64,
    stack_eff: f64,
    hero_rp: f64,
    villain_rp: f64,
    bounty_value: f64,
    edge_base: f64,
    human_noise_factor: f64,
    reference_status: u32,
) -> js_sys::Float64Array {
    let out = calculate_perspectiva_core(
        current_equity_pct,
        delta_win_pct,
        delta_lose_pct,
        dynamic_ev_fold,
        realization_factor,
        fgs_health,
        active_players,
        _hero_invested,
        current_pot,
        stack_eff,
        hero_rp,
        villain_rp,
        bounty_value,
        edge_base,
        human_noise_factor,
        reference_status,
    );
    // Retorno via JS Float64Array para Fricção Zero O(1)
    js_sys::Float64Array::from(&out[..])
}

/// Interface FFI para Matriz de Insolvência
#[wasm_bindgen]
#[allow(clippy::too_many_arguments)]
pub fn solve_insolvency_matrix_binary(
    villain_mask: &[u8],
    board: &str,
    rp_factor: f64,
    hero_invested: f64,
    current_pot: f64,
    active_players: u32,
    iterations: u32,
    seed: u32,
    kappa: f64,
) -> js_sys::Array {
    let effective_villain = apply_kappa_mutation(villain_mask, kappa, seed);

    // Executa a amostra matemática de Risco O(1) usando Fricção Zero
    // (Como a FFI exige JS_SYS, extraímos a performance aqui)
    let eq_kernel =
        calculate_equity_monte_carlo_binary(&[], &effective_villain, board, iterations, seed, kappa);

    let eq_clamped = eq_kernel.clamp(0.0, 1.0);
    let max_feasible_tie = 2.0 * eq_clamped.min(1.0 - eq_clamped);
    let tie_rate = 0.05_f64.min(max_feasible_tie); // Baseline limitado ao teto viavel do simplex
    let win_rate = eq_clamped - (tie_rate * 0.5);
    let lose_rate = 1.0 - win_rate - tie_rate;

    // SOTA RIO (Reverse Implied Odds) Model
    let base_ev = (win_rate * current_pot) - (lose_rate * hero_invested);
    let rio_penalty = lose_rate * rp_factor * current_pot * (active_players as f64 * 0.3);
    let true_insolvency_ev = base_ev - rio_penalty;

    let risk_index = (rio_penalty / (current_pot + 0.01)) * (1.0 + (1.0 - kappa));

    let result = js_sys::Array::new();
    result.push(&JsValue::from_f64(win_rate));
    result.push(&JsValue::from_f64(lose_rate));
    result.push(&JsValue::from_f64(tie_rate));
    result.push(&JsValue::from_f64(true_insolvency_ev));
    result.push(&JsValue::from_f64(risk_index));

    result
}

/// SOTA: FFI Zero-Copy O(1) para Distorção Quântica
#[wasm_bindgen]
pub fn solve_icm_distortion_zerocopy(payload: &[f64]) -> js_sys::Float64Array {
    // [SOTA GUARD] Previne WASM Trap se o buffer TS/JS enviar dados truncados
    if payload.len() < 7 {
        panic!("SOTA GUARD: Payload zerocopy inconsistente. Esperado pelo menos 7 elementos.");
    }

    let ip_rp = payload[0];
    let oop_rp = payload[1];
    let _kappa = payload[2];
    let topologic_aggression = payload[3];
    let active_players = payload[4] as u32;
    let fold = payload[5];
    let raise = payload[6]; // Realinhado de 7 para 6 (extirpacao do 'call')

    // [SOTA GUARD] Blindagem da Integridade do Espaco de Probabilidade
    if fold < 0.0 || raise < 0.0 || (fold + raise) > 1.0001 {
        panic!(
            "Inconsistencia vetorial SOTA: fold ({}) + raise ({}) excedem 1.0",
            fold, raise
        );
    }

    let pressure = (oop_rp + ip_rp) / 2.0;

    // SOTA v4.6 GOLD: Unificacao de constantes para paridade absoluta com motor Python/v2
    let raise_shift =
        raise * (topologic_aggression - 1.0) - (pressure * 0.003 * active_players as f64);
    let mut new_raise = (raise + raise_shift).max(0.0);

    let fold_shift = fold * (pressure * 0.012) + (raise - new_raise).max(0.0);
    let mut new_fold = (fold + fold_shift).clamp(0.0, 1.0);

    let mut new_call = (1.0 - new_fold - new_raise).max(0.0);
    let total = new_fold + new_call + new_raise;
    if total > 0.0 {
        new_fold /= total;
        new_call /= total;
        new_raise /= total;
    } else {
        new_fold = 1.0;
        new_call = 0.0;
        new_raise = 0.0;
    }

    let out_array = js_sys::Float64Array::new_with_length(3);
    out_array.set_index(0, new_fold);
    out_array.set_index(1, new_call);
    out_array.set_index(2, new_raise);

    out_array
}

/// SOTA v4.2: Topologic Aggression 2.0 (Gravidade do Pote)
/// Implementa a inércia estratégica e o Downward Drift dinâmico.
#[wasm_bindgen]
#[allow(clippy::too_many_arguments)]
pub fn solve_icm_distortion_v2(
    ip_rp: f64,
    oop_rp: f64,
    topologic_aggression: f64,
    active_players: u32,
    pot_size: f64,
    street_idx: u32,
    fold: f64,
    raise: f64,
) -> js_sys::Float64Array {
    // [SOTA GUARD] Blindagem da Integridade do Espaco de Probabilidade
    if fold < 0.0 || raise < 0.0 || (fold + raise) > 1.0001 {
        panic!(
            "Inconsistencia vetorial SOTA: fold ({}) + raise ({}) excedem 1.0",
            fold, raise
        );
    }

    // Cálculo de Gravidade (G): ln(pot/7.5). 7.5bb é o baseline de SRP.
    let gravity = (pot_size * INV_7_5).ln().max(0.0);

    // Amortecimento (Damping): Reduz a sensibilidade da agressão em potes gigantes
    let damping = 1.0 / (1.0 + gravity * 0.12);
    let effective_aggression = 1.0 + (topologic_aggression - 1.0) * damping;

    let pressure = (oop_rp + ip_rp) * 0.5;

    // Downward Drift: Pressão RP converte Raise em Small Bet ou Check/Call
    // Escala com a street e com a gravidade
    let drift_base = 0.004 * (street_idx as f64 + 1.0);
    let drift_penalty = raise * (pressure * drift_base * (1.0 + gravity * 0.5));

    let raise_shift = raise * (effective_aggression - 1.0)
        - drift_penalty
        - (pressure * 0.003 * active_players as f64);

    let mut new_raise = (raise + raise_shift).max(0.0);

    // Fold Shift: Limitado pelo Teto de RP (D5/D6)
    // O teto impede que o fold suba indefinidamente em situações de pot commitment
    let max_fold_allowed = 0.88 - (gravity * 0.05).min(0.3);
    let fold_shift = fold * (pressure * 0.012) + (raise - new_raise).max(0.0);
    let mut new_fold = (fold + fold_shift).max(0.0).min(max_fold_allowed);

    let mut new_call = (1.0 - new_fold - new_raise).max(0.0);
    let total = new_fold + new_call + new_raise;

    if total > 0.0 {
        let inv_total = 1.0 / total;
        new_fold *= inv_total;
        new_call *= inv_total;
        new_raise *= inv_total;
    } else {
        new_fold = 1.0;
        new_call = 0.0;
        new_raise = 0.0;
    }

    let out_array = js_sys::Float64Array::new_with_length(3);
    out_array.set_index(0, new_fold);
    out_array.set_index(1, new_call);
    out_array.set_index(2, new_raise);

    out_array
}

/// Interface FFI para Distorção Quântica (Nash)
#[wasm_bindgen]
pub fn solve_icm_distortion_binary(
    ip_rp: f64,
    oop_rp: f64,
    topologic_aggression: f64,
    active_players: u32,
    freqs: JsValue,
) -> JsValue {
    let fold_val =
        js_sys::Reflect::get(&freqs, &JsValue::from_str("fold")).unwrap_or(JsValue::from_f64(0.0));
    let raise_val =
        js_sys::Reflect::get(&freqs, &JsValue::from_str("raise")).unwrap_or(JsValue::from_f64(0.0));

    let fold = fold_val.as_f64().unwrap_or(0.0);
    let raise = raise_val.as_f64().unwrap_or(0.0);

    // [SOTA GUARD] Blindagem da Integridade do Espaco de Probabilidade
    if fold < 0.0 || raise < 0.0 || (fold + raise) > 1.0001 {
        panic!(
            "Inconsistencia vetorial SOTA: fold ({}) + raise ({}) excedem 1.0",
            fold, raise
        );
    }

    let pressure = (oop_rp + ip_rp) * 0.5;

    // SOTA v4.6 GOLD: Unificacao de constantes para paridade absoluta com motor Python/v2
    let raise_shift =
        raise * (topologic_aggression - 1.0) - (pressure * 0.003 * active_players as f64);
    let mut new_raise = (raise + raise_shift).max(0.0);

    let fold_shift = fold * (pressure * 0.012) + (raise - new_raise).max(0.0);
    let mut new_fold = (fold + fold_shift).clamp(0.0, 1.0);

    let mut new_call = (1.0 - new_fold - new_raise).max(0.0);
    let total = new_fold + new_call + new_raise;
    if total > 0.0 {
        let inv_total = 1.0 / total;
        new_fold *= inv_total;
        new_call *= inv_total;
        new_raise *= inv_total;
    } else {
        new_fold = 1.0;
        new_call = 0.0;
        new_raise = 0.0;
    }

    let result = js_sys::Object::new();
    js_sys::Reflect::set(
        &result,
        &JsValue::from_str("fold"),
        &JsValue::from_f64(new_fold),
    )
    .unwrap();
    js_sys::Reflect::set(
        &result,
        &JsValue::from_str("call"),
        &JsValue::from_f64(new_call),
    )
    .unwrap();
    js_sys::Reflect::set(
        &result,
        &JsValue::from_str("raise"),
        &JsValue::from_f64(new_raise),
    )
    .unwrap();

    result.into()
}

// ========================================================================
// SOTA v7.0 GOLD: MULTIWAY QUANTUM KERNEL (ZERO-COPY)
// ========================================================================

// SOTA LUT (Look-Up Table) de Combos
// Em produção, garanta que a ordem (0..1326) enviada pelo Python bata exatamente com esta tradução.
const fn generate_combo_lut() -> [(u8, u8); 1326] {
    let mut lut = [(0, 0); 1326];
    let mut count = 0;
    let mut c1 = 1;
    while c1 < 52 {
        let mut c2 = 0;
        while c2 < c1 {
            lut[count] = (c1, c2);
            count += 1;
            c2 += 1;
        }
        c1 += 1;
    }
    lut
}

static COMBO_LUT: [(u8, u8); 1326] = generate_combo_lut();

#[inline(always)]
fn index_to_cards(combo_idx: usize) -> (u8, u8) {
    // O(1) PURO: Extração de matriz gravada no binário (Zero Loop)
    COMBO_LUT[combo_idx % 1326]
}

// SOTA v7.1: Binary Search Range Sorteio O(log 1326) sobre a CDF Purificada
#[inline(always)]
fn draw_multiway_combo(rng: &mut u64, cdf: &[f64; 1326], total_mass: f64) -> (u8, u8) {
    // Se o player estiver morto ou em fold (massa zero), retorna lixo passivo
    if total_mass <= 1e-9 {
        return (1, 0);
    }

    let dart = ((next_u32(rng) as f64) / 4294967295.0) * total_mass;

    // Busca binária O(log N) no array cumulativo
    let mut low = 0;
    let mut high = 1325;

    while low < high {
        let mid = low + (high - low) / 2;
        if cdf[mid] < dart {
            low = mid + 1;
        } else {
            high = mid;
        }
    }

    index_to_cards(low)
}

/// Equidade multiway por Monte Carlo com avaliacao real de maos.
///
/// Ate 2026-09-16 este kernel sorteava os combos, rejeitava colisoes e nunca avaliava
/// mao nenhuma: `wins` ficava em zero e o worker rotulava a saida como `scaffold`. Agora
/// cada iteracao valida completa o board, avalia as sete cartas de cada jogador e divide
/// o pote entre os empatados. Devolve (equidades, abortou_por_colisao).
///
/// `ranges` tem `num_players * 1326` pesos nao negativos, na ordem de `COMBO_LUT`.
/// Combos que colidem com o board recebem massa zero antes do sorteio.
pub fn multiway_equity_core(
    ranges: &[f64],
    num_players: usize,
    board_mask: u64,
    target_iterations: u32,
    seed: u32,
) -> Result<(Vec<f64>, bool), &'static str> {
    if !(2..=9).contains(&num_players) {
        return Err("multiway exige de 2 a 9 jogadores");
    }
    if ranges.len() != num_players * 1326 {
        return Err("ranges deve ter num_players * 1326 pesos");
    }
    if board_mask >> 52 != 0 || board_mask.count_ones() > 5 {
        return Err("board_mask deve ter no maximo 5 cartas validas");
    }

    let board_known: Vec<u8> = (0..52u8)
        .filter(|c| board_mask & (1u64 << c) != 0)
        .collect();
    let mut player_cdfs = vec![[0.0f64; 1326]; num_players];
    let mut player_total_mass = vec![0.0f64; num_players];
    for p in 0..num_players {
        let mut acc = 0.0;
        for c in 0..1326 {
            let (c1, c2) = COMBO_LUT[c];
            if board_mask & ((1u64 << c1) | (1u64 << c2)) == 0 {
                acc += ranges[p * 1326 + c].max(0.0);
            }
            player_cdfs[p][c] = acc;
        }
        if acc <= 1e-12 {
            return Err("um jogador ficou sem combo possivel com este board");
        }
        player_total_mass[p] = acc;
    }

    let mut wins = vec![0.0f64; num_players];
    let mut rng_state = (seed as u64) | ((seed as u64) << 32);
    let mut valid_iterations = 0u32;
    let mut consecutive_collisions = 0u32;
    let mut aborted = false;
    let mut hands = [(0u8, 0u8); 9];
    let mut powers = [0u32; 9];

    'mc_loop: while valid_iterations < target_iterations {
        let mut dead = board_mask;
        for p in 0..num_players {
            let combo = draw_multiway_combo(&mut rng_state, &player_cdfs[p], player_total_mass[p]);
            let combo_mask = (1u64 << combo.0) | (1u64 << combo.1);
            if dead & combo_mask != 0 {
                consecutive_collisions += 1;
                if consecutive_collisions > 256 {
                    aborted = true;
                    break 'mc_loop;
                }
                continue 'mc_loop;
            }
            dead |= combo_mask;
            hands[p] = combo;
        }
        consecutive_collisions = 0;
        valid_iterations += 1;

        let mut board = [0u8; 5];
        for (i, slot) in board.iter_mut().enumerate() {
            *slot = match board_known.get(i) {
                Some(&card) => card,
                None => draw_card(&mut rng_state, &mut dead),
            };
        }

        let mut best = 0u32;
        let mut tied = 0u32;
        for p in 0..num_players {
            let (h1, h2) = hands[p];
            let power =
                evaluate_7cards(&[h1, h2, board[0], board[1], board[2], board[3], board[4]]);
            powers[p] = power;
            if power > best {
                best = power;
                tied = 1;
            } else if power == best {
                tied += 1;
            }
        }
        let share = 1.0 / tied as f64;
        for p in 0..num_players {
            if powers[p] == best {
                wins[p] += share;
            }
        }
    }

    let divisor = (valid_iterations as f64).max(1.0);
    Ok((wins.iter().map(|w| w / divisor).collect(), aborted))
}

/// SOTA: FFI Zero-Copy Pointer Input Multiway
/// O ecossistema React/WebWorker deposita a matriz probabilistica diretamente na memoria partilhada.
/// Saida: `num_players` equidades seguidas de 1.0 se o disjuntor de colisao abortou, 0.0 se nao.
#[wasm_bindgen]
#[allow(clippy::not_unsafe_ptr_arg_deref)] // FFI wasm-bindgen: o ponteiro vem de alloc_range_buffer
pub fn calculate_multiway_equity_zerocopy(
    ranges_ptr: *const f64, // Ponteiro RAM direto da matriz Float64Array
    num_players: usize,
    board_mask: u64,
    target_iterations: u32,
    seed: u32,
) -> js_sys::Float64Array {
    if !(2..=9).contains(&num_players) {
        panic!("[ENTROPIA FATAL] Multiway simulador exige matriz entre 2 a 9 nos topologicos.");
    }
    // SAFETY: o chamador aloca `num_players * 1326` f64 com alloc_range_buffer e os preenche.
    let ranges = unsafe { std::slice::from_raw_parts(ranges_ptr, num_players * 1326) };
    let (equities, aborted) =
        match multiway_equity_core(ranges, num_players, board_mask, target_iterations, seed) {
            Ok(saida) => saida,
            Err(motivo) => panic!("[ENTROPIA FATAL] {motivo}"),
        };
    let out_array = js_sys::Float64Array::new_with_length((num_players + 1) as u32);
    for (p, eq) in equities.iter().enumerate() {
        out_array.set_index(p as u32, *eq);
    }
    out_array.set_index(num_players as u32, if aborted { 1.0 } else { 0.0 });
    out_array
}

// ========================================================================
// SOTA MEMORY BRIDGE: ZERO-COPY ALLOCATION
// ========================================================================

/// Aloca um buffer contíguo no Heap do WASM e devolve o ponteiro bruto ao JS.
/// Garante que o React deposite o array de ranges sem overflow.
#[wasm_bindgen]
pub fn alloc_range_buffer(size: usize) -> *mut f64 {
    // Previne alocações catastróficas que excedam os limites teóricos de ranges
    if size == 0 || size > 1326 * 9 {
        panic!("SOTA GUARD: Tentativa de alocação de buffer de ranges fora dos limites (0 ou > 11934 floats).");
    }
    let mut buf = Vec::with_capacity(size);
    let ptr = buf.as_mut_ptr();
    // Vaza a memória intencionalmente. O ownership passa para o Frontend (React).
    std::mem::forget(buf);
    ptr
}

/// Libera a memória previamente alocada. Mandatório no ciclo de vida (useEffect) do React.
#[wasm_bindgen]
#[allow(clippy::not_unsafe_ptr_arg_deref)] // FFI wasm-bindgen: libera o que alloc_range_buffer entregou
pub fn free_range_buffer(ptr: *mut f64, size: usize) {
    unsafe {
        // Reconstrói o Vec a partir do ponteiro e deixa ele sair de escopo (Drop = Free)
        let _ = Vec::from_raw_parts(ptr, 0, size);
    }
}

#[cfg(test)]
mod pluribus_adapter_tests {
    use super::*;

    #[test]
    fn shared_flop_scenario_matches_the_cross_runtime_contract() {
        let output =
            solve_pluribus_multiway_core(100.0, 3, &[200.0, 160.0, 180.0], 2.25, 0.85, 0, 1, 3, 30)
                .expect("the canonical scenario must be valid");

        assert_eq!(output[4], 33.75);
        assert_eq!(output[10], 160.0);
        assert_eq!(output[11], 1.6);
        assert_eq!(output[12], 50.0);
        assert_eq!(output[13], 100.0);
        assert_eq!(output[14], 2.0);
        assert_eq!(output[15], 6.75);
        assert_eq!(output[17], 56.625);
        assert_eq!(output[18], 36.3);
    }

    #[test]
    fn rejects_impossible_stack_and_horizon_inputs() {
        assert_eq!(
            solve_pluribus_multiway_core(100.0, 3, &[100.0, 100.0], 2.25, 0.5, 0, 1, 1, 10),
            Err("active_stacks length must equal num_players")
        );
        assert_eq!(
            solve_pluribus_multiway_core(100.0, 3, &[100.0, 100.0, 100.0], 2.25, 0.5, 0, 3, 2, 10,),
            Err("depth_streets exceeds the selected street horizon")
        );
    }
}

#[cfg(test)]
mod multiway_equity_tests {
    use super::*;

    fn card(rank: u8, suit: u8) -> u8 {
        (rank << 2) | suit
    }

    fn range_de(combos: &[(u8, u8)]) -> Vec<f64> {
        let mut r = vec![0.0; 1326];
        for &(a, b) in combos {
            let idx = COMBO_LUT
                .iter()
                .position(|&(x, y)| (x, y) == (a, b) || (x, y) == (b, a))
                .expect("combo existe na LUT");
            r[idx] = 1.0;
        }
        r
    }

    #[test]
    fn aa_contra_72o_fica_perto_da_equidade_conhecida() {
        // AsAh x 7d2c: equidade exata tabelada ~87,6% para os ases.
        let mut ranges = range_de(&[(card(12, 0), card(12, 1))]);
        ranges.extend(range_de(&[(card(5, 2), card(0, 3))]));
        let (eq, abortou) = multiway_equity_core(&ranges, 2, 0, 200_000, 7).unwrap();
        assert!(!abortou);
        assert!((eq[0] - 0.876).abs() < 0.01, "AA x 72o deu {}", eq[0]);
        assert!((eq[0] + eq[1] - 1.0).abs() < 1e-9);
    }

    #[test]
    fn ranges_identicos_dividem_a_equidade_por_igual() {
        let uniforme = vec![1.0; 1326];
        let ranges: Vec<f64> = (0..4).flat_map(|_| uniforme.clone()).collect();
        let (eq, abortou) = multiway_equity_core(&ranges, 4, 0, 100_000, 11).unwrap();
        assert!(!abortou);
        assert!((eq.iter().sum::<f64>() - 1.0).abs() < 1e-9);
        for e in eq {
            assert!((e - 0.25).abs() < 0.01, "equidade {e} longe de 1/4");
        }
    }

    #[test]
    fn board_completo_e_deterministico_e_empate_divide() {
        // Board Ah Kh Qh Jh Th: royal na mesa, todos empatam.
        let board = [
            card(12, 1),
            card(11, 1),
            card(10, 1),
            card(9, 1),
            card(8, 1),
        ]
        .iter()
        .fold(0u64, |m, &c| m | (1u64 << c));
        let mut ranges = range_de(&[(card(0, 0), card(1, 0))]);
        ranges.extend(range_de(&[(card(2, 2), card(3, 3))]));
        let (eq, _) = multiway_equity_core(&ranges, 2, board, 1_000, 3).unwrap();
        assert!((eq[0] - 0.5).abs() < 1e-9 && (eq[1] - 0.5).abs() < 1e-9);
    }

    #[test]
    fn rejeita_entrada_impossivel() {
        assert!(multiway_equity_core(&[1.0; 1326], 1, 0, 10, 1).is_err());
        assert!(multiway_equity_core(&[1.0; 1326], 2, 0, 10, 1).is_err());
        assert!(multiway_equity_core(&vec![0.0; 2652], 2, 0, 10, 1).is_err());
        assert!(multiway_equity_core(&vec![1.0; 2652], 2, 0b111111, 10, 1).is_err());
    }
}
