import { expect, test } from '@playwright/test';
import { setupPageMocks } from './helpers';

test.describe('Public Screens - Automated Button Click Testing', () => {
  test.beforeEach(async ({ page }) => {
    await setupPageMocks(page);
    await page.goto('/');
    await page.evaluate(() => sessionStorage.clear());
  });

  test('Landing Portal: all interactive navigation and CTA buttons click correctly', async ({ page }) => {
    await page.goto('/#/portal');
    await expect(page.locator('.lp-root')).toBeVisible();

    // 1. Test Header Nav Buttons
    await page.locator('.lp-nav-link', { hasText: 'Vision & Ethos' }).evaluate((b: HTMLElement) => b.click());
    await expect(page).toHaveURL(/#\/manifesto$/);

    await page.goto('/#/portal');
    await page.locator('.lp-nav-link', { hasText: 'About Founder' }).evaluate((b: HTMLElement) => b.click());
    await expect(page).toHaveURL(/#\/about$/);

    await page.goto('/#/portal');
    await page.locator('.lp-nav-link', { hasText: 'Open Research' }).evaluate((b: HTMLElement) => b.click());
    await expect(page).toHaveURL(/#\/research$/);

    await page.goto('/#/portal');
    await page.locator('.lp-nav-link', { hasText: 'Contact Us' }).evaluate((b: HTMLElement) => b.click());
    await expect(page).toHaveURL(/#\/contact$/);

    // 2. Test Sign In button
    await page.goto('/#/portal');
    await page.getByRole('button', { name: 'Sign In' }).click({ force: true });
    await expect(page).toHaveURL(/#\/login$/);

    // 3. Test Back to home button from login
    await page.getByRole('button', { name: '← Back to home' }).click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);

    // 4. Test Hero CTA: Join as Native Reviewer
    await page.getByRole('button', { name: /Join as Native Reviewer/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/login$/);

    // 5. Test "Read the full story →" button in founder section
    await page.goto('/#/portal');
    await page.getByRole('button', { name: /Read the full story →/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/about$/);

    // 6. Test Track 2 button
    await page.goto('/#/portal');
    await page.getByRole('button', { name: /Join the Review Platform & Contribute/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/login$/);

    // 7. Test Multimodal Lab buttons
    await page.goto('/#/portal');
    await page.getByRole('button', { name: /Open Voice Studio →/i }).click({ force: true });
    // Non-authenticated access to private route redirects to login
    await expect(page).toHaveURL(/#\/login$/);

    // 8. Test Footer buttons
    await page.goto('/#/portal');
    const footer = page.locator('.lp-footer');
    await footer.getByRole('button', { name: 'Cultural AI Manifesto & Dialects' }).click({ force: true });
    await expect(page).toHaveURL(/#\/manifesto$/);
  });

  test('About Founder screen: all buttons click and navigate', async ({ page }) => {
    await page.goto('/#/about');
    await expect(page.getByRole('heading', { name: 'Vineet Kukreti' })).toBeVisible();

    // Test "Read the 7 Linguistic Tenets →" button
    await page.getByRole('button', { name: /Read the 7 Linguistic Tenets →/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/manifesto$/);

    // Return to about
    await page.goto('/#/about');
    // Test "Reach Out Directly ✉" button
    await page.getByRole('button', { name: /Reach Out Directly ✉/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/contact$/);

    // Test header nav button
    await page.goto('/#/about');
    await page.locator('.public-nav').getByRole('button', { name: 'Home' }).click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);
  });

  test('Contact Us screen: form filling and button submit workflow', async ({ page }) => {
    await page.goto('/#/contact');
    await expect(page.getByRole('heading', { name: /Contact the कafal AI Initiative/i })).toBeVisible();

    // Fill contact form
    await page.locator('input[placeholder*="अमित नेगी"]').fill('Pooja Rawat');
    await page.locator('input[placeholder*="your.email"]').fill('pooja.rawat@chamoli.edu');
    await page.locator('select').selectOption('dialect_feedback');
    await page.locator('textarea').fill('Chamoli Badhani dialect recordings available from Dasholi gram sabha.');

    // Click submit button
    await page.getByRole('button', { name: /Send to Research Team/i }).click({ force: true });

    // Verify success banner appears
    await expect(page.getByRole('heading', { name: /धन्यवाद! Thank you for reaching out/i })).toBeVisible();
    await expect(page.locator('.contact-success-state')).toContainText('pooja.rawat@chamoli.edu');

    // Click "Send Another Message" button
    await page.getByRole('button', { name: /Send Another Message/i }).click({ force: true });
    // Verify form is restored
    await expect(page.getByRole('button', { name: /Send to Research Team/i })).toBeVisible();
  });

  test('Cultural Manifesto screen: all nav and footer buttons click and route', async ({ page }) => {
    await page.goto('/#/manifesto');
    await expect(page.getByRole('heading', { name: /The कafal Cultural AI Manifesto/i })).toBeVisible();

    // Click nav button
    await page.locator('.public-nav').getByRole('button', { name: 'Open Research' }).click({ force: true });
    await expect(page).toHaveURL(/#\/research$/);

    await page.goto('/#/manifesto');
    // Click footer button
    await page.locator('.public-footer').getByRole('button', { name: 'Contact & Contribute' }).click({ force: true });
    await expect(page).toHaveURL(/#\/contact$/);
  });

  test('Open Research screen: copy BibTeX button and dataset action buttons', async ({ page }) => {
    await page.goto('/#/research');
    await expect(page.getByRole('heading', { name: /Open Research Checkpoints/i })).toBeVisible();

    // 1. Test Copy BibTeX button
    const copyBtn = page.getByRole('button', { name: /Copy BibTeX/i });
    await expect(copyBtn).toBeVisible();
    await copyBtn.scrollIntoViewIfNeeded();
    await copyBtn.click({ force: true });
    await expect(page.getByRole('button', { name: /✓ Copied!/i })).toBeVisible();

    // 2. Test nav links in header
    await page.locator('.public-nav').getByRole('button', { name: 'About Founder' }).click({ force: true });
    await expect(page).toHaveURL(/#\/about$/);
  });

  test('Login screen: empty validation button click and back button', async ({ page }) => {
    await page.goto('/#/login');
    await expect(page.getByRole('heading', { name: 'Welcome back' })).toBeVisible();

    // 1. Click submit with empty form -> verify validation error
    await page.getByRole('button', { name: /Sign in to workspace/i }).click({ force: true });
    await expect(page.getByRole('alert')).toContainText('Enter your email and password');

    // 2. Click back to home button
    await page.getByRole('button', { name: '← Back to home' }).click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);
  });
});
