import { expect, test } from '@playwright/test';

test.describe('Role-Based Access Control (RBAC), Login Personas & Access Hub', () => {

  test('Login screen displays clean credentials form and title', async ({ page }) => {
    await page.goto('/#/login');

    // Verify login card and title
    await expect(page.locator('.login-card')).toBeVisible();
    await expect(page.locator('#login-title')).toContainText(/Welcome back/i);
    await expect(page.locator('#login-email')).toBeVisible();
    await expect(page.locator('#login-password')).toBeVisible();
    await expect(page.locator('button[type="submit"]')).toBeVisible();
  });

  test('Signing in as Reviewer directs to Review Queue with reviewer-specific navigation', async ({ page, isMobile }) => {
    await page.goto('/#/login');

    // Sign in as Reviewer & Submit
    await page.fill('#login-email', 'anita.sharma@garhwali-review.org');
    await page.fill('#login-password', 'password123');
    await page.locator('button[type="submit"]').click();

    // Verify landed on Review Queue
    await expect(page).toHaveURL(/#\/queue$/);
    await expect(page.locator('.topbar')).toBeVisible();

    // Topbar role pill shows Reviewer
    await expect(page.locator('.topbar .model-brand-pill')).toContainText('Reviewer');

    if (isMobile) {
      const openMenuBtn = page.getByRole('button', { name: 'Open sidebar menu' });
      await openMenuBtn.evaluate((b: HTMLElement) => b.click());
    }

    const sidebar = page.locator('.sidebar');
    // Reviewer should have Annotation Studio & Review Queue
    await expect(sidebar.getByRole('button', { name: /Annotation Studio/i })).toBeVisible();
    await expect(sidebar.getByRole('button', { name: /Review Queue/i })).toBeVisible();

    // Reviewer should NOT have Admin tools in sidebar
    await expect(sidebar.getByRole('button', { name: /Release Preview/i })).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: /Users & Roles/i })).toHaveCount(0);
  });

  test('Signing in as Explorer directs to Playground with guest navigation and no public side panel links', async ({ page, isMobile }) => {
    await page.goto('/#/login');

    // Sign in as Explorer & Submit
    await page.fill('#login-email', 'priya.explorer@gmail.com');
    await page.fill('#login-password', 'password123');
    await page.locator('button[type="submit"]').click();

    // Verify landed on Playground
    await expect(page).toHaveURL(/#\/playground$/);
    await expect(page.locator('.topbar')).toBeVisible();

    // Topbar role pill shows Explorer
    await expect(page.locator('.topbar .model-brand-pill')).toContainText('Explorer');

    if (isMobile) {
      const openMenuBtn = page.getByRole('button', { name: 'Open sidebar menu' });
      await openMenuBtn.evaluate((b: HTMLElement) => b.click());
    }

    const sidebar = page.locator('.sidebar');
    // Explorer should have Model Playground and Voice
    await expect(sidebar.getByRole('button', { name: /Model Playground/i })).toBeVisible();
    await expect(sidebar.getByRole('button', { name: /Voice & Song Studio/i })).toBeVisible();

    // Explorer should NOT have restricted tools
    await expect(sidebar.getByRole('button', { name: /Review Queue/i })).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: /Annotation Studio/i })).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: /Release Preview/i })).toHaveCount(0);

    // Explorer should NOT have Public Portal in the sidebar side panel (only in footer/landing)
    await expect(sidebar.getByText('HERITAGE & KNOWLEDGE')).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: 'Public Portal' })).toHaveCount(0);
  });

  test('Role Access Hub screen (/#/access) displays RBAC matrix, live role switching, and elevation form', async ({ page }) => {
    // Sign in as admin first
    await page.goto('/#/login');
    await page.fill('#login-email', 'vineet@kafal.ai');
    await page.fill('#login-password', 'password123');
    await page.locator('button[type="submit"]').click();
    await page.waitForURL(/#\/dashboard$/);

    // Navigate to Access Hub
    await page.goto('/#/access');
    await expect(page.locator('.access-permissions-view')).toBeVisible();
    await expect(page.locator('h1')).toContainText('Role Access & Permissions Hub');

    // Verify Identity Card
    await expect(page.locator('.identity-card')).toContainText('Vineet Kukreti');
    await expect(page.locator('.identity-card')).toContainText('ADMIN');
    await expect(page.locator('.identity-card')).toContainText('27 of 27 Modules Unlocked');

    // Verify RBAC matrix table
    await expect(page.locator('.rbac-table')).toBeVisible();
    await expect(page.locator('.rbac-table tbody tr')).toHaveCount(21);

    // Switch Role Simulation to Reviewer
    const switchReviewerBtn = page.locator('.role-persona-btn').filter({ hasText: 'Anita' });
    await switchReviewerBtn.click();

    // Verify Identity Card changed to Anita Sharma
    await expect(page.locator('.identity-card')).toContainText('Anita Sharma');
    await expect(page.locator('.identity-card')).toContainText('REVIEWER');
    await expect(page.locator('.identity-card')).toContainText('17 of 27 Modules Unlocked');

    // Submit Privilege Elevation Request
    await page.locator('textarea[placeholder*="Native speaker"]').fill('Requesting elevated release manager access for v4.1 deployment.');
    await page.getByRole('button', { name: /Submit Elevation Request/i }).click();

    // Verify confirmation message
    await expect(page.locator('text=Submitted Successfully')).toBeVisible();
  });

  test('Admin authentication succeeds with saved password: vineet / vineet#A1', async ({ page }) => {
    await page.goto('/#/login');
    await page.fill('#login-email', 'vineet');
    await page.fill('#login-password', 'vineet#A1');
    await page.locator('button[type="submit"]').click();
    await expect(page).toHaveURL(/#\/dashboard$/);
    await expect(page.locator('.sidebar')).toContainText('Vineet Kukreti');
  });

  test('Explorer authentication succeeds with demo password: explorer / explore and explorer', async ({ page }) => {
    // 1. Test with password 'explore'
    await page.goto('/#/login');
    await page.fill('#login-email', 'explorer');
    await page.fill('#login-password', 'explore');
    await page.locator('button[type="submit"]').click();
    await expect(page).toHaveURL(/#\/playground$/);
    await expect(page.locator('.top-avatar')).toHaveText('E');
    await expect(page.locator('.pen-avatar')).toHaveText('E');

    // Sign out
    await page.getByRole('button', { name: /Sign out/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);

    // 2. Test with password 'explorer'
    await page.goto('/#/login');
    await page.fill('#login-email', 'explorer');
    await page.fill('#login-password', 'explorer');
    await page.locator('button[type="submit"]').click();
    await expect(page).toHaveURL(/#\/playground$/);
    await expect(page.locator('.top-avatar')).toHaveText('E');
    await expect(page.locator('.pen-avatar')).toHaveText('E');
  });

});
