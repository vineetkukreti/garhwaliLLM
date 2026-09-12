import { expect, test } from '@playwright/test';
import { signIn } from './helpers';

test.describe('Model & Testing Screens - Automated Button Click Testing', () => {
  test.beforeEach(async ({ page }) => {
    await signIn(page);
  });

  test('Model Playground: preset prompt chips, translation, swap, clear, copy, and feedback buttons', async ({ page }) => {
    await page.goto('/#/playground');
    await expect(page.getByRole('heading', { name: /Interactive Model Playground/i })).toBeVisible();

    // 1. Click preset prompt chip button
    const presetChip = page.locator('button.preset-chip', { hasText: 'Present Copula (1sg)' });
    await expect(presetChip).toBeVisible();
    await presetChip.click({ force: true });

    // Verify textarea populated with preset text
    const textarea = page.locator('textarea.playground-textarea');
    await expect(textarea).toHaveValue('मैं ठीक हूँ।');

    // Verify translation result appears with latency metric
    const resultText = page.locator('.translation-result-text');
    await expect(resultText).toBeVisible({ timeout: 10_000 });
    await expect(page.locator('.latency-badge')).toBeVisible();

    // 2. Click Report / Correct feedback button -> opens modal
    const reportBtn = page.getByRole('button', { name: /🚩 Report \/ Correct/i });
    await expect(reportBtn).toBeVisible();
    await reportBtn.click({ force: true });

    const modal = page.locator('.feedback-modal-card');
    await expect(modal).toBeVisible();
    await expect(modal.getByRole('heading', { name: 'Submit Translation Correction' })).toBeVisible();

    // Click modal close button (×)
    await modal.locator('button.close-btn').click({ force: true });
    await expect(page.locator('.feedback-modal-overlay')).toHaveCount(0);

    // Re-open and submit correction
    await reportBtn.click({ force: true });
    await modal.locator('textarea').fill('मि बिल्कुल ठीक छौं।');
    await modal.getByRole('button', { name: /Submit Verified Correction/i }).click({ force: true });
    await expect(page.locator('.feedback-modal-overlay')).toHaveCount(0);

    // 3. Click Copy button
    const copyBtn = page.getByRole('button', { name: /📋 Copy/i });
    await expect(copyBtn).toBeVisible();
    await copyBtn.click({ force: true });

    // 4. Click Swap button
    const swapBtn = page.locator('button.swap-round-btn');
    await expect(swapBtn).toBeVisible();
    await swapBtn.click({ force: true });

    // 5. Click Clear button
    const clearBtn = page.getByRole('button', { name: 'Clear' });
    await expect(clearBtn).toBeVisible();
    await clearBtn.click({ force: true });
    await expect(textarea).toHaveValue('');
    await expect(page.locator('.translation-result-text')).toHaveCount(0);

    // 6. Type new text and click Translate button
    await textarea.fill('मैं गाँव में रहता हूँ।');
    const translateBtn = page.getByRole('button', { name: /अनुवाद करें · Translate/i });
    await expect(translateBtn).toBeEnabled();
    await translateBtn.click({ force: true });
    await expect(resultText).toBeVisible({ timeout: 10_000 });
  });

  test('Diagnostic Level Tester: filter tab buttons, single test run, and diagnostic metrics', async ({ page }) => {
    await page.goto('/#/benchmark');
    await expect(page.getByRole('heading', { name: 'Diagnostic Level Tester' })).toBeVisible();

    // 1. Click capability level filter buttons
    const copulaFilter = page.locator('button.level-tab-btn', { hasText: 'Level 1: Copula' });
    await expect(copulaFilter).toBeVisible();
    await copulaFilter.click({ force: true });
    await expect(copulaFilter).toHaveClass(/active/);

    const aspectFilter = page.locator('button.level-tab-btn', { hasText: 'Level 2: Aspect' });
    await aspectFilter.click({ force: true });
    await expect(aspectFilter).toHaveClass(/active/);

    // Return to all levels
    const allFilter = page.locator('button.level-tab-btn', { hasText: 'All Levels (18)' });
    await allFilter.click({ force: true });
    await expect(allFilter).toHaveClass(/active/);

    // 2. Click single test run button "▶ Run"
    const firstCard = page.locator('.benchmark-card').first();
    const runBtn = firstCard.locator('button.run-single-btn');
    await expect(runBtn).toBeVisible();
    await runBtn.click({ force: true });

    // Verify candidate prediction renders and status badge is updated
    await expect(firstCard.locator('.prediction-text')).toBeVisible({ timeout: 10_000 });
    await expect(firstCard.locator('.right-status')).toContainText(/PASSED|FAILED/);
  });

  test('Model Checkpoint Comparison: custom prompt input and comparison button', async ({ page }) => {
    await page.goto('/#/comparison-model');
    await expect(page.getByRole('heading', { name: 'Model Checkpoint Comparison' })).toBeVisible();

    // Type prompt and click Compare Models button
    const input = page.locator('input.comparison-input');
    await input.fill('हम कल चंबा जा रहे हैं।');
    const compareBtn = page.getByRole('button', { name: /Compare Models/i });
    await expect(compareBtn).toBeVisible();
    await compareBtn.click({ force: true });

    // Verify all 3 model comparison cards are present with chrF and output
    const cards = page.locator('.model-version-card');
    await expect(cards).toHaveCount(3);
    await expect(cards.first().locator('.output-text')).toBeVisible();
    await expect(cards.nth(1).locator('.output-text')).toBeVisible();
    await expect(cards.nth(2).locator('.output-text')).toBeVisible();
  });
});
