/**
 * @jest-environment node
 */
import { POST } from './route';

function pedido(body: unknown) {
  return new Request('http://localhost:3000/api/sota/bayesian-range', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(body),
  });
}

describe('POST /api/sota/bayesian-range — computação pública declarada', () => {
  it('payload válido devolve posterior pela fórmula bayesiana escalar única', async () => {
    const res = await POST(
      pedido({ prior_equity: 0.5, action_strength: 0.6, range_density: 0.5, pot_odd_pressure: 0.3 }),
    );
    expect(res.status).toBe(200);
    const data = await res.json();
    // p_action|win = 1-(1-0.6)*(1-0.5*0.5)=0.7 ; p_action|loss = 0.6*0.7=0.42
    // posterior = 0.35/(0.35+0.21)=0.625
    expect(data.posterior_win_prob).toBe(0.625);
    expect(data.p_action_given_win).toBeCloseTo(0.7, 10);
  });

  it('campos ausentes mantêm os defaults históricos', async () => {
    const res = await POST(pedido({}));
    expect(res.status).toBe(200);
    const data = await res.json();
    expect(data.prior_equity).toBe(0.5);
  });

  it('tipo inválido (string onde exige número) → 400, sem envenenar com NaN', async () => {
    const res = await POST(pedido({ prior_equity: 'alto' }));
    expect(res.status).toBe(400);
    const data = await res.json();
    expect(data.success).toBe(false);
    expect(data.error).toBeTruthy();
  });

  it('valores finitos fora da faixa são clampados como antes (contrato do consumidor)', async () => {
    const res = await POST(pedido({ prior_equity: 5, action_strength: -2 }));
    expect(res.status).toBe(200);
    const data = await res.json();
    expect(data.prior_equity).toBe(0.99);
    expect(data.action_strength).toBe(0.01);
  });
});
