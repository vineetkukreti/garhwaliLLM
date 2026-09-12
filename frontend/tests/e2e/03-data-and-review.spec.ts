import { expect, test } from '@playwright/test';
import { signIn, ensureAnnotatorProfile } from './helpers';

test.describe('Data & Review Workspace Screens - Automated Button Click Testing', () => {
  test.beforeEach(async ({ page }) => {
    await signIn(page);
    await ensureAnnotatorProfile(page);
  });

  test('Dashboard: quick actions, banner links, task rows, and section buttons', async ({ page }) => {
    await page.goto('/#/dashboard');
    await expect(page.getByRole('heading', { name: /Good morning, Vineet/i })).toBeVisible();

    // 1. Top action buttons
    await page.locator('.dash-actions').getByRole('button', { name: /⚡ Model Playground/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/playground$/);

    await page.goto('/#/dashboard');
    await page.locator('.dash-actions').getByRole('button', { name: /Open Review Queue/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/queue$/);

    // 2. Banner buttons
    await page.goto('/#/dashboard');
    await page.locator('.dash-brand-actions').getByRole('button', { name: /Public Portal/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/portal$/);

    await page.goto('/#/dashboard');
    await page.locator('.dash-brand-actions').getByRole('button', { name: /Manifesto/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/manifesto$/);

    // 3. Section action buttons
    await page.goto('/#/dashboard');
    await page.getByRole('button', { name: /Full Analytics →/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/analytics$/);

    await page.goto('/#/dashboard');
    await page.getByRole('button', { name: /Audit explorer →/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/audit$/);

    // 4. Active workflow task row buttons
    await page.goto('/#/dashboard');
    await page.locator('button.task-row', { hasText: 'Diagnostic Level Tester' }).click({ force: true });
    await expect(page).toHaveURL(/#\/benchmark$/);

    await page.goto('/#/dashboard');
    await page.locator('button.task-row', { hasText: 'Data Annotation Studio' }).click({ force: true });
    await expect(page).toHaveURL(/#\/annotate$/);
  });

  test('Review Queue: filter buttons, sort button, and item row clicks', async ({ page }) => {
    await page.goto('/#/queue');
    await expect(page.getByRole('heading', { name: 'Your Review Queue' })).toBeVisible();

    // 1. Filter segmented buttons
    const filterNeedsReview = page.locator('.segmented button', { hasText: 'Needs review' });
    await filterNeedsReview.click({ force: true });
    await expect(filterNeedsReview).toHaveClass(/active/);

    const filterAll = page.locator('.segmented button', { hasText: 'All assigned' });
    await filterAll.click({ force: true });
    await expect(filterAll).toHaveClass(/active/);

    // 2. Browse all data button
    await page.getByRole('button', { name: /Browse all data/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/explorer$/);

    // 3. Click queue table row -> navigates to review screen
    await page.goto('/#/queue');
    const firstRow = page.locator('button.table-row').first();
    await expect(firstRow).toBeVisible();
    await firstRow.click({ force: true });
    await expect(page).toHaveURL(/#\/review$/);
  });

  test('Sentence Review: decision buttons, error tags, save, and undo decision', async ({ page }) => {
    await page.goto('/#/review');
    await expect(page.getByRole('heading', { name: 'Check the Translation' })).toBeVisible();

    // 1. Test decision buttons
    const correctBtn = page.locator('button.decision.correct');
    const needsBtn = page.locator('button.decision.needs');
    const rejectBtn = page.locator('button.decision.reject');
    const skipBtn = page.locator('button.decision.skip');

    await needsBtn.click({ force: true });
    await expect(needsBtn).toHaveClass(/selected/);
    await expect(page.locator('.tag-picker')).toBeVisible();

    // Toggle a tag button in the tag cloud
    const firstTag = page.locator('.tag-cloud button').first();
    await firstTag.click({ force: true });
    await expect(firstTag).toHaveClass(/tag-selected/);

    await rejectBtn.click({ force: true });
    await expect(rejectBtn).toHaveClass(/selected/);

    await skipBtn.click({ force: true });
    await expect(skipBtn).toHaveClass(/selected/);

    await correctBtn.click({ force: true });
    await expect(correctBtn).toHaveClass(/selected/);

    // 2. Save decision and test undo button
    const saveBtn = page.getByRole('button', { name: /Save & Next/i });
    await expect(saveBtn).toBeEnabled();
    await saveBtn.click({ force: true });

    // Verify undo toast appears with decision label
    const undoToast = page.locator('.undo-toast-inline');
    await expect(undoToast).toBeVisible();
    await expect(undoToast).toContainText('CORRECT');

    // Click undo decision button
    const undoBtn = page.locator('button.undo-btn');
    await expect(undoBtn).toBeVisible();
    await undoBtn.click({ force: true });
    await expect(undoToast).toHaveCount(0);
  });

  test('Lexicon Studio: back to queue, lexeme switching, decisions, and save', async ({ page }) => {
    await page.goto('/#/lexicon');
    await expect(page.getByRole('heading', { name: 'Lexeme Review Studio' })).toBeVisible();

    // 1. Back to queue button
    await page.getByRole('button', { name: /← Back to Queue/i }).click({ force: true });
    await expect(page).toHaveURL(/#\/queue$/);

    // Return to lexicon
    await page.goto('/#/lexicon');

    // 2. Click lexeme list item button to switch selected word
    const secondLexeme = page.locator('.lexeme-list button').nth(1);
    await expect(secondLexeme).toBeVisible();
    await secondLexeme.click({ force: true });
    await expect(secondLexeme).toHaveClass(/selected/);

    // 3. Click decision button
    const correctChoice = page.locator('.decision-buttons .decision.correct');
    await correctChoice.click({ force: true });

    // 4. Click Save Lexeme Review button
    const saveBtn = page.getByRole('button', { name: /Save Lexeme Review/i });
    await expect(saveBtn).toBeVisible();
    await saveBtn.click({ force: true });
  });

  test('Morphology Studio: verify and conflict cell buttons and audit save', async ({ page }) => {
    await page.goto('/#/morphology');
    await expect(page.getByRole('heading', { name: 'Morphology Paradigm Grid' })).toBeVisible();

    // 1. Click ✓ (Mark Verified) on first row
    const firstVerifyBtn = page.locator('.morph-row').first().locator('button[title="Mark Verified"]');
    await expect(firstVerifyBtn).toBeVisible();
    await firstVerifyBtn.click({ force: true });
    await expect(firstVerifyBtn).toHaveClass(/cell-active yes/);

    // 2. Click × (Flag Conflict) on second row
    const secondConflictBtn = page.locator('.morph-row').nth(1).locator('button[title="Flag Conflict"]');
    await expect(secondConflictBtn).toBeVisible();
    await secondConflictBtn.click({ force: true });
    await expect(secondConflictBtn).toHaveClass(/cell-active no/);

    // 3. Save Paradigm Audit button
    const saveAuditBtn = page.getByRole('button', { name: /Save Paradigm Audit/i });
    await expect(saveAuditBtn).toBeVisible();
    await saveAuditBtn.click({ force: true });
  });

  test('Grammar Studio: export, regex view, and test rule buttons', async ({ page }) => {
    await page.goto('/#/grammar');
    await expect(page.getByRole('heading', { name: 'Grammar Guardrail Rules' })).toBeVisible();

    // 1. Export Grammar Sheet button
    const exportBtn = page.getByRole('button', { name: /Export Grammar Sheet ↓/i });
    await expect(exportBtn).toBeVisible();
    await exportBtn.click({ force: true });

    // 2. Rule card action buttons
    const firstCard = page.locator('.rule-card').first();
    const regexBtn = firstCard.locator('button.text-button', { hasText: /View Regex Specification/i });
    await expect(regexBtn).toBeVisible();
    await regexBtn.click({ force: true });

    const testRuleBtn = firstCard.getByRole('button', { name: 'Test Rule' });
    await expect(testRuleBtn).toBeVisible();
    await testRuleBtn.click({ force: true });
  });

  test('Corpus Explorer: CSV export, search input clear button, and drawer open/close', async ({ page }) => {
    await page.goto('/#/explorer');
    await expect(page.getByRole('heading', { name: 'Universal Corpus Explorer' })).toBeVisible();

    // 1. Download CSV button
    const downloadBtn = page.getByRole('button', { name: /Download Filtered CSV/i });
    await expect(downloadBtn).toBeVisible();
    await downloadBtn.click({ force: true });

    // 2. Search input and clear button (×)
    const searchInput = page.locator('.search-input-wrap input');
    await searchInput.fill('गौं');
    const clearBtn = page.locator('button.clear-search-btn');
    await expect(clearBtn).toBeVisible();
    await clearBtn.click({ force: true });
    await expect(searchInput).toHaveValue('');

    // 3. Click table row to open detail drawer
    const firstRow = page.locator('.corpus-table-row').first();
    await expect(firstRow).toBeVisible();
    await firstRow.click({ force: true });

    // Verify drawer is open
    const drawer = page.locator('.drawer-content');
    await expect(drawer).toBeVisible();
    await expect(drawer.getByRole('heading', { name: 'Record Inspector' })).toBeVisible();

    // Click drawer close button (×)
    await drawer.locator('button.drawer-close').click({ force: true });
    await expect(page.locator('.drawer-overlay')).toHaveCount(0);
  });

  test('Sources & Provenance: source cards and governance policies render', async ({ page }) => {
    await page.goto('/#/sources');
    await expect(page.getByRole('heading', { name: 'Sources & Data Provenance' })).toBeVisible();

    // Verify all 4 source cards exist
    const cards = page.locator('.source-card');
    await expect(cards).toHaveCount(4);
    await expect(page.getByRole('heading', { name: 'Data Governance & License Compliance Rules' })).toBeVisible();
  });

  test('Data Annotation Studio: mode toggles, submit annotation, skip, and profile reset', async ({ page }) => {
    await page.goto('/#/annotate');
    await expect(page.getByRole('heading', { name: 'Bilingual Annotation Studio' })).toBeVisible();

    // 1. Mode toggle buttons
    const hindiGbmMode = page.locator('button.mode-btn', { hasText: 'Hindi → Garhwali' });
    await hindiGbmMode.click({ force: true });
    await expect(hindiGbmMode).toHaveClass(/active/);

    const naturalMode = page.locator('button.mode-btn', { hasText: 'Natural Elicitation' });
    await naturalMode.click({ force: true });
    await expect(naturalMode).toHaveClass(/active/);

    const autoMode = page.locator('button.mode-btn', { hasText: 'Auto Balanced' });
    await autoMode.click({ force: true });
    await expect(autoMode).toHaveClass(/active/);

    // 2. Skip flow
    const skipToggle = page.getByRole('button', { name: /छोड़ें \(Skip\)/i });
    await skipToggle.click({ force: true });
    const skipPanel = page.locator('.skip-box-panel');
    await expect(skipPanel).toBeVisible({ timeout: 6_000 });

    const confirmSkipBtn = page.locator('button.confirm-skip-btn');
    await confirmSkipBtn.click({ force: true });
    await expect(page.locator('.toast-banner')).toBeVisible({ timeout: 6_000 });

    // Wait for skip to settle
    await page.waitForTimeout(600);

    // 3. Submit annotation button
    const garhwaliInput = page.locator('textarea.annotator-textarea');
    await garhwaliInput.fill('मि काल गौं जाणु छौं।');
    const hindiGloss = page.locator('textarea.annotator-textarea-small');
    if (await hindiGloss.isVisible()) {
      await hindiGloss.fill('मैं कल गाँव जा रहा हूँ।');
    }
    const submitBtn = page.locator('button.submit-task-btn');
    await expect(submitBtn).toBeEnabled();
    await submitBtn.click({ force: true });
    await expect(page.locator('.toast-banner')).toBeVisible({ timeout: 6_000 });

    // 4. Change profile button -> returns to setup form
    const changeProfileBtn = page.locator('button.change-profile-btn');
    await changeProfileBtn.evaluate((b: HTMLElement) => b.click());
    await expect(page.getByRole('heading', { name: 'Bilingual Speaker Setup' })).toBeVisible({ timeout: 6_000 });
    await expect(page.locator('button.start-work-btn')).toBeVisible({ timeout: 6_000 });
  });
});
