import { expect, Page } from '@playwright/test';

export const AUTH_KEY = 'kafal-workspace-session';

/**
 * Configure page mocks for headless testing:
 * - clipboard writeText/readText
 * - audio playback (HTMLMediaElement.play)
 * - dialog auto-acceptance
 */
export async function setupPageMocks(page: Page) {
  // Auto-accept alerts, confirms, prompts
  page.on('dialog', async (dialog) => {
    await dialog.accept();
  });

  // Inject mocks for media and clipboard before page scripts load
  await page.addInitScript(() => {
    // Mock clipboard
    if (!navigator.clipboard || !navigator.clipboard.writeText) {
      (navigator as any).clipboard = {
        writeText: () => Promise.resolve(),
        readText: () => Promise.resolve(''),
      };
    } else {
      const origWrite = navigator.clipboard.writeText.bind(navigator.clipboard);
      navigator.clipboard.writeText = (text: string) => {
        try {
          return origWrite(text);
        } catch {
          return Promise.resolve();
        }
      };
    }

    // Mock HTMLMediaElement.prototype.play
    window.HTMLMediaElement.prototype.play = function () {
      setTimeout(() => {
        this.dispatchEvent(new Event('ended'));
      }, 50);
      return Promise.resolve();
    };
    window.HTMLMediaElement.prototype.pause = function () {};
  });
}

/**
 * Sign in as an authenticated researcher into the workspace
 */
export async function signIn(page: Page) {
  await setupPageMocks(page);
  await page.goto('/#/login');
  await page.evaluate(() => {
    sessionStorage.setItem('kafal-user-role', 'admin');
  });
  await page.getByLabel('Email address').fill('vineet@kafal.ai');
  await page.getByLabel('Password').fill('himalayan-ai-2026');
  await page.getByRole('button', { name: /Sign in to workspace/i }).click();
  await expect(page).toHaveURL(/(#\/|\/)dashboard$/);
  await expect(page.locator('.sidebar')).toBeVisible();
}

/**
 * Pre-seed annotator profile in localStorage
 */
export async function ensureAnnotatorProfile(page: Page) {
  await page.evaluate(() => {
    localStorage.setItem(
      'garhwali_annotator',
      JSON.stringify({
        name: 'Vineet Kukreti',
        dialect: 'srinagariya',
        region: 'Pauri',
      })
    );
  });
}
