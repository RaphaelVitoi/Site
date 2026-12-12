import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests/accessibility',
  fullyParallel: true,
  forbidOnly: !!process.env['CI'],
  retries: 0,
  workers: 2,
  reporter: [['list']],
  timeout: 90000,
  expect: { timeout: 10000 },
  use: {
    baseURL: 'http://127.0.0.1:3100',
    browserName: 'chromium',
    deviceScaleFactor: 1,
    reducedMotion: 'reduce',
    // O6: a injeção do axe-core (addScriptTag inline) é bloqueada pela CSP com nonce do app.
    bypassCSP: true,
    trace: 'retain-on-failure',
  },
  projects: [
    {
      name: 'desktop-chromium',
      use: { viewport: { width: 1440, height: 900 } },
    },
    {
      name: 'mobile-chromium',
      use: {
        viewport: { width: 390, height: 844 },
        isMobile: true,
        hasTouch: true,
      },
    },
  ],
  webServer: {
    command: 'npm run start -- -H 127.0.0.1 -p 3100',
    url: 'http://127.0.0.1:3100/',
    reuseExistingServer: false,
    timeout: 120000,
    env: {
      // resolveAuthSecret() lanca erro em runtime de producao sem
      // AUTH_SECRET/NEXTAUTH_SECRET (o `next start` deste harness e
      // producao, e o CI nao tem .env nem secret configurado: foi a causa
      // medida da falha do step WCAG, timeout de 120s do webServer).
      // Este servidor e localhost-only para checks de acessibilidade, sem
      // sessoes nem dados reais; ambiente real tem precedencia e o
      // fallback e um segredo descartavel de harness, nao uma credencial.
      AUTH_SECRET:
        process.env['AUTH_SECRET'] ||
        process.env['NEXTAUTH_SECRET'] ||
        'sota-ci-disposable-auth-secret-quality-gate-only-0001',
      // Sem AUTH_URL o Auth.js lanca UntrustedHost em runtime de producao
      // (erros em /api/auth/* no log do CI); a origem do harness e fixa.
      AUTH_URL: process.env['AUTH_URL'] || 'http://127.0.0.1:3100',
    },
  },
});
