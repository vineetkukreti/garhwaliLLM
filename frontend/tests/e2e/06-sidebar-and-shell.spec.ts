import { expect, test } from '@playwright/test';
import { signIn } from './helpers';

test.describe('Sidebar & Topbar Shell - Automated Button Click Navigation', () => {
  test.beforeEach(async ({ page }) => {
    await signIn(page);
  });

  test('Sidebar buttons navigate directly to all workspace views', async ({ page, isMobile }) => {
    test.setTimeout(60000);
    await page.goto('/#/dashboard');
    const sidebar = page.locator('.sidebar');

    const navItems = [
      { name: 'Model Playground', expectedUrl: /#\/playground$/ },
      { name: 'Diagnostic Level Tester', expectedUrl: /#\/benchmark$/ },
      { name: 'Compare Checkpoints', expectedUrl: /#\/comparison-model$/ },
      { name: 'Annotation Studio', expectedUrl: /#\/annotate$/ },
      { name: 'Corpus Explorer', expectedUrl: /#\/explorer$/ },
      { name: 'Sources & Provenance', expectedUrl: /#\/sources$/ },
      { name: 'Review Queue', expectedUrl: /#\/queue$/ },
      { name: 'Sentence Pairs', expectedUrl: /#\/review$/ },
      { name: 'Lexicon Studio', expectedUrl: /#\/lexicon$/ },
      { name: 'Morphology', expectedUrl: /#\/morphology$/ },
      { name: 'Grammar Rules', expectedUrl: /#\/grammar$/ },
      { name: 'Second Review', expectedUrl: /#\/blind$/ },
      { name: 'Compare Decisions', expectedUrl: /#\/comparison$/ },
      { name: 'Adjudication Desk', expectedUrl: /#\/adjudication$/ },
      { name: 'Audit Trail', expectedUrl: /#\/audit$/ },
      { name: 'Voice & Song Studio', expectedUrl: /#\/voice$/ },
      { name: 'Vision & Manuscript OCR', expectedUrl: /#\/vision$/ },
      { name: 'Data Reviewer Copilot', expectedUrl: /#\/copilot$/ },
      { name: 'Quality Analytics', expectedUrl: /#\/analytics$/ },
      { name: 'Import Data', expectedUrl: /#\/import$/ },
      { name: 'Users & Roles', expectedUrl: /#\/users$/ },
      { name: 'Tag Taxonomy', expectedUrl: /#\/taxonomy$/ },
      { name: 'Release Preview', expectedUrl: /#\/release$/ },
      { name: 'Role Access Hub', expectedUrl: /#\/access$/ },
      { name: 'API Keys & Integrations', expectedUrl: /#\/apikeys$/ },
      { name: 'Settings & Health', expectedUrl: /#\/settings$/ },
      { name: 'My Preferences', expectedUrl: /#\/preferences$/ },
      { name: 'Overview', expectedUrl: /#\/dashboard$/ },
    ];

    for (const item of navItems) {
      if (isMobile) {
        const openMenuBtn = page.getByRole('button', { name: 'Open sidebar menu' });
        await openMenuBtn.evaluate((b: HTMLElement) => b.click());
        await expect(sidebar).toHaveClass(/mobile-open/);
      }
      const btn = sidebar.getByRole('button', { name: new RegExp(item.name, 'i') });
      await btn.evaluate((b: HTMLElement) => b.click());
      await expect(page).toHaveURL(item.expectedUrl);
      await expect(page.locator('.main-content')).toBeVisible();
    }
  });

  test('Topbar shortcut buttons and sign out button work as expected', async ({ page, isMobile }) => {
    await page.goto('/#/benchmark');

    if (!isMobile) {
      // 1. Click Topbar brand chip -> navigates to dashboard
      await page.locator('.topbar-brand-chip').click({ force: true });
      await expect(page).toHaveURL(/#\/dashboard$/);

      // 2. Click Topbar playground button (⚡)
      await page.locator('.top-actions button.icon-button[title*="Playground"]').click({ force: true });
      await expect(page).toHaveURL(/#\/playground$/);

      // 3. Click Topbar explorer button (⌕)
      await page.locator('.top-actions button.icon-button[title*="Corpus"]').click({ force: true });
      await expect(page).toHaveURL(/#\/explorer$/);
    }

    // 4. Click Sign out button
    const logoutBtn = page.getByRole('button', { name: 'Sign out' });
    await expect(logoutBtn).toBeVisible();
    await logoutBtn.click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);
    await expect(page.locator('.sidebar')).toHaveCount(0);
  });

  test('Mobile view: toggle menu button and close button', async ({ page, isMobile }) => {
    test.skip(!isMobile, 'Mobile only test');
    await page.goto('/#/dashboard');

    // Open mobile sidebar
    const openMenuBtn = page.getByRole('button', { name: 'Open sidebar menu' });
    await openMenuBtn.click({ force: true });
    await expect(page.locator('.sidebar')).toHaveClass(/mobile-open/);

    // Close via mobile close button (×)
    const closeMenuBtn = page.getByRole('button', { name: 'Close menu' });
    await closeMenuBtn.evaluate((b: HTMLElement) => b.click());
    await expect(page.locator('.sidebar')).not.toHaveClass(/mobile-open/);
  });

  test('Public & Heritage links appear in footer and landing page only, not in left sidebar', async ({ page }) => {
    await page.goto('/#/dashboard');
    const sidebar = page.locator('.sidebar');

    // 1. Assert PUBLIC & HERITAGE is NOT in the sidebar side panel
    await expect(sidebar.getByText('PUBLIC & HERITAGE')).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: 'Public Portal' })).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: 'About Researcher' })).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: 'Cultural Manifesto' })).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: 'Open Research' })).toHaveCount(0);
    await expect(sidebar.getByRole('button', { name: 'Contact Us' })).toHaveCount(0);

    // 2. Assert Public & Heritage links ARE present in the footer
    const workspaceFooter = page.locator('.workspace-footer');
    await expect(workspaceFooter).toBeVisible();
    const portalLink = workspaceFooter.getByRole('button', { name: 'Public Portal' });
    await expect(portalLink).toBeVisible();
    await portalLink.click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);

    // 3. Landing page contains Public & Heritage navigation and footer
    await expect(page.locator('.lp-footer')).toBeVisible();
    await expect(page.locator('.lp-footer').getByRole('button', { name: /About Researcher/i })).toBeVisible();
  });
});
