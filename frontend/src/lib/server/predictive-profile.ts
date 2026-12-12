import 'server-only';

import { buildNexusServerUrl } from '@/lib/api-contract';

/**
 * IDENTITY: Perfil preditivo global do operador — fonte única de leitura
 * PATH: src/lib/server/predictive-profile.ts
 * ROLE: Busca `/predictive-profile` no Nexus e normaliza o mapa de vieses
 * (ASCII do backend → rótulos UTF-8 da UI). Consumido pela rota
 * `/api/v1/predictive` (contrato por sessão) e pelo SSR do dashboard
 * (top vazamento do operador) — antes eram dois parsers divergentes.
 * Falha fechado: qualquer erro vira `null`, nunca perfil inventado.
 */

const ASCII_PARA_UTF8: Record<string, string> = {
  'Aversao ao Risco': 'Aversão ao Risco',
  'Excesso de Agressao': 'Excesso de Agressão',
};

const CHAVES_BLOQUEADAS = new Set(['__proto__', 'constructor', 'prototype']);

export function normalizarPerfilPreditivo(raw: unknown): Record<string, number> | null {
  if (!raw || typeof raw !== 'object') return null;
  const out: Record<string, number> = {};
  for (const [chave, valor] of Object.entries(raw as Record<string, unknown>)) {
    if (CHAVES_BLOQUEADAS.has(chave)) continue;
    if (typeof valor !== 'number' || !Number.isFinite(valor)) continue;
    out[ASCII_PARA_UTF8[chave] ?? chave] = valor;
  }
  return Object.keys(out).length > 0 ? out : null;
}

export async function buscarPerfilPreditivoDoOperador(
  requestId: string,
  timeoutMs = 6_000,
): Promise<Record<string, number> | null> {
  try {
    const headers: Record<string, string> = { 'X-Request-Id': requestId };
    const credencial = process.env['API_SECRET_TOKEN'];
    if (credencial) headers['Authorization'] = `Bearer ${credencial}`;
    const res = await fetch(buildNexusServerUrl('/predictive-profile'), {
      signal: AbortSignal.timeout(timeoutMs),
      cache: 'no-store',
      headers,
    });
    if (!res.ok) return null;
    const data: unknown = await res.json().catch(() => null);
    const bruto = (data as { profile?: unknown } | null)?.profile;
    return normalizarPerfilPreditivo(bruto);
  } catch {
    return null;
  }
}
