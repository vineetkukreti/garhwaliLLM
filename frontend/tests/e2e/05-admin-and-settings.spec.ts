import { expect, test } from '@playwright/test';
import { signIn } from './helpers';

test.describe('Admin & Settings Screens - Automated Button Click Testing', () => {
  test.beforeEach(async ({ page }) => {
    await signIn(page);
  });

  test('Import Wizard: step progression buttons, back navigation, and staging commit', async ({ page }) => {
    await page.goto('/#/import');
    await expect(page.getByRole('heading', { name: 'Import Candidate Batch' })).toBeVisible();

    // Verify Continue button is disabled before file selection
    const continueBtn = page.getByRole('button', { name: /Continue/ });
    await expect(continueBtn).toBeDisabled();

    // Select candidate batch file using setInputFiles
    await page.locator('input#candidate-file').setInputFiles({
      name: 'batch_test_candidates.jsonl',
      mimeType: 'application/json',
      buffer: Buffer.from('{"hi": "नमस्ते", "gbm": "पैलाग"}\n')
    });

    // Verify Continue is now enabled
    await expect(continueBtn).toBeEnabled();

    // 1. Advance to Step 2: Map Fields
    await continueBtn.click({ force: true });
    await expect(page.getByRole('heading', { name: 'Map Incoming Column Fields' })).toBeVisible();

    // 2. Advance to Step 3: Validate Schema
    await continueBtn.click({ force: true });
    await expect(page.getByRole('heading', { name: 'Schema Validation Passed' })).toBeVisible();

    // 3. Advance to Step 4: Commit to Staging (button is "Review Commit")
    const reviewCommitBtn = page.getByRole('button', { name: /Review Commit/ });
    await expect(reviewCommitBtn).toBeVisible();
    await reviewCommitBtn.click({ force: true });
    await expect(page.getByRole('heading', { name: 'Ready to Commit to Staging' })).toBeVisible();

    // 4. Test Back button returns to previous step
    const backBtn = page.getByRole('button', { name: /← Back/ });
    await expect(backBtn).toBeVisible();
    await backBtn.click({ force: true });
    await expect(page.getByRole('heading', { name: 'Schema Validation Passed' })).toBeVisible();

    // Move forward again and commit
    await reviewCommitBtn.click({ force: true });
    const commitBtn = page.getByRole('button', { name: /Commit to Review Queue/ });
    await expect(commitBtn).toBeVisible();
    await commitBtn.click({ force: true });
  });

  test('API Keys & Integrations: issue new key, copy, and revoke active key', async ({ page }) => {
    await page.goto('/#/apikeys');
    await expect(page.getByRole('heading', { name: 'API Keys & Integrations' })).toBeVisible();

    // 1. Fill and issue new key
    const labelInput = page.locator('input[placeholder*="Key label"]');
    await labelInput.fill('Dialect Survey Automated Client');
    await page.locator('.key-form select').selectOption('translate');

    const createBtn = page.getByRole('button', { name: /Create Key/i });
    await expect(createBtn).toBeEnabled();
    await createBtn.click({ force: true });

    // 2. Verify issued key display and click Copy button
    const issuedBanner = page.locator('.key-issued');
    await expect(issuedBanner).toBeVisible();
    const copyBtn = issuedBanner.getByRole('button', { name: 'Copy' });
    await expect(copyBtn).toBeVisible();
    await copyBtn.click({ force: true });

    // 3. Click Revoke button on active key
    const revokeBtn = page.locator('table.data-table').getByRole('button', { name: 'Revoke' }).first();
    await expect(revokeBtn).toBeVisible();
    await revokeBtn.click({ force: true });
    await expect(page.locator('table.data-table')).toContainText('Revoked');
  });

  test('Annotator Preferences: toggle options and save preferences button', async ({ page }) => {
    await page.goto('/#/preferences');
    await expect(page.getByRole('heading', { name: 'Annotator Preferences & Shortcuts' })).toBeVisible();

    // 1. Toggle preferences
    const firstCheckbox = page.locator('.pref-row input[type="checkbox"]').first();
    await firstCheckbox.click({ force: true });

    // 2. Click Save Preferences button
    const saveBtn = page.getByRole('button', { name: /Save Preferences/i });
    await expect(saveBtn).toBeVisible();
    await saveBtn.click({ force: true });

    // Verify Saved badge appears
    await expect(page.locator('.voice-status-pills')).toContainText('Saved');
  });

  test('Settings & Infrastructure Health: re-run probes button', async ({ page }) => {
    await page.goto('/#/settings');
    await expect(page.getByRole('heading', { name: 'Settings & Infrastructure Health' })).toBeVisible();

    // Click Re-run probes button
    const probeBtn = page.getByRole('button', { name: /↻ Re-run probes/i });
    await expect(probeBtn).toBeVisible();
    await probeBtn.click({ force: true });

    // Verify probes are evaluated
    await expect(page.locator('.probe-list')).toBeVisible();
  });

  test('Release Preview: compare snapshots button and adjudication gate routing', async ({ page }) => {
    await page.goto('/#/release');
    await expect(page.getByRole('heading', { name: 'Release Preview & Quality Gates' })).toBeVisible();

    // 1. Click Compare Past Snapshots button
    const compareBtn = page.getByRole('button', { name: /Compare Past Snapshots/i });
    await expect(compareBtn).toBeVisible();
    await compareBtn.click({ force: true });

    // 2. Click Adjudication Gate row -> navigates to Adjudication Desk
    const gateRow = page.locator('.gate-row.clickable');
    await expect(gateRow).toBeVisible();
    await gateRow.click({ force: true });
    await expect(page).toHaveURL(/#\/adjudication$/);
  });

  test('Quality Analytics, Users, and Tag Taxonomy button actions', async ({ page }) => {
    // 1. Analytics button
    await page.goto('/#/analytics');
    await expect(page.getByRole('heading', { name: 'Quality & Throughput Analytics' })).toBeVisible();
    await page.getByRole('button', { name: /Last 30 Days/i }).click({ force: true });

    // 2. Users Add Teammate button
    await page.goto('/#/users');
    await expect(page.getByRole('heading', { name: 'Users & Reviewer Roles' })).toBeVisible();
    const addMemberBtn = page.getByRole('button', { name: /Add Teammate/i });
    await expect(addMemberBtn).toBeVisible();
    await addMemberBtn.click({ force: true });

    // 3. Taxonomy Add Tag button
    await page.goto('/#/taxonomy');
    await expect(page.getByRole('heading', { name: 'Error-Tag Taxonomy' })).toBeVisible();
    const addTagBtn = page.getByRole('button', { name: /Add Tag/i });
    await expect(addTagBtn).toBeVisible();
    await addTagBtn.click({ force: true });
  });
});
