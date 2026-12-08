import { test, expect } from '@playwright/test';

test.describe('Visual Regression — Homepage (SOTA GOLD)', () => {
  test.describe.configure({ timeout: 60000 });

  test('homepage — glass panels + DownwardDriftWidget render identically', async ({ page }) => {
    // SOTA GOLD: pausa RAF antes do JS carregar — DownwardDriftWidget
    // usa requestAnimationFrame para animacao continua do SVG.
    await page.addInitScript(() => {
      const w = window as unknown as Window & {
        webkitRequestAnimationFrame: (cb: FrameRequestCallback) => number;
        webkitCancelAnimationFrame: (id: number) => void;
      };
      w.requestAnimationFrame = () => 0;
      w.cancelAnimationFrame = () => {};
      w.webkitRequestAnimationFrame = () => 0;
      w.webkitCancelAnimationFrame = () => {};
    });

    await page.goto('/');
    await page.waitForLoadState('load');
    await page.evaluate(() => document.fonts.ready);
    await page.locator('main').waitFor({ state: 'visible' });

    // THE ROOT CAUSE: homepage has <video autoPlay> — each frame differs.
    // Pause + reset to frame 0 for deterministic snapshots.
    await page.evaluate(() => {
      const video = document.querySelector('video') as HTMLVideoElement;
      if (video) {
        video.pause();
        video.currentTime = 0;
      }
      // Kill CSS animations + transitions + SMIL
      // Overlay de devtools do Next (badge "Issues") nao e produto.
      document.querySelectorAll('nextjs-portal').forEach((el) => el.remove());
      document.querySelectorAll('*').forEach((el) => {
        const s = (el as HTMLElement).style;
        s.animation = 'none';
        s.transition = 'none';
        void (el as HTMLElement).offsetHeight; // force reflow
      });
      document.querySelectorAll('animate, animateTransform, animateMotion').forEach((a) => {
        try {
          (a as Element & { endElement(): void }).endElement();
        } catch {
          /* already ended */
        }
      });
    });
    await page.waitForFunction(() => document.fonts.status === 'loaded');

    await expect(page).toHaveScreenshot('homepage-full.png', {
      fullPage: true,
      animations: 'disabled',
      timeout: 15000,
    });
  });

  test('hero section — glass panel typography and gradient', async ({ page }) => {
    await page.goto('/');
    await page.waitForLoadState('load');
    await page.evaluate(() => document.fonts.ready);
    await page.locator('section').first().waitFor({ state: 'visible' });

    // Freeze CSS animations for deterministic snapshot
    await page.evaluate(() => {
      // Overlay de devtools do Next (badge "Issues") nao e produto.
      document.querySelectorAll('nextjs-portal').forEach((el) => el.remove());
      document.querySelectorAll('*').forEach((el) => {
        const s = (el as HTMLElement).style;
        s.animation = 'none';
        s.transition = 'none';
      });
    });
    await page.locator('section').first().waitFor({ state: 'visible' });

    const hero = page.locator('section').first();
    await expect(hero).toHaveScreenshot('hero-section.png', {
      animations: 'disabled',
      timeout: 15000,
    });
  });
});
