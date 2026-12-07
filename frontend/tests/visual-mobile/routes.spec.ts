import { test, expect } from '@playwright/test';

async function freezeAnimations(page: import('@playwright/test').Page) {
  await page.evaluate(() => {
    document.querySelectorAll('*').forEach((el) => {
      const s = (el as HTMLElement).style;
      s.animation = 'none';
      s.transition = 'none';
    });
    void document.body.offsetHeight;
  });
}

test.describe('Visual Regression Mobile — Rotas-chave (O6)', () => {
  test.describe.configure({ timeout: 60000 });

  test('biblioteca index — main 390px', async ({ page }) => {
    await page.goto('/biblioteca');
    await page.waitForLoadState('load');
    await page.evaluate(() => document.fonts.ready);
    await page.locator('main').waitFor({ state: 'visible' });
    await freezeAnimations(page);
    await page.waitForFunction(() => document.fonts.status === 'loaded');

    await expect(page.locator('main')).toHaveScreenshot('biblioteca-index-mobile.png', {
      animations: 'disabled',
      timeout: 15000,
    });
  });

  test('login — viewport 390px', async ({ page }) => {
    await page.goto('/login');
    await page.waitForLoadState('load');
    await page.evaluate(() => document.fonts.ready);
    await page.locator('main').waitFor({ state: 'visible' });
    await freezeAnimations(page);
    await page.waitForFunction(() => document.fonts.status === 'loaded');

    await expect(page).toHaveScreenshot('login-mobile.png', {
      animations: 'disabled',
      timeout: 15000,
    });
  });

  test('home hero — primeira seção 390px', async ({ page }) => {
    await page.goto('/');
    await page.waitForLoadState('load');
    await page.evaluate(() => document.fonts.ready);
    await page.locator('section').first().waitFor({ state: 'visible' });
    await page.evaluate(() => {
      const video = document.querySelector('video') as HTMLVideoElement | null;
      if (video) {
        video.pause();
        video.currentTime = 0;
      }
    });
    await freezeAnimations(page);

    await expect(page.locator('section').first()).toHaveScreenshot('home-hero-mobile.png', {
      animations: 'disabled',
      timeout: 15000,
    });
  });
});
