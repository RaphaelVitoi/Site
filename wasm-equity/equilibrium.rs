//! Matrix-Free Last-Iterate Equilibrium Solvers (OGDA & Chambolle-Pock PDHG)
//! supporting both dense matrices and Sparse CSR matrices in O(nnz) time/memory.
//!
//! Zero-sum bilinear saddle-point formulation:
//!     max_{x in Delta_m} min_{y in Delta_n}  x^T A y

const ZERO_TOL: f64 = 1e-14;
const SPECTRAL_ITERS: usize = 25;

#[derive(Debug, Clone, PartialEq)]
pub struct EquilibriumSolution {
    pub game_value: f64,
    pub duality_gap: f64,
    pub iterations_run: u32,
    pub spectral_norm: f64,
    pub hero_strategy: Vec<f64>,
    pub villain_strategy: Vec<f64>,
}

/// Exact Euclidean projection onto the probability simplex (Duchi et al., 2008).
pub fn project_simplex(values: &mut [f64]) {
    let n = values.len();
    if n == 0 {
        return;
    }
    if n == 1 {
        values[0] = 1.0;
        return;
    }

    let mut sorted = values.to_vec();
    sorted.sort_by(|a, b| b.total_cmp(a));

    let mut cumsum = 0.0_f64;
    let mut rho = 0_usize;
    let mut theta = 0.0_f64;
    for (idx, &val) in sorted.iter().enumerate() {
        cumsum += val;
        let candidate_theta = (cumsum - 1.0) / ((idx + 1) as f64);
        if val - candidate_theta > 0.0 {
            rho = idx;
            theta = candidate_theta;
        }
    }

    let _ = rho;
    let mut sum = 0.0_f64;
    for val in values.iter_mut() {
        let projected = (*val - theta).max(0.0);
        *val = projected;
        sum += projected;
    }

    if sum > 0.0 {
        let inv = 1.0 / sum;
        for val in values.iter_mut() {
            *val *= inv;
        }
    } else {
        let uniform = 1.0 / (n as f64);
        values.fill(uniform);
    }
}

trait PayoffOperator {
    fn rows(&self) -> usize;
    fn cols(&self) -> usize;
    fn matvec(&self, y: &[f64], out: &mut [f64]);
    fn rmatvec(&self, x: &[f64], out: &mut [f64]);
    fn frobenius_norm(&self) -> f64;
}

struct DenseMatrix<'a> {
    rows: usize,
    cols: usize,
    data: &'a [f64],
}

impl PayoffOperator for DenseMatrix<'_> {
    fn rows(&self) -> usize {
        self.rows
    }

    fn cols(&self) -> usize {
        self.cols
    }

    fn matvec(&self, y: &[f64], out: &mut [f64]) {
        for (i, out_i) in out.iter_mut().enumerate().take(self.rows) {
            let row = &self.data[i * self.cols..(i + 1) * self.cols];
            let mut acc = 0.0_f64;
            for (a, b) in row.iter().zip(y.iter()) {
                acc += (*a) * (*b);
            }
            *out_i = acc;
        }
    }

    fn rmatvec(&self, x: &[f64], out: &mut [f64]) {
        out.fill(0.0);
        for (i, &xi) in x.iter().enumerate().take(self.rows) {
            if xi == 0.0 {
                continue;
            }
            let row = &self.data[i * self.cols..(i + 1) * self.cols];
            for (out_j, &aij) in out.iter_mut().zip(row.iter()) {
                *out_j += xi * aij;
            }
        }
    }

    fn frobenius_norm(&self) -> f64 {
        self.data.iter().map(|v| v * v).sum::<f64>().sqrt()
    }
}

struct CsrMatrix<'a> {
    rows: usize,
    cols: usize,
    row_ptr: &'a [u32],
    col_idx: &'a [u32],
    values: &'a [f64],
}

impl<'a> CsrMatrix<'a> {
    fn new(
        row_ptr: &'a [u32],
        col_idx: &'a [u32],
        values: &'a [f64],
        rows: usize,
        cols: usize,
    ) -> Result<Self, &'static str> {
        if rows == 0 || cols == 0 {
            return Err("rows and cols must be positive");
        }
        if row_ptr.len() != rows + 1 {
            return Err("row_ptr length must equal rows + 1");
        }
        if col_idx.len() != values.len() {
            return Err("col_idx and values lengths must match");
        }
        if row_ptr[0] != 0 {
            return Err("row_ptr[0] must be 0");
        }
        for w in row_ptr.windows(2) {
            if w[1] < w[0] {
                return Err("row_ptr must be non-decreasing");
            }
        }
        if (row_ptr[rows] as usize) != values.len() {
            return Err("row_ptr[rows] must equal values length");
        }
        for &col in col_idx {
            if (col as usize) >= cols {
                return Err("col_idx out of bounds");
            }
        }
        if values.iter().any(|v| !v.is_finite()) {
            return Err("values must contain only finite numbers");
        }
        Ok(Self {
            rows,
            cols,
            row_ptr,
            col_idx,
            values,
        })
    }
}

impl PayoffOperator for CsrMatrix<'_> {
    fn rows(&self) -> usize {
        self.rows
    }

    fn cols(&self) -> usize {
        self.cols
    }

    fn matvec(&self, y: &[f64], out: &mut [f64]) {
        for (i, out_i) in out.iter_mut().enumerate().take(self.rows) {
            let start = self.row_ptr[i] as usize;
            let end = self.row_ptr[i + 1] as usize;
            let mut acc = 0.0_f64;
            for k in start..end {
                acc += self.values[k] * y[self.col_idx[k] as usize];
            }
            *out_i = acc;
        }
    }

    fn rmatvec(&self, x: &[f64], out: &mut [f64]) {
        out.fill(0.0);
        for (i, &xi) in x.iter().enumerate().take(self.rows) {
            if xi == 0.0 {
                continue;
            }
            let start = self.row_ptr[i] as usize;
            let end = self.row_ptr[i + 1] as usize;
            for k in start..end {
                out[self.col_idx[k] as usize] += xi * self.values[k];
            }
        }
    }

    fn frobenius_norm(&self) -> f64 {
        self.values.iter().map(|v| v * v).sum::<f64>().sqrt()
    }
}

fn l2_norm(v: &[f64]) -> f64 {
    v.iter().map(|x| x * x).sum::<f64>().sqrt()
}

fn power_iterate_seed<O: PayoffOperator>(op: &O, mut v: Vec<f64>) -> f64 {
    let m = op.rows();
    let n = op.cols();
    let norm_v0 = l2_norm(&v);
    if norm_v0 <= ZERO_TOL {
        return 0.0;
    }
    for x in &mut v {
        *x /= norm_v0;
    }

    let mut u = vec![0.0_f64; m];
    let mut w = vec![0.0_f64; n];
    op.matvec(&v, &mut u);
    let mut sigma = l2_norm(&u);
    if sigma <= ZERO_TOL {
        return 0.0;
    }

    for _ in 0..SPECTRAL_ITERS {
        op.matvec(&v, &mut u);
        let nu = l2_norm(&u);
        if nu <= ZERO_TOL {
            break;
        }
        sigma = nu;
        let inv_u = 1.0 / nu;
        for val in &mut u {
            *val *= inv_u;
        }
        op.rmatvec(&u, &mut w);
        let nw = l2_norm(&w);
        if nw <= ZERO_TOL {
            break;
        }
        let inv_w = 1.0 / nw;
        for (vj, &wj) in v.iter_mut().zip(w.iter()) {
            *vj = wj * inv_w;
        }
    }
    sigma
}

fn estimate_spectral_norm<O: PayoffOperator>(op: &O) -> f64 {
    let frob = op.frobenius_norm();
    if frob <= ZERO_TOL {
        return 0.0;
    }
    let n = op.cols();
    let v1: Vec<f64> = (0..n).map(|j| 1.0 + 0.31 * ((j + 1) as f64)).collect();
    let s1 = power_iterate_seed(op, v1);
    let s2 = if n >= 2 {
        let v2: Vec<f64> = (0..n)
            .map(|j| {
                let sign = if j % 2 == 0 { 1.0 } else { -1.0 };
                sign * (1.0 + 0.17 * ((j + 1) as f64))
            })
            .collect();
        power_iterate_seed(op, v2)
    } else {
        0.0
    };
    let sigma = s1.max(s2);
    if sigma <= ZERO_TOL {
        frob
    } else {
        (sigma * 1.02).min(frob)
    }
}

fn evaluate_saddle_point_from_products(x: &[f64], ay: &[f64], atx: &[f64]) -> (f64, f64) {
    let mut value = 0.0_f64;
    let mut best_hero = f64::NEG_INFINITY;
    for (&xi, &ayi) in x.iter().zip(ay.iter()) {
        value += xi * ayi;
        if ayi > best_hero {
            best_hero = ayi;
        }
    }
    let mut best_villain_counter = f64::INFINITY;
    for &atxj in atx.iter() {
        if atxj < best_villain_counter {
            best_villain_counter = atxj;
        }
    }
    let gap = (best_hero - best_villain_counter).max(0.0);
    (value, gap)
}

fn evaluate_saddle_point<O: PayoffOperator>(
    op: &O,
    x: &[f64],
    y: &[f64],
    ay: &mut [f64],
    atx: &mut [f64],
) -> (f64, f64) {
    op.matvec(y, ay);
    op.rmatvec(x, atx);
    evaluate_saddle_point_from_products(x, ay, atx)
}

fn validate_dense_and_params(
    payoffs: &[f64],
    rows: usize,
    cols: usize,
    max_iters: u32,
    tol: f64,
) -> Result<(), &'static str> {
    if rows == 0 || cols == 0 {
        return Err("rows and cols must be positive");
    }
    let expected = rows
        .checked_mul(cols)
        .ok_or("matrix dimensions overflow usize")?;
    if payoffs.len() != expected {
        return Err("payoffs length must equal rows * cols");
    }
    if payoffs.iter().any(|v| !v.is_finite()) {
        return Err("payoffs must contain only finite numbers");
    }
    if max_iters == 0 {
        return Err("max_iters must be positive");
    }
    if !tol.is_finite() || tol <= 0.0 {
        return Err("tol must be finite and positive");
    }
    Ok(())
}

pub fn solve_matrix_game_ogda_core(
    payoffs: &[f64],
    rows: usize,
    cols: usize,
    max_iters: u32,
    tol: f64,
    step_scale: f64,
) -> Result<EquilibriumSolution, &'static str> {
    validate_dense_and_params(payoffs, rows, cols, max_iters, tol)?;
    let op = DenseMatrix {
        rows,
        cols,
        data: payoffs,
    };
    run_ogda_op(&op, max_iters, tol, step_scale)
}

fn run_ogda_op<O: PayoffOperator>(
    op: &O,
    max_iters: u32,
    tol: f64,
    step_scale: f64,
) -> Result<EquilibriumSolution, &'static str> {
    if !step_scale.is_finite() || step_scale <= 0.0 || step_scale > 0.49 {
        return Err("step_scale must be finite and in (0, 0.49]");
    }
    let m = op.rows();
    let n = op.cols();
    let mut x = vec![1.0 / (m as f64); m];
    let mut y = vec![1.0 / (n as f64); n];
    let spectral_norm = estimate_spectral_norm(op);
    if spectral_norm == 0.0 {
        return Ok(EquilibriumSolution {
            game_value: 0.0,
            duality_gap: 0.0,
            iterations_run: 0,
            spectral_norm: 0.0,
            hero_strategy: x,
            villain_strategy: y,
        });
    }

    let eta = step_scale / spectral_norm;
    let mut gx = vec![0.0_f64; m];
    let mut gy = vec![0.0_f64; n];
    op.matvec(&y, &mut gx);
    op.rmatvec(&x, &mut gy);
    let mut prev_gx = gx.clone();
    let mut prev_gy = gy.clone();
    let mut x_next = vec![0.0_f64; m];
    let mut y_next = vec![0.0_f64; n];

    let mut iterations_run = max_iters;
    let mut final_value = 0.0_f64;
    let mut final_gap = 0.0_f64;

    for iter in 1..=max_iters {
        for i in 0..m {
            x_next[i] = x[i] + eta * (2.0 * gx[i] - prev_gx[i]);
        }
        project_simplex(&mut x_next);

        for j in 0..n {
            y_next[j] = y[j] - eta * (2.0 * gy[j] - prev_gy[j]);
        }
        project_simplex(&mut y_next);

        std::mem::swap(&mut prev_gx, &mut gx);
        std::mem::swap(&mut prev_gy, &mut gy);
        x.copy_from_slice(&x_next);
        y.copy_from_slice(&y_next);

        op.matvec(&y, &mut gx);
        op.rmatvec(&x, &mut gy);

        if iter % 10 == 0 || iter == max_iters {
            let (value, gap) = evaluate_saddle_point_from_products(&x, &gx, &gy);
            final_value = value;
            final_gap = gap;
            if gap <= tol {
                iterations_run = iter;
                break;
            }
        }
    }

    Ok(EquilibriumSolution {
        game_value: final_value,
        duality_gap: final_gap,
        iterations_run,
        spectral_norm,
        hero_strategy: x,
        villain_strategy: y,
    })
}

fn run_pdhg_op<O: PayoffOperator>(
    op: &O,
    max_iters: u32,
    tol: f64,
    theta: f64,
) -> Result<EquilibriumSolution, &'static str> {
    if !theta.is_finite() || !(0.0..=1.0).contains(&theta) {
        return Err("theta must be finite and in [0, 1]");
    }
    let m = op.rows();
    let n = op.cols();
    let mut x = vec![1.0 / (m as f64); m];
    let mut y = vec![1.0 / (n as f64); n];
    let spectral_norm = estimate_spectral_norm(op);
    if spectral_norm == 0.0 {
        return Ok(EquilibriumSolution {
            game_value: 0.0,
            duality_gap: 0.0,
            iterations_run: 0,
            spectral_norm: 0.0,
            hero_strategy: x,
            villain_strategy: y,
        });
    }

    let step = 0.9 / spectral_norm;
    let mut x_bar = x.clone();
    let mut x_next = vec![0.0_f64; m];
    let mut ay = vec![0.0_f64; m];
    let mut atx_bar = vec![0.0_f64; n];

    let mut iterations_run = max_iters;
    let mut final_value = 0.0_f64;
    let mut final_gap = 0.0_f64;

    for iter in 1..=max_iters {
        op.matvec(&y, &mut ay);
        for i in 0..m {
            x_next[i] = x[i] + step * ay[i];
        }
        project_simplex(&mut x_next);

        for i in 0..m {
            x_bar[i] = x_next[i] + theta * (x_next[i] - x[i]);
        }
        x.copy_from_slice(&x_next);

        op.rmatvec(&x_bar, &mut atx_bar);
        for j in 0..n {
            y[j] -= step * atx_bar[j];
        }
        project_simplex(&mut y);

        if iter % 10 == 0 || iter == max_iters {
            let (value, gap) = evaluate_saddle_point(op, &x, &y, &mut ay, &mut atx_bar);
            final_value = value;
            final_gap = gap;
            if gap <= tol {
                iterations_run = iter;
                break;
            }
        }
    }

    Ok(EquilibriumSolution {
        game_value: final_value,
        duality_gap: final_gap,
        iterations_run,
        spectral_norm,
        hero_strategy: x,
        villain_strategy: y,
    })
}

pub fn solve_matrix_game_pdhg_core(
    payoffs: &[f64],
    rows: usize,
    cols: usize,
    max_iters: u32,
    tol: f64,
    theta: f64,
) -> Result<EquilibriumSolution, &'static str> {
    validate_dense_and_params(payoffs, rows, cols, max_iters, tol)?;
    let op = DenseMatrix {
        rows,
        cols,
        data: payoffs,
    };
    run_pdhg_op(&op, max_iters, tol, theta)
}

#[allow(clippy::too_many_arguments)]
pub fn solve_sparse_game_pdhg_core(
    row_ptr: &[u32],
    col_idx: &[u32],
    values: &[f64],
    rows: usize,
    cols: usize,
    max_iters: u32,
    tol: f64,
    theta: f64,
) -> Result<EquilibriumSolution, &'static str> {
    if max_iters == 0 {
        return Err("max_iters must be positive");
    }
    if !tol.is_finite() || tol <= 0.0 {
        return Err("tol must be finite and positive");
    }
    let op = CsrMatrix::new(row_ptr, col_idx, values, rows, cols)?;
    run_pdhg_op(&op, max_iters, tol, theta)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn simplex_projection_enforces_unit_mass() {
        let mut v = vec![0.2, 0.9, -0.5, 0.4];
        project_simplex(&mut v);
        let sum: f64 = v.iter().sum();
        assert!((sum - 1.0).abs() < 1e-12);
        assert!(v.iter().all(|&x| x >= 0.0));
        assert_eq!(v[2], 0.0);
    }

    #[test]
    fn matching_pennies_converges_for_ogda_and_pdhg() {
        let payoffs = [1.0, -1.0, -1.0, 1.0];
        let ogda = solve_matrix_game_ogda_core(&payoffs, 2, 2, 2000, 1e-7, 0.45).unwrap();
        let pdhg = solve_matrix_game_pdhg_core(&payoffs, 2, 2, 2000, 1e-7, 1.0).unwrap();

        for sol in [&ogda, &pdhg] {
            assert!(sol.duality_gap < 1e-5, "gap={}", sol.duality_gap);
            assert!(sol.game_value.abs() < 1e-5, "val={}", sol.game_value);
            assert!((sol.hero_strategy[0] - 0.5).abs() < 1e-4);
            assert!((sol.villain_strategy[0] - 0.5).abs() < 1e-4);
        }
    }

    #[test]
    fn rock_paper_scissors_converges_to_uniform_equilibrium() {
        let payoffs = [0.0, -1.0, 1.0, 1.0, 0.0, -1.0, -1.0, 1.0, 0.0];
        let ogda = solve_matrix_game_ogda_core(&payoffs, 3, 3, 2000, 1e-7, 0.45).unwrap();
        let pdhg = solve_matrix_game_pdhg_core(&payoffs, 3, 3, 2000, 1e-7, 1.0).unwrap();

        for sol in [&ogda, &pdhg] {
            assert!(sol.duality_gap < 1e-5, "gap={}", sol.duality_gap);
            assert!(sol.game_value.abs() < 1e-5, "val={}", sol.game_value);
            for &p in sol.hero_strategy.iter().chain(sol.villain_strategy.iter()) {
                assert!((p - (1.0 / 3.0)).abs() < 1e-4);
            }
        }
    }

    #[test]
    fn clairvoyance_asymmetric_river_game_hits_exact_mdf_and_bluff_freq() {
        // Pot P=1, Bet B=2 (2x overbet): A = [[1.5, 0.5], [0.5, 1.0]]
        // Nash: x* = [1/3, 2/3], y* = [1/3, 2/3], value = 5/6.
        let payoffs = [1.5, 0.5, 0.5, 1.0];
        let ogda = solve_matrix_game_ogda_core(&payoffs, 2, 2, 4000, 1e-7, 0.45).unwrap();
        let pdhg = solve_matrix_game_pdhg_core(&payoffs, 2, 2, 4000, 1e-7, 1.0).unwrap();

        for sol in [&ogda, &pdhg] {
            assert!(sol.duality_gap < 1e-5, "gap={}", sol.duality_gap);
            assert!((sol.game_value - (5.0 / 6.0)).abs() < 1e-4);
            assert!((sol.hero_strategy[0] - (1.0 / 3.0)).abs() < 1e-4);
            assert!((sol.hero_strategy[1] - (2.0 / 3.0)).abs() < 1e-4);
            assert!((sol.villain_strategy[0] - (1.0 / 3.0)).abs() < 1e-4);
            assert!((sol.villain_strategy[1] - (2.0 / 3.0)).abs() < 1e-4);
        }
    }

    #[test]
    fn dominated_pure_strategy_hits_exact_corner() {
        let payoffs = [3.0, 2.0, 1.0, 0.0];
        let sol = solve_matrix_game_pdhg_core(&payoffs, 2, 2, 500, 1e-8, 1.0).unwrap();
        assert!(sol.duality_gap < 1e-7);
        assert!((sol.game_value - 2.0).abs() < 1e-7);
        assert!((sol.hero_strategy[0] - 1.0).abs() < 1e-7);
        assert!((sol.villain_strategy[1] - 1.0).abs() < 1e-7);
    }

    #[test]
    fn sparse_csr_pdhg_matches_dense_pdhg_within_machine_precision() {
        // 3x3 sparse game with zero entries
        let dense = [0.0, 2.0, 0.0, -1.0, 0.0, 1.5, 0.5, -2.0, 0.0];
        let row_ptr = [0, 1, 3, 5];
        let col_idx = [1, 0, 2, 0, 1];
        let values = [2.0, -1.0, 1.5, 0.5, -2.0];

        let dense_sol = solve_matrix_game_pdhg_core(&dense, 3, 3, 1500, 1e-7, 1.0).unwrap();
        let sparse_sol =
            solve_sparse_game_pdhg_core(&row_ptr, &col_idx, &values, 3, 3, 1500, 1e-7, 1.0)
                .unwrap();

        assert!((dense_sol.game_value - sparse_sol.game_value).abs() < 1e-12);
        assert!((dense_sol.duality_gap - sparse_sol.duality_gap).abs() < 1e-12);
        assert_eq!(dense_sol.iterations_run, sparse_sol.iterations_run);
        for (a, b) in dense_sol
            .hero_strategy
            .iter()
            .zip(sparse_sol.hero_strategy.iter())
        {
            assert!((a - b).abs() < 1e-12);
        }
        for (a, b) in dense_sol
            .villain_strategy
            .iter()
            .zip(sparse_sol.villain_strategy.iter())
        {
            assert!((a - b).abs() < 1e-12);
        }
    }

    #[test]
    fn rejects_invalid_dense_and_sparse_inputs() {
        assert_eq!(
            solve_matrix_game_ogda_core(&[f64::NAN, 0.0, 0.0, 1.0], 2, 2, 100, 1e-6, 0.45),
            Err("payoffs must contain only finite numbers")
        );
        assert_eq!(
            solve_matrix_game_pdhg_core(&[1.0, 2.0], 2, 2, 100, 1e-6, 1.0),
            Err("payoffs length must equal rows * cols")
        );
        assert_eq!(
            solve_sparse_game_pdhg_core(&[0, 1], &[0], &[1.0], 2, 2, 100, 1e-6, 1.0),
            Err("row_ptr length must equal rows + 1")
        );
        assert_eq!(
            solve_sparse_game_pdhg_core(&[0, 1, 1], &[5], &[1.0], 2, 2, 100, 1e-6, 1.0),
            Err("col_idx out of bounds")
        );
    }
}
