/** @format */

import prisma from '@/lib/prisma';
import { NextResponse } from 'next/server';
import fs from 'node:fs';
import path from 'node:path';
import { ZodError } from 'zod';
import { enforcePureAscii } from '@/lib/text-utils';
import { auth } from '@/auth';
import { TelemetryPayloadSchema, PerspectiveMetricSchema } from '@/lib/schemas';
import { CorpoExcedeLimiteError, lerCorpoComLimite } from '@/lib/server/limited-body';
import { resolveTelemetryIdentity } from '@/lib/server/telemetry-identity';

const MAX_TELEMETRY_BODY_BYTES = 131_072;
const MAX_TELEMETRY_BATCH_SIZE = 100;

// SOTA v8.0: Caminho absoluto resiliente para o buffer de telemetria compartilhado com o motor Python
function resolveSharedTelemetryPath(): string {
	const cwd = process.cwd();
	const siteRoot = path.basename(cwd).toLowerCase() === 'frontend' ? path.resolve(cwd, '..') : cwd;
	return path.resolve(siteRoot, '.claude', 'logs', 'wasm_telemetry_dump.jsonl');
}
const SHARED_TELEMETRY_PATH = resolveSharedTelemetryPath();

function logToOrchestrator(payload: Record<string, unknown>) {
	try {
		const rawLog =
			JSON.stringify({
				...payload,
				_source: 'frontend-nextjs',
				_timestamp: new Date().toISOString(),
			}) + '\n';

		// SOTA: Purificação ASCII obrigatória antes de gravar no log compartilhado
		const logEntry = enforcePureAscii(rawLog);
		const parentDir = path.dirname(SHARED_TELEMETRY_PATH);

		void fs.promises
			.mkdir(parentDir, { recursive: true })
			.then(() => fs.promises.appendFile(SHARED_TELEMETRY_PATH, logEntry, { encoding: 'ascii' }))
			.catch((err) => {
				console.warn('[TELEMETRY-BRIDGE] Falha ao encaminhar log para Orquestrador:', err);
			});
	} catch (err) {
		console.warn('[TELEMETRY-BRIDGE] Falha ao serializar log para Orquestrador:', err);
	}
}

function buildTelemetryEventData(parsed: ReturnType<typeof TelemetryPayloadSchema.parse>, userId: string) {
	return {
		userId,
		category: parsed.category,
		componentName: parsed.componentName || parsed.type || 'unknown',
		scenarioContext: parsed.scenarioContext ? JSON.stringify(parsed.scenarioContext) : null,
		userAction: parsed.userAction ?? null,
		optimalAction: parsed.optimalAction ?? null,
		evLoss: parsed.evLoss ?? parsed.ev_loss ?? 0,
		isCorrect: parsed.isCorrect ?? parsed.is_correct ?? true,
		latency: parsed.latency ?? parsed.time_ms ?? 0,
		metadata: parsed.metadata ? JSON.stringify(parsed.metadata) : null,
	};
}

async function handleTelemetryBatch(sessionUserId: string | undefined, batch: unknown[]) {
	const recordIds: string[] = [];
	for (const item of batch) {
		const parsed = TelemetryPayloadSchema.parse(item);
		const identity = resolveTelemetryIdentity(sessionUserId, parsed.user_id);
		if (!identity.ok) continue;

		const record = await prisma.telemetryEvent.create({ // NOSONAR
			data: buildTelemetryEventData(parsed, identity.userId),
		});
		logToOrchestrator({ type: 'TelemetryEvent', ...parsed });
		recordIds.push(record.id);
	}

	return NextResponse.json({
		status: 'SUCCESS',
		type: 'TelemetryBatch',
		count: recordIds.length,
		ids: recordIds,
	});
}

async function handleSingleTelemetryEvent(sessionUserId: string | undefined, rawPayload: unknown) {
	const parsed = TelemetryPayloadSchema.parse(rawPayload);
	const identity = resolveTelemetryIdentity(sessionUserId, parsed.user_id);
	if (!identity.ok) {
		return NextResponse.json({ error: identity.error }, { status: identity.status });
	}

	const record = await prisma.telemetryEvent.create({
		data: buildTelemetryEventData(parsed, identity.userId),
	});

	logToOrchestrator({ type: 'TelemetryEvent', ...parsed });

	return NextResponse.json({
		status: 'SUCCESS',
		id: record.id,
		type: 'TelemetryEvent',
		recordId: record.id,
	});
}

async function handlePerspectiveMetric(rawPayload: unknown) {
	const parsed = PerspectiveMetricSchema.parse(rawPayload);

	const record = await prisma.vitoiPerspectiveMetric.create({
		data: {
			scenarioId: parsed.scenarioId,
			...parsed.baseState,
			...parsed.dynamicModifiers,
			...parsed.structuralLiabilities,
			...parsed.edgeRelative,
			...parsed.insolvency,
		},
	});

	logToOrchestrator({ type: 'PerspectiveMetric', ...parsed });

	return NextResponse.json({
		status: 'SUCCESS',
		id: record.id,
		type: 'PerspectiveMetric',
	});
}

function handleTelemetryError(error: unknown) {
	console.error('[VITOI TELEMETRY] Erro Catastrófico de Injeção:', error);

	if (error instanceof ZodError) {
		return NextResponse.json(
			{ error: 'Validação de Payload Falhou', details: error.issues },
			{ status: 400 },
		);
	}

	// A mensagem de erro do Prisma descreve consulta e schema (BK-15): fica no log acima.
	return NextResponse.json({ error: 'Falha interna ao registrar telemetria.' }, { status: 500 });
}

export async function POST(req: Request) {
	try {
		// SEC-008: Proteção contra poluição de BD (Telemetria Autenticada SOTA)
		const session = await auth();
		if (!session) {
			return NextResponse.json(
				{ error: 'Acesso Negado: Criptografia SOTA exigida.' },
				{ status: 401 },
			);
		}

		let rawBody: string;
		try {
			rawBody = await lerCorpoComLimite(req, MAX_TELEMETRY_BODY_BYTES);
		} catch (err) {
			if (err instanceof CorpoExcedeLimiteError) {
				return NextResponse.json({ error: 'Payload de telemetria excede 128 KB.' }, { status: 413 });
			}
			return NextResponse.json({ error: 'Falha ao ler payload de telemetria.' }, { status: 400 });
		}

		let rawPayload: unknown;
		try {
			rawPayload = JSON.parse(rawBody);
		} catch {
			return NextResponse.json({ error: 'JSON inválido no payload de telemetria.' }, { status: 400 });
		}
		if (typeof rawPayload !== 'object' || rawPayload === null || Array.isArray(rawPayload)) {
			return NextResponse.json({ error: 'Payload de telemetria deve ser um objeto JSON.' }, { status: 400 });
		}

		// Roteamento Híbrido Fricção Zero: Distingue TelemetryBatch, TelemetryEvent de PerspectiveMetric
		if ('batch' in rawPayload && Array.isArray(rawPayload.batch)) {
			if (rawPayload.batch.length > MAX_TELEMETRY_BATCH_SIZE) {
				return NextResponse.json(
					{ error: `Batch de telemetria excede o limite de ${MAX_TELEMETRY_BATCH_SIZE} itens.` },
					{ status: 400 },
				);
			}
			return await handleTelemetryBatch(session.user?.id, rawPayload.batch);
		}
		if ('category' in rawPayload) {
			return await handleSingleTelemetryEvent(session.user?.id, rawPayload);
		}
		return await handlePerspectiveMetric(rawPayload);
	} catch (error: unknown) {
		return handleTelemetryError(error);
	}
}
