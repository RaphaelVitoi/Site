import { NextResponse } from 'next/server';
import { z } from 'zod';
import { calculateScalarPosteriorWin } from '@/lib/bayesianRangeEngine';

/**
 * IDENTITY: SOTA Bayesian Range Inference API
 * PATH: src/app/api/sota/bayesian-range/route.ts
 * ROLE: Processa atualização Bayesiana P(Win | Action) em tempo real.
 *
 * ESCOPO (declarado): computação pública sem estado e sem segredo — tier
 * público do namespace /api/sota/*, reservado a cálculo puro sobre os
 * parâmetros do corpo (ver ROUTES.md). A matemática vive em
 * `lib/bayesianRangeEngine.calculateScalarPosteriorWin` (fonte TS única);
 * aqui só entram validação de tipos/finitude e o envelope HTTP.
 */

// zod v4: número finito é o default de `z.number()` (params removidos).
const numeroFinito = () => z.number();

const BayesianRangeBodySchema = z
  .object({
    prior_equity: numeroFinito().optional(),
    action_strength: numeroFinito().optional(),
    range_density: numeroFinito().optional(),
    pot_odd_pressure: numeroFinito().optional(),
  })
  .loose();

function mensagemDeErro(error: unknown, isValidation: boolean): string {
  if (isValidation) {
    return 'Parâmetros devem ser números finitos (prior_equity, action_strength, range_density, pot_odd_pressure).';
  }
  return error instanceof Error ? error.message : 'Unknown Bayesian error';
}

export async function POST(req: Request) {
  try {
    const raw: unknown = await req.json().catch(() => ({}));
    const body = BayesianRangeBodySchema.parse(raw ?? {});
    const result = calculateScalarPosteriorWin({
      priorEquity: body.prior_equity ?? 0.5,
      actionStrength: body.action_strength ?? 0.5,
      rangeDensity: body.range_density ?? 0.5,
      potOddPressure: body.pot_odd_pressure ?? 0.3,
    });

    return NextResponse.json({
      success: true,
      prior_equity: result.priorEquity,
      action_strength: result.actionStrength,
      range_density: result.rangeDensity,
      pot_odd_pressure: result.potOddPressure,
      posterior_win_prob: Number(result.posteriorWinProb.toFixed(4)),
      p_action_given_win: Number(result.pActionGivenWin.toFixed(4)),
      p_action_given_loss: Number(result.pActionGivenLoss.toFixed(4)),
      timestamp: new Date().toISOString(),
    });
  } catch (error) {
    const isValidation = error instanceof z.ZodError;
    return NextResponse.json(
      {
        success: false,
        error: mensagemDeErro(error, isValidation),
        posterior_win_prob: 0.5,
      },
      { status: isValidation ? 400 : 500 },
    );
  }
}
