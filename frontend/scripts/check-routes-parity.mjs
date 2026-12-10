/**
 * Paridade de rotas (O1 Goldfish, 2026-12-07).
 *
 * Verdade executável: filesystem de frontend/src/app/** + campo `next` do
 * package.json + redirects de frontend/next.config.js. Este script reprova
 * qualquer divergência contra Site/ROUTES.md — rode com `npm run check:routes`.
 */
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const frontendRoot = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const appDir = path.join(frontendRoot, 'src', 'app');
const routesDoc = readFileSync(path.join(frontendRoot, '..', 'ROUTES.md'), 'utf8');
const pkg = JSON.parse(readFileSync(path.join(frontendRoot, 'package.json'), 'utf8'));
const nextConfig = readFileSync(path.join(frontendRoot, 'next.config.js'), 'utf8');

function walk(dir) {
  const out = [];
  for (const entry of readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) out.push(...walk(full));
    else out.push(full);
  }
  return out;
}

function toPathname(file, suffix) {
  const rel = path.relative(appDir, file).split(path.sep).join('/');
  const noSuffix = rel.slice(0, -suffix.length);
  const segments = noSuffix.split('/').filter((s) => s && !s.startsWith('('));
  return '/' + segments.join('/');
}

const files = walk(appDir);
const pages = files
  .filter((f) => f.endsWith(`${path.sep}page.tsx`) || f.endsWith('/page.tsx'))
  .map((f) => toPathname(f, '/page.tsx'))
  .sort();
const apis = files
  .filter((f) => /(^|\/)route\.tsx?$/.test(f.split(path.sep).join('/')))
  .map((f) => toPathname(f, f.endsWith('.tsx') ? '/route.tsx' : '/route.ts'))
  .sort();

const errors = [];

// Match por token exato (fronteira de whitespace/backtick): `includes`
// aceitava '/templo' documentado só via '/templo/analytics' — fantasma
// passava. Token exato fecha essa classe (auditoria de routing 2026-12-09).
const escapeRegExp = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, String.raw`\$&`);
const documentada = (rota) => new RegExp(`(^|[\\s\`])${escapeRegExp(rota)}(?=$|[\\s\`])`, 'm').test(routesDoc);

for (const p of pages) {
  if (p !== '/' && !documentada(p)) errors.push(`rota não documentada: ${p}`);
}
for (const a of apis) {
  if (!documentada(a)) errors.push(`API não documentada: ${a}`);
}

// Reverso anti-fantasma: toda rota listada nos blocos ```text das seções de
// páginas/APIs do ROUTES.md precisa existir no filesystem (documentar rota
// morta reprova tanto quanto omitir uma viva).
function secao(heading) {
  const i = routesDoc.indexOf(heading);
  if (i < 0) return '';
  const rest = routesDoc.slice(i + heading.length);
  const next = rest.search(/\n## /);
  return next < 0 ? rest : rest.slice(0, next);
}

function tokensDeBloco(texto) {
  return [...texto.matchAll(/```text\r?\n([\s\S]*?)```/g)].flatMap((m) =>
    m[1]
      .split('\n')
      .map((l) => l.trim().split(/\s+/)[0])
      .filter((t) => t?.startsWith('/')),
  );
}

for (const p of new Set(tokensDeBloco(secao('## Rotas de página')))) {
  if (!pages.includes(p)) errors.push(`rota documentada sem page.tsx: ${p}`);
}
for (const a of new Set(tokensDeBloco(secao('## Rotas de API')))) {
  if (!apis.includes(a)) errors.push(`API documentada sem handler: ${a}`);
}

// Contagens declaradas nos títulos das seções conferem com o filesystem.
const contagemDeclarada = (heading) => {
  const m = new RegExp(String.raw`## ${escapeRegExp(heading)} \((\d+)\)`).exec(routesDoc);
  return m ? Number(m[1]) : null;
};
if (contagemDeclarada('Rotas de página') !== pages.length) {
  errors.push(`contagem declarada de páginas diverge do filesystem (${pages.length})`);
}
if (contagemDeclarada('Rotas de API') !== apis.length) {
  errors.push(`contagem declarada de APIs diverge do filesystem (${apis.length})`);
}

const nextVersion = pkg.dependencies?.next;
if (!nextVersion || !routesDoc.includes(nextVersion)) {
  errors.push(`versão do Next (${nextVersion}) não confere em ROUTES.md`);
}

const redirectsBlock = nextConfig.slice(nextConfig.indexOf('async redirects()'), nextConfig.indexOf('async headers()'));
const redirectSources = [...redirectsBlock.matchAll(/source:\s*'([^']+)'/g)].map((m) => m[1]);
const redirectDest = [...redirectsBlock.matchAll(/destination:\s*'([^']+)'/g)].map((m) => m[1]);
for (const s of redirectSources) {
  if (!documentada(s)) errors.push(`redirect não espelhado em ROUTES.md: ${s}`);
}
for (const d of redirectDest) {
  if (!documentada(d)) errors.push(`destino de redirect não espelhado: ${d}`);
}

// Política do espelho atual: todos os redirects são permanentes (a tabela
// do ROUTES.md declara a coluna para os 13). Divergência exige atualizar
// script + tabela juntos — nunca um dos dois sozinho.
const permanentes = [...redirectsBlock.matchAll(/permanent:\s*true/g)].length;
if (permanentes !== redirectSources.length) {
  errors.push(`redirects não-permanentes detectados (${permanentes}/${redirectSources.length} permanentes)`);
}

// Catálogo editorial SSOT (O3): slugs do catálogo == ROUTES.LIBRARY == diretórios físicos.
const catalog = readFileSync(path.join(frontendRoot, 'src/lib/editorial-catalog.ts'), 'utf8');
const catalogSlugs = [...catalog.matchAll(/slug:\s*'([^']+)'/g)].map((m) => m[1]);
const nonPhysicalMatch = /NON_PHYSICAL_ARTICLE_SLUGS = \[([\s\S]*?)\]/.exec(catalog);
const nonPhysicalBlock = nonPhysicalMatch?.[1] ?? '';
const nonPhysicalSlugs = new Set([...nonPhysicalBlock.matchAll(/'([^']+)'/g)].map((m) => m[1]));
const routesTs = readFileSync(path.join(frontendRoot, 'src/constants/routes.ts'), 'utf8');
const libraryBlock = routesTs.slice(routesTs.indexOf('LIBRARY:'));
const routeSlugs = [...libraryBlock.matchAll(/articlePath\('([^']+)'\)/g)].map((m) => m[1]);
const bibDir = path.join(appDir, '(public)', 'biblioteca');
const physicalDirs = readdirSync(bibDir, { withFileTypes: true })
  .filter(
    (e) =>
      e.isDirectory() &&
      !e.name.startsWith('(') &&
      !e.name.startsWith('[') &&
      e.name !== 'enciclopedia' &&
      existsSync(path.join(bibDir, e.name, 'page.tsx')),
  )
  .map((e) => e.name)
  .sort((a, b) => a.localeCompare(b));
const sameSet = (a, b) =>
  [...a].sort((x, y) => x.localeCompare(y)).join('\n') === [...b].sort((x, y) => x.localeCompare(y)).join('\n');
if (new Set(catalogSlugs).size !== catalogSlugs.length) errors.push('catálogo editorial com slug duplicado');
if (!sameSet(catalogSlugs, routeSlugs)) errors.push('catálogo editorial diverge de ROUTES.LIBRARY');
if (
  !sameSet(
    catalogSlugs.filter((s) => !nonPhysicalSlugs.has(s)),
    physicalDirs,
  )
) {
  errors.push(`catálogo físico diverge dos diretórios em biblioteca/: ${physicalDirs.join(', ')}`);
}

if (errors.length) {
  console.error(`✗ Paridade de rotas FALHOU (${errors.length}):`);
  for (const e of errors) console.error(`  - ${e}`);
  process.exit(1);
}

console.log(
  `✓ Paridade OK: ${pages.length} páginas + ${apis.length} APIs + ${redirectSources.length} redirects + catálogo ${catalogSlugs.length} artigos (${physicalDirs.length} físicos) + Next ${nextVersion}`,
);
