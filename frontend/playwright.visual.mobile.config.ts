import { defineConfig } from '@playwright/test';

// Matriz visual mobile (O6 Goldfish): config separada para não colidir com os
// snapshots desktop de playwright.config.ts (template sem {projectName}).
export default defineConfig({
  testDir: './tests/visual-mobile',
  fullyParallel: false,
  forbidOnly: !!process.env['CI'],
  retries: 0,
  workers: 1,
  reporter: [['list'], ['html', { open: 'never' }]],
  use: {
    baseURL: 'http://127.0.0.1:3000',
    viewport: { width: 390, height: 844 },
    deviceScaleFactor: 1,
    reducedMotion: 'reduce',
    screenshot: 'only-on-failure',
    trace: 'retain-on-failure',
  },
  // webServer omitido — servidor de produção externo em :3000, como no desktop.
  projects: [
    {
      name: 'visual-regression-mobile',
      use: {
        viewport: { width: 390, height: 844 },
        isMobile: true,
        hasTouch: true,
      },
    },
  ],
});
