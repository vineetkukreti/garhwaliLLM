import { expect, test } from '@playwright/test';
import { signIn } from './helpers';

test.describe('Quality Control & Multimodal Labs - Automated Button Click Testing', () => {
  test.beforeEach(async ({ page }) => {
    await signIn(page);
  });

  test('Blind Second Review: independent decision choices and submission', async ({ page }) => {
    await page.goto('/#/blind');
    await expect(page.getByRole('heading', { name: 'Blind Second Review' })).toBeVisible();

    // 1. Choice buttons
    const looksCorrectBtn = page.locator('button.outline-choice', { hasText: '✓ Looks correct' });
    const needsCorrectionBtn = page.locator('button.outline-choice', { hasText: '✎ Needs correction' });
    const rejectBtn = page.locator('button.outline-choice', { hasText: '× Reject' });

    await looksCorrectBtn.click({ force: true });
    await expect(looksCorrectBtn).toHaveClass(/selected/);

    await rejectBtn.click({ force: true });
    await expect(rejectBtn).toHaveClass(/selected/);

    await needsCorrectionBtn.click({ force: true });
    await expect(needsCorrectionBtn).toHaveClass(/selected/);

    // 2. Fill correction and remarks
    await page.locator('.blind-form input').fill('उ घौर पर छौ।');
    await page.locator('textarea.remarks').fill('Adhering strictly to masculine singular past copula छौ.');

    // 3. Submit Second Review button
    const submitBtn = page.getByRole('button', { name: /Submit Second Review/i });
    await expect(submitBtn).toBeVisible();
    await submitBtn.click({ force: true });
  });

  test('Compare Decisions: export report and navigate to adjudication button', async ({ page }) => {
    await page.goto('/#/comparison');
    await expect(page.getByRole('heading', { name: 'Compare Independent Decisions' })).toBeVisible();

    // 1. Export Conflict Report button
    const exportBtn = page.getByRole('button', { name: /Export Conflict Report ↓/i });
    await expect(exportBtn).toBeVisible();
    await exportBtn.click({ force: true });

    // 2. Open Adjudication Desk button
    const openDeskBtn = page.locator('button', { hasText: /Open Adjudication Desk →/i }).first();
    await expect(openDeskBtn).toBeVisible();
    await openDeskBtn.click({ force: true });
    await expect(page).toHaveURL(/#\/adjudication$/);
  });

  test('Adjudication Desk: choice options, edit fields, and commit immutable gold decision', async ({ page }) => {
    await page.goto('/#/adjudication');
    await expect(page.getByRole('heading', { name: 'Adjudication Desk' })).toBeVisible();

    // 1. Final choice buttons
    const routeChoice = page.locator('.final-choice button', { hasText: /Route to native field elicitation/i });
    await routeChoice.click({ force: true });
    await expect(routeChoice).toHaveClass(/selected/);

    const rejectChoice = page.locator('.final-choice button', { hasText: /Reject candidate completely/i });
    await rejectChoice.click({ force: true });
    await expect(rejectChoice).toHaveClass(/selected/);

    const acceptChoice = page.locator('.final-choice button', { hasText: /Accept canonical form into Gold/i });
    await acceptChoice.click({ force: true });
    await expect(acceptChoice).toHaveClass(/selected/);

    // 2. Record Immutable Gold Decision button
    const commitBtn = page.getByRole('button', { name: /Record Immutable Gold Decision/i });
    await expect(commitBtn).toBeVisible();
    await commitBtn.click({ force: true });

    // Verify button state reflects committed status
    await expect(page.getByRole('button', { name: /✓ Adjudication Committed/i })).toBeVisible();
    await expect(page.getByRole('button', { name: /✓ Adjudication Committed/i })).toBeDisabled();
  });

  test('Audit Trail: export log, filter chips, and view event details button', async ({ page }) => {
    await page.goto('/#/audit');
    await expect(page.getByRole('heading', { name: 'Immutable Audit Trail' })).toBeVisible();

    // 1. Export Audit Log button
    const exportBtn = page.getByRole('button', { name: /Export Audit Log \(JSONL\) ↓/i });
    await expect(exportBtn).toBeVisible();
    await exportBtn.click({ force: true });

    // 2. Filter chips
    const decisionsFilter = page.locator('.audit-filters span.filter-chip', { hasText: 'Decisions' });
    await expect(decisionsFilter).toBeVisible();
    await decisionsFilter.click({ force: true });

    // 3. View Event JSON button
    const viewJsonBtn = page.locator('.audit-list button.text-button', { hasText: /View Event JSON ↗/i }).first();
    await expect(viewJsonBtn).toBeVisible();
    await viewJsonBtn.click({ force: true });
  });

  test('Voice & Song Studio: mode tabs, meter form chips, compose, TTS playback, and transcribe', async ({ page }) => {
    await page.goto('/#/voice');
    await expect(page.getByRole('heading', { name: /Voice & (Folk )?Song Studio/i })).toBeVisible();

    // 1. Form chips
    const jagarChip = page.locator('button.voice-form-chip', { hasText: 'Jagar (जागर)' });
    await expect(jagarChip).toBeVisible();
    await jagarChip.click({ force: true });
    await expect(jagarChip).toHaveClass(/active/);

    const mangalChip = page.locator('button.voice-form-chip', { hasText: 'Mangal Geet (मंगल गीत)' });
    await mangalChip.click({ force: true });
    await expect(mangalChip).toHaveClass(/active/);

    // 2. Compose Verse button
    const composeBtn = page.getByRole('button', { name: /Compose Verse/i });
    await expect(composeBtn).toBeVisible();
    await composeBtn.click({ force: true });
    await expect(page.locator('.voice-verse')).toBeVisible();

    // 3. TTS Play and Stop buttons
    const playBtn = page.getByRole('button', { name: /▶ Play Pronunciation/i });
    await expect(playBtn).toBeVisible();
    await playBtn.click({ force: true });

    const stopBtn = page.getByRole('button', { name: 'Stop' });
    await expect(stopBtn).toBeVisible();
    await stopBtn.click({ force: true });

    // 4. Switch to Elder Oral Speech-to-Text tab
    const sttTab = page.locator('.mode-tabs button', { hasText: 'Elder Oral Speech-to-Text' });
    await expect(sttTab).toBeVisible();
    await sttTab.evaluate((b: HTMLElement) => b.click());
    await expect(sttTab).toHaveClass(/active/);

    // Verify Start Recording button is present
    await expect(page.getByRole('button', { name: /Start Recording/i })).toBeVisible();
    await expect(page.getByRole('button', { name: /Upload Recording/i })).toBeVisible();
  });

  test('Vision Lab: manuscript switching and scan upload button', async ({ page }) => {
    await page.goto('/#/vision');
    await expect(page.getByRole('heading', { name: /Vision Lab — Manuscripts/i })).toBeVisible();

    // 1. Click second manuscript item in archive list
    const items = page.locator('.vision-item');
    await expect(items).toHaveCount(3);
    await items.nth(1).click({ force: true });
    await expect(items.nth(1)).toHaveClass(/active/);

    // Click third manuscript item
    await items.nth(2).click({ force: true });
    await expect(items.nth(2)).toHaveClass(/active/);

    // 2. Upload manuscript scan button
    const uploadBtn = page.getByRole('button', { name: /Upload Manuscript Scan/i });
    await expect(uploadBtn).toBeVisible();
    await uploadBtn.click({ force: true });
  });

  test('Copilot Desk: suggestion button clicks and interactive assistant response', async ({ page }) => {
    await page.goto('/#/copilot');
    await expect(page.getByRole('heading', { name: 'Data Reviewer Copilot' })).toBeVisible();

    // 1. Click suggestion button in sidebar
    const suggestionBtn = page.locator('button.copilot-suggestion').first();
    await expect(suggestionBtn).toBeVisible();
    const suggestionText = await suggestionBtn.textContent();
    await suggestionBtn.click({ force: true });

    // Verify question and grounded answer are added to thread
    const bubbles = page.locator('.copilot-bubble');
    await expect(bubbles).toHaveCount(3); // Initial welcome + User question + Copilot answer
    await expect(bubbles.nth(1)).toContainText(suggestionText || '');
    await expect(bubbles.nth(2)).toHaveClass(/agent/);
    await expect(bubbles.nth(2).locator('.copilot-citation')).toBeVisible();

    // 2. Type question into composer input and click Ask button
    const composerInput = page.locator('.copilot-composer input');
    await composerInput.fill('What blocks a record from entering the gold release?');
    const askBtn = page.locator('.copilot-composer').getByRole('button', { name: 'Ask' });
    await expect(askBtn).toBeEnabled();
    await askBtn.click({ force: true });

    // Verify response arrives
    await expect(page.locator('.copilot-bubble')).toHaveCount(5);
  });
});
