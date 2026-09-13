import { expect, test } from '@playwright/test';
import { setupPageMocks } from './helpers';

test.describe('Role-Based Authentication & Screen Segregation', () => {
  test.beforeEach(async ({ page }) => {
    await setupPageMocks(page);
    await page.goto('/#/login');
    await page.evaluate(() => sessionStorage.clear());
  });

  test('Empty form submission displays required validation error', async ({ page }) => {
    await page.goto('/#/login');
    await page.getByRole('button', { name: /Sign in to workspace/i }).click({ force: true });
    await expect(page.getByRole('alert')).toContainText('Enter your email and password');
  });

  test('Invalid credentials display explicit guidance', async ({ page }) => {
    await page.goto('/#/login');
    await page.locator('#login-email').fill('unknown_user');
    await page.locator('#login-password').fill('wrong_password');
    await page.getByRole('button', { name: /Sign in to workspace/i }).click({ force: true });
    await expect(page.getByRole('alert')).toContainText('Invalid credentials');
  });

  test('Admin: vineet / vineet logs in with full Zone A, B, C, D clearance', async ({ page }) => {
    await page.goto('/#/login');
    await page.locator('#login-email').fill('vineet');
    await page.locator('#login-password').fill('vineet');
    await page.getByRole('button', { name: /Sign in to workspace/i }).click({ force: true });

    // Lands on dashboard
    await expect(page).toHaveURL(/#\/dashboard$/);
    await expect(page.locator('.sidebar')).toContainText('Vineet Kukreti');

    // Admin can access Zone D screens: Dataset Export (41) and Release Preview (28)
    await page.goto('/#/export');
    await expect(page.getByRole('heading', { name: /Dataset Export & Publishing Pipeline/i })).toBeVisible();

    await page.goto('/#/release');
    await expect(page).toHaveURL(/#\/release$/);

    // Sign out
    await page.getByRole('button', { name: /Sign out/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);
  });

  test('Reviewer: anita / anita logs in, accesses Zone C, restricted from Zone D', async ({ page }) => {
    await page.goto('/#/login');
    await page.locator('#login-email').fill('anita');
    await page.locator('#login-password').fill('anita');
    await page.getByRole('button', { name: /Sign in to workspace/i }).click({ force: true });

    // Lands on queue
    await expect(page).toHaveURL(/#\/queue$/);
    await expect(page.locator('.sidebar')).toContainText('Anita Sharma');

    // Reviewer can access Zone C: Adjudication Desk (16)
    await page.goto('/#/adjudication');
    await expect(page).toHaveURL(/#\/adjudication$/);

    // Reviewer attempting Zone D screen (Export 41 or System Settings 29) is blocked by PermissionDenied
    await page.goto('/#/export');
    await expect(page.locator('#K7OWc')).toBeVisible();
    await expect(page.locator('#K7OWc')).toContainText('Access Restricted');
    await expect(page.locator('#K7OWc')).toContainText('Zone D · Admin & Infrastructure');

    // Return button works
    await page.getByRole('button', { name: /Return to My Authorized Studio/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/queue$/);
  });

  test('Contributor: priya / priya logs in, accesses Zone B, restricted from Zone C and Zone D', async ({ page }) => {
    await page.goto('/#/login');
    await page.locator('#login-email').fill('priya');
    await page.locator('#login-password').fill('priya');
    await page.getByRole('button', { name: /Sign in to workspace/i }).click({ force: true });

    // Lands on annotate
    await expect(page).toHaveURL(/#\/annotate$/);
    await expect(page.locator('.sidebar')).toContainText('Priya Rawat');

    // Contributor attempting Zone D screen (/settings) gets PermissionDenied
    await page.goto('/#/settings');
    await expect(page.locator('#K7OWc')).toBeVisible();
    await expect(page.locator('#K7OWc')).toContainText('Access Restricted');
    await expect(page.locator('#K7OWc')).toContainText('Administrator (Vineet Kukreti)');

    // Contributor attempting Zone C screen (/adjudication) gets PermissionDenied
    await page.goto('/#/adjudication');
    await expect(page.locator('#K7OWc')).toBeVisible();
    await expect(page.locator('#K7OWc')).toContainText('Zone C · Linguistic Review');

    // Return button works
    await page.getByRole('button', { name: /Return to My Authorized Studio/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/annotate$/);
  });
});
