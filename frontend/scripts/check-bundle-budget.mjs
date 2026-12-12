/**
 * Budget de bundle por rota dourada (O6 Goldfish).
 *
 * Uso: `npm run build && npm run check:bundle` (qualquer bundler).
 * Fonte: tags <script src> do HTML pré-renderizado de cada rota dourada em
 * `.next/server/app/**` — o manifesto do Next 16 não mapeia rota→chunks em
 * nenhum dos dois bundlers (medido na O6), o HTML é a verdade do que o
 * navegador baixa. `--write` (re)gera `bundle-budget.json` com medido × 1,10.
 */
import { existsSync, readFileSync, readdirSync, statSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const frontendRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const serverAppDir = path.join(frontendRoot, '.next', 'server', 'app');
const budgetPath = path.join(frontendRoot, 'bundle-budget.json');
const GOLDEN_ROUTES = {
  '/': 'editorial',
  '/biblioteca': 'editorial',
  '/biblioteca/paradoxo-valuation': 'editorial',
  '/simulador': 'lab',
  '/login': 'auth',
};
const MARGIN = 1.1;

function htmlPathForRoute(route) {
  return path.join(serverAppDir, route === '/' ? 'index.html' : `${route.slice(1)}.html`);
}

function routeBytes(route) {
  const htmlPath = htmlPathForRoute(route);
  if (!existsSync(htmlPath)) return null;
  const html = readFileSync(htmlPath, 'utf8');
  const srcs = new Set([...html.matchAll(/<script[^>]+src="([^"]+\.js)"/g)].map((m) => m[1]));
  let total = 0;
  for (const src of srcs) {
    const rel = src.replace(/^\/_next\//, '');
    const full = path.join(frontendRoot, '.next', rel);
    if (existsSync(full)) total += statSync(full).size;
  }
  return total;
}

function totalStaticJs() {
  const staticDir = path.join(frontendRoot, '.next', 'static');
  let total = 0;
  const walk = (dir) => {
    for (const e of readdirSync(dir, { withFileTypes: true })) {
      const full = path.join(dir, e.name);
      if (e.isDirectory()) walk(full);
      else if (e.isFile() && e.name.endsWith('.js')) total += statSync(full).size;
    }
  };
  if (existsSync(staticDir)) walk(staticDir);
  return total;
}

const measured = {};
for (const route of Object.keys(GOLDEN_ROUTES)) {
  const bytes = routeBytes(route);
  if (bytes === null) {
    console.error(`HTML pré-renderizado ausente para ${route} — rode: npm run build`);
    process.exit(1);
  }
  measured[route] = bytes;
}
const measuredTotal = totalStaticJs();
const kb = (n) => `${(n / 1024).toFixed(1)} KB`;

if (process.argv.includes('--write')) {
  const budget = {
    generatedAt: new Date().toISOString(),
    margin: MARGIN,
    unit: 'bytes of JS referenced by prerendered HTML script tags per golden route',
    routes: Object.fromEntries(
      Object.entries(measured).map(([route, bytes]) => [
        route,
        { group: GOLDEN_ROUTES[route], measuredBytes: bytes, maxBytes: Math.ceil((bytes * MARGIN) / 1024) * 1024 },
      ]),
    ),
    totalStaticJsMaxBytes: Math.ceil((measuredTotal * MARGIN) / 1024) * 1024,
  };
  writeFileSync(budgetPath, `${JSON.stringify(budget, null, 2)}\n`);
  console.log(`Budget escrito em bundle-budget.json (medido × ${MARGIN}):`);
  for (const [route, bytes] of Object.entries(measured)) console.log(`  ${route}: ${kb(bytes)}`);
  console.log(`  total JS estático: ${kb(measuredTotal)}`);
  process.exit(0);
}

if (!existsSync(budgetPath)) {
  console.error('bundle-budget.json ausente — gere com: node scripts/check-bundle-budget.mjs --write');
  process.exit(1);
}
const budget = JSON.parse(readFileSync(budgetPath, 'utf8'));
const errors = [];
console.log('Bundle budget (JS por HTML pré-renderizado):');
for (const [route, entry] of Object.entries(budget.routes)) {
  const bytes = measured[route] ?? 0;
  const ok = bytes <= entry.maxBytes;
  console.log(`  ${ok ? '✓' : '✗'} ${route} [${entry.group}]: ${kb(bytes)} / ${kb(entry.maxBytes)}`);
  if (!ok) errors.push(`${route}: ${kb(bytes)} > budget ${kb(entry.maxBytes)}`);
}
const totalOk = measuredTotal <= budget.totalStaticJsMaxBytes;
console.log(`  ${totalOk ? '✓' : '✗'} total JS estático: ${kb(measuredTotal)} / ${kb(budget.totalStaticJsMaxBytes)}`);
if (!totalOk) errors.push(`total JS: ${kb(measuredTotal)} > budget ${kb(budget.totalStaticJsMaxBytes)}`);

if (errors.length) {
  console.error(`\n✗ Budget estourado (${errors.length}):`);
  for (const e of errors) console.error(`  - ${e}`);
  process.exit(1);
}
console.log('✓ Budget OK');
