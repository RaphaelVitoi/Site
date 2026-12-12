import { NextResponse } from 'next/server';
import { auth } from '@/auth';
import prisma from '@/lib/prisma';
import { buscarPerfilPreditivoDoOperador } from '@/lib/server/predictive-profile';
import { logger } from '@/lib/logger';
import { isOperatorEmail } from '@/lib/server/operator';
import { resolverCorrelationId } from '@/lib/server/visitor-id';

/**
 * IDENTITY: Perfil preditivo e telemetria de quem pergunta
 * PATH: src/app/api/v1/predictive/route.ts
 *
 * FE-03 (auditoria 2026-09-17). Esta rota devolvia a qualquer visitante um perfil de vieses FIXO
 * (`'Aversão ao Risco': 0.85`, …) — ou esse mesmo fixo levemente modulado pela taxa de erro — e a
 * interface o exibia como diagnóstico pessoal. O backend também só tem um perfil GLOBAL
 * (`predictive_profile.json`), treinado com os dados do operador.
 *
 * Contrato agora:
 * - `profile` só existe quando corresponde a quem pergunta: o modelo global, para o operador.
 *   Para qualquer outra conta é `null` — não há modelo individual, e inventar um não é fallback.
 * - `telemetry` são as decisões gravadas pela própria sessão. Sem sessão, lista vazia.
 * - `source` diz de onde veio cada coisa, para a interface declarar o que é medição.
 */

export type PredictiveSource = 'nexus-operador' | 'sem-modelo-individual' | 'sem-sessao' | 'indisponivel';

export async function GET(request?: Request) {
  const requestId = resolverCorrelationId(request);
  const responseHeaders = { 'Cache-Control': 'no-store', 'X-Request-Id': requestId };
  const session = await auth();
  const userId = session?.user?.id;
  if (!userId) {
    return NextResponse.json(
      { profile: null, telemetry: [], source: 'sem-sessao' satisfies PredictiveSource },
      { headers: responseHeaders },
    );
  }

  try {
    const events = await prisma.telemetryEvent.findMany({
      where: { userId },
      orderBy: { createdAt: 'desc' },
      take: 50,
    });
    const telemetry = events.map((e: { evLoss: number | null; isCorrect: boolean; createdAt: Date }) => ({
      evLoss: e.evLoss ?? 0,
      isCorrect: e.isCorrect,
      createdAt: e.createdAt,
    }));

    if (isOperatorEmail(session.user?.email)) {
      const profile = await buscarPerfilPreditivoDoOperador(requestId, 1_200);
      return NextResponse.json(
        {
          profile,
          telemetry,
          source: (profile ? 'nexus-operador' : 'indisponivel') satisfies PredictiveSource,
        },
        { headers: responseHeaders },
      );
    }

    return NextResponse.json(
      { profile: null, telemetry, source: 'sem-modelo-individual' satisfies PredictiveSource },
      { headers: responseHeaders },
    );
  } catch (error) {
    logger.error('API:Predictive', 'Falha ao consultar telemetria', { error });
    return NextResponse.json(
      { profile: null, telemetry: [], source: 'indisponivel' satisfies PredictiveSource },
      { headers: responseHeaders },
    );
  }
}
