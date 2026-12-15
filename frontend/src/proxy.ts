import { NextResponse } from 'next/server';
import { getToken } from 'next-auth/jwt';
import type { NextRequest } from 'next/server';
import { resolveAuthSecret } from '@/lib/server/auth-secret';
import { isOperatorEmail } from '@/lib/server/operator';
import { ROUTES } from '@/constants/routes';
import { EDITORIAL_ARTICLES } from '@/lib/editorial-catalog';

const PHYSICAL_BIBLIOTECA_PATHS = new Set(
  EDITORIAL_ARTICLES.filter((a) => a.physical).map((a) => `/biblioteca/${a.slug}`),
);
const PHYSICAL_AULA_PATHS = new Set(Object.values(ROUTES.AULAS));

/**
 * Rotas renderizadas por requisição (ƒ no build) são as únicas que podem usar
 * nonce: as pré-renderizadas (○) têm o HTML assado no build, sem nonce possível.
 */
function isDynamicRoute(pathname: string): boolean {
  if (pathname === '/dashboard') return true;
  if (pathname.startsWith('/biblioteca/enciclopedia')) return false;
  if (pathname.startsWith('/biblioteca/')) {
    const slug = pathname.slice('/biblioteca/'.length);
    return slug.length > 0 && !slug.includes('/') && !PHYSICAL_BIBLIOTECA_PATHS.has(pathname);
  }
  if (pathname.startsWith('/aulas/')) {
    const slug = pathname.slice('/aulas/'.length);
    return slug.length > 0 && !slug.includes('/') && !PHYSICAL_AULA_PATHS.has(pathname);
  }
  return false;
}

/**
 * Até 2026-09-17 este proxy também chamava `updateSession` do Supabase, que faz `getUser()` de rede
 * em toda requisição protegida. A autenticação do app é NextAuth e nenhuma parte consome sessão
 * Supabase: era latência sem consumidor (FE-16).
 */
export async function proxy(req: NextRequest) {
  // O6 Goldfish: CSP única emitida aqui (next.config não emite mais CSP), híbrida
  // por tipo de rota — nonce só onde há renderização por requisição (medido).
  const { pathname } = req.nextUrl;
  const nonce = btoa(crypto.randomUUID());
  const devEval = process.env.NODE_ENV === 'development' ? " 'unsafe-eval'" : '';
  const scriptSrc = isDynamicRoute(pathname)
    ? `script-src 'self' 'nonce-${nonce}' 'strict-dynamic' 'wasm-unsafe-eval' blob:${devEval}`
    : `script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' blob:${devEval}`;
  const csp = [
    "default-src 'self'",
    scriptSrc,
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
    "font-src 'self' https://fonts.gstatic.com data:",
    "img-src 'self' data: blob: https://lh3.googleusercontent.com https://cdn.discordapp.com",
    process.env.NODE_ENV === 'production'
      ? "connect-src 'self'"
      : "connect-src 'self' http://localhost:* http://127.0.0.1:* ws://localhost:* ws://127.0.0.1:*",
    "worker-src 'self' blob:",
    "frame-src 'self' blob: data: chrome-extension:",
    "object-src 'none'",
    "base-uri 'self'",
    "form-action 'self'",
    "frame-ancestors 'self'",
  ].join('; ');
  const requestHeaders = new Headers(req.headers);
  requestHeaders.set('x-nonce', nonce);

  // SOTA: Extrai o JWT nativamente na Edge Network (Sem latência de banco)
  const token = await getToken({ req, secret: resolveAuthSecret() });

  const isOperatorRoute =
    pathname.startsWith('/dashboard') ||
    pathname.startsWith('/templo') ||
    pathname.startsWith('/api/vitoi') ||
    pathname.startsWith('/api/sota/key-pools') ||
    pathname.startsWith('/api/sota/nexus-mesh') ||
    pathname.startsWith('/api/sota/chrysalis') ||
    pathname.startsWith('/api/sota/laya') ||
    pathname.startsWith('/api/sota/s1');

  if (isOperatorRoute && !token) {
    // API responde com status, não com redirect: um `fetch` não segue para a página de login.
    if (pathname.startsWith('/api/')) {
      return NextResponse.json({ error: 'Sessão exigida.' }, { status: 401, headers: { 'Cache-Control': 'no-store' } });
    }
    const url = req.nextUrl.clone();
    url.pathname = '/login';
    url.search = '';
    url.searchParams.set('callbackUrl', pathname);
    return NextResponse.redirect(url);
  }

  // Sessão prova quem a pessoa é, não o que ela pode ver. A área do operador exige a identidade
  // declarada em NEXUS_OPERATOR_EMAILS, e lista vazia não libera ninguém (FE-04).
  if (isOperatorRoute && !isOperatorEmail(token?.email)) {
    if (pathname.startsWith('/api/')) {
      return NextResponse.json(
        { error: 'Área restrita ao operador.' },
        { status: 403, headers: { 'Cache-Control': 'no-store' } },
      );
    }
    const url = req.nextUrl.clone();
    url.pathname = '/login';
    url.search = '';
    url.searchParams.set('motivo', 'restrito');
    return NextResponse.redirect(url);
  }

  const response = NextResponse.next({ request: { headers: requestHeaders } });
  response.headers.set('Content-Security-Policy', csp);
  if (pathname === '/dashboard/files' || pathname === '/api/vitoi/files/view') {
    // O visualizador nativo do Chromium usa uma extensao interna chrome-extension://.
    // COEP require-corp bloqueia esse frame; CSP, SAMEORIGIN e autenticacao permanecem ativos.
    response.headers.set('Cross-Origin-Embedder-Policy', 'unsafe-none');
  }
  return response;
}

export const config = {
  matcher: [
    // Páginas (nonce/CSP O6) — APIs e estáticos fora; padrões de operador abaixo seguem ativos.
    '/((?!_next/static|_next/image|favicon.ico).*)',
    '/dashboard/:path*',
    '/templo/:path*',
    '/api/vitoi/:path*',
    '/api/sota/key-pools/:path*',
    '/api/sota/nexus-mesh/:path*',
    '/api/sota/chrysalis/:path*',
    '/api/sota/laya/:path*',
    '/api/sota/s1/:path*',
  ],
};
