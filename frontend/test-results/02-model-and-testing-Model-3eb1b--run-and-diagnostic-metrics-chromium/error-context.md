# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: 02-model-and-testing.spec.ts >> Model & Testing Screens - Automated Button Click Testing >> Diagnostic Level Tester: filter tab buttons, single test run, and diagnostic metrics
- Location: tests/e2e/02-model-and-testing.spec.ts:71:3

# Error details

```
Error: expect(locator).toHaveClass(expected) failed

Locator: locator('button.level-tab-btn').filter({ hasText: 'Level 1: Copula' })
Expected pattern: /active/
Received string:  "level-tab-btn "
Timeout: 5000ms

Call log:
  - Expect "toHaveClass" locator('button.level-tab-btn').filter({ hasText: 'Level 1: Copula' }) with timeout 5000ms
  - waiting for locator('button.level-tab-btn').filter({ hasText: 'Level 1: Copula' })
    14 × locator resolved to <button class="level-tab-btn ">Level 1: Copula</button>
       - unexpected value "level-tab-btn "

```

```yaml
- 'button "Level 1: Copula"'
```

# Test source

```ts
  1   | import { expect, test } from '@playwright/test';
  2   | import { signIn } from './helpers';
  3   | 
  4   | test.describe('Model & Testing Screens - Automated Button Click Testing', () => {
  5   |   test.beforeEach(async ({ page }) => {
  6   |     await signIn(page);
  7   |   });
  8   | 
  9   |   test('Model Playground: preset prompt chips, translation, swap, clear, copy, and feedback buttons', async ({ page }) => {
  10  |     await page.goto('/#/playground');
  11  |     await expect(page.getByRole('heading', { name: /Interactive Model Playground/i })).toBeVisible();
  12  | 
  13  |     // 1. Click preset prompt chip button
  14  |     const presetChip = page.locator('button.preset-chip', { hasText: 'Present Copula (1sg)' });
  15  |     await expect(presetChip).toBeVisible();
  16  |     await presetChip.click({ force: true });
  17  | 
  18  |     // Verify textarea populated with preset text
  19  |     const textarea = page.locator('textarea.playground-textarea');
  20  |     await expect(textarea).toHaveValue('मैं ठीक हूँ।');
  21  | 
  22  |     // Verify translation result appears with latency metric
  23  |     const resultText = page.locator('.translation-result-text');
  24  |     await expect(resultText).toBeVisible({ timeout: 10_000 });
  25  |     await expect(page.locator('.latency-badge')).toBeVisible();
  26  | 
  27  |     // 2. Click Report / Correct feedback button -> opens modal
  28  |     const reportBtn = page.getByRole('button', { name: /🚩 Report \/ Correct/i });
  29  |     await expect(reportBtn).toBeVisible();
  30  |     await reportBtn.click({ force: true });
  31  | 
  32  |     const modal = page.locator('.feedback-modal-card');
  33  |     await expect(modal).toBeVisible();
  34  |     await expect(modal.getByRole('heading', { name: 'Submit Translation Correction' })).toBeVisible();
  35  | 
  36  |     // Click modal close button (×)
  37  |     await modal.locator('button.close-btn').click({ force: true });
  38  |     await expect(page.locator('.feedback-modal-overlay')).toHaveCount(0);
  39  | 
  40  |     // Re-open and submit correction
  41  |     await reportBtn.click({ force: true });
  42  |     await modal.locator('textarea').fill('मि बिल्कुल ठीक छौं।');
  43  |     await modal.getByRole('button', { name: /Submit Verified Correction/i }).click({ force: true });
  44  |     await expect(page.locator('.feedback-modal-overlay')).toHaveCount(0);
  45  | 
  46  |     // 3. Click Copy button
  47  |     const copyBtn = page.getByRole('button', { name: /📋 Copy/i });
  48  |     await expect(copyBtn).toBeVisible();
  49  |     await copyBtn.click({ force: true });
  50  | 
  51  |     // 4. Click Swap button
  52  |     const swapBtn = page.locator('button.swap-round-btn');
  53  |     await expect(swapBtn).toBeVisible();
  54  |     await swapBtn.click({ force: true });
  55  | 
  56  |     // 5. Click Clear button
  57  |     const clearBtn = page.getByRole('button', { name: 'Clear' });
  58  |     await expect(clearBtn).toBeVisible();
  59  |     await clearBtn.click({ force: true });
  60  |     await expect(textarea).toHaveValue('');
  61  |     await expect(page.locator('.translation-result-text')).toHaveCount(0);
  62  | 
  63  |     // 6. Type new text and click Translate button
  64  |     await textarea.fill('मैं गाँव में रहता हूँ।');
  65  |     const translateBtn = page.getByRole('button', { name: /अनुवाद करें · Translate/i });
  66  |     await expect(translateBtn).toBeEnabled();
  67  |     await translateBtn.click({ force: true });
  68  |     await expect(resultText).toBeVisible({ timeout: 10_000 });
  69  |   });
  70  | 
  71  |   test('Diagnostic Level Tester: filter tab buttons, single test run, and diagnostic metrics', async ({ page }) => {
  72  |     await page.goto('/#/benchmark');
  73  |     await expect(page.getByRole('heading', { name: 'Diagnostic Level Tester' })).toBeVisible();
  74  | 
  75  |     // 1. Click capability level filter buttons
  76  |     const copulaFilter = page.locator('button.level-tab-btn', { hasText: 'Level 1: Copula' });
  77  |     await expect(copulaFilter).toBeVisible();
  78  |     await copulaFilter.click({ force: true });
> 79  |     await expect(copulaFilter).toHaveClass(/active/);
      |                                ^ Error: expect(locator).toHaveClass(expected) failed
  80  | 
  81  |     const aspectFilter = page.locator('button.level-tab-btn', { hasText: 'Level 2: Aspect' });
  82  |     await aspectFilter.click({ force: true });
  83  |     await expect(aspectFilter).toHaveClass(/active/);
  84  | 
  85  |     // Return to all levels
  86  |     const allFilter = page.locator('button.level-tab-btn', { hasText: 'All Levels (18)' });
  87  |     await allFilter.click({ force: true });
  88  |     await expect(allFilter).toHaveClass(/active/);
  89  | 
  90  |     // 2. Click single test run button "▶ Run"
  91  |     const firstCard = page.locator('.benchmark-card').first();
  92  |     const runBtn = firstCard.locator('button.run-single-btn');
  93  |     await expect(runBtn).toBeVisible();
  94  |     await runBtn.click({ force: true });
  95  | 
  96  |     // Verify candidate prediction renders and status badge is updated
  97  |     await expect(firstCard.locator('.prediction-text')).toBeVisible({ timeout: 10_000 });
  98  |     await expect(firstCard.locator('.right-status')).toContainText(/PASSED|FAILED/);
  99  |   });
  100 | 
  101 |   test('Model Checkpoint Comparison: custom prompt input and comparison button', async ({ page }) => {
  102 |     await page.goto('/#/comparison-model');
  103 |     await expect(page.getByRole('heading', { name: 'Model Checkpoint Comparison' })).toBeVisible();
  104 | 
  105 |     // Type prompt and click Compare Models button
  106 |     const input = page.locator('input.comparison-input');
  107 |     await input.fill('हम कल चंबा जा रहे हैं।');
  108 |     const compareBtn = page.getByRole('button', { name: /Compare Models/i });
  109 |     await expect(compareBtn).toBeVisible();
  110 |     await compareBtn.click({ force: true });
  111 | 
  112 |     // Verify all 3 model comparison cards are present with chrF and output
  113 |     const cards = page.locator('.model-version-card');
  114 |     await expect(cards).toHaveCount(3);
  115 |     await expect(cards.first().locator('.output-text')).toBeVisible();
  116 |     await expect(cards.nth(1).locator('.output-text')).toBeVisible();
  117 |     await expect(cards.nth(2).locator('.output-text')).toBeVisible();
  118 |   });
  119 | });
  120 | 
```