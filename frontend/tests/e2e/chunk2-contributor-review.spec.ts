import { expect, test } from '@playwright/test';
import { signIn } from './helpers';

test.describe('Chunk 2: Contributor & Review Queues UX Workflows', () => {
  test.beforeEach(async ({ page }) => {
    await signIn(page);
  });

  test('05 · Today Dashboard: metrics, daily quota, tester run and queue navigation', async ({ page }) => {
    await page.goto('/dashboard');
    await expect(page.getByRole('heading', { name: /TODAY DASHBOARD/i })).toBeVisible();

    // Check daily quota gamification strip
    await expect(page.getByText(/Daily Verification Quota/i)).toBeVisible();
    await expect(page.getByText(/14 reviewed today/i)).toBeVisible();

    // Check action buttons in active workflows
    const openQueueBtn = page.getByRole('button', { name: /Open queue/i });
    await expect(openQueueBtn).toBeVisible();

    const adjudicateBtn = page.getByRole('button', { name: /Adjudicate →/i });
    await expect(adjudicateBtn).toBeVisible();

    // Click Run tester button
    const runTesterBtn = page.getByRole('button', { name: /Run tester →/i });
    await expect(runTesterBtn).toBeVisible();
    await runTesterBtn.click();
    await expect(page.locator('text=Diagnostic benchmark')).toBeVisible({ timeout: 6000 });
  });

  test('11 · My Review Queue: facets, lineage drawer, filters, and bulk actions', async ({ page }) => {
    await page.goto('/queue');
    await expect(page.getByRole('heading', { name: /Assigned Records & SLA Burn-down/i })).toBeVisible();

    // 1. Check facet tabs
    const allTab = page.getByRole('tab', { name: /All · 8/i });
    await expect(allTab).toBeVisible();
    const pairsTab = page.getByRole('tab', { name: /Sentence pairs · 5/i });
    await expect(pairsTab).toBeVisible();
    await pairsTab.click();

    // 2. Test Claim 10 More button
    const claimBtn = page.getByRole('button', { name: /\+ Claim 10 More/i });
    await expect(claimBtn).toBeVisible();
    await claimBtn.click();
    await expect(page.getByText(/records claimed/i)).toBeVisible({ timeout: 6000 });

    // 3. Test Advanced Filters Drawer
    const filterBtn = page.getByRole('button', { name: /⚙ Advanced Filters/i });
    await expect(filterBtn).toBeVisible();
    await filterBtn.click();
    await expect(page.getByText(/Advanced Filter Query Drawer/i)).toBeVisible();
    await page.getByRole('button', { name: /Apply filters/i }).click();

    // 4. Test Row Selection & Bulk Action Bar
    const selectAllCheckbox = page.getByLabel(/Select all rows in queue/i);
    await selectAllCheckbox.click();
    await expect(page.getByLabel(/Bulk actions bar/i)).toBeVisible();
    await expect(page.getByRole('button', { name: /Bulk decision →/i })).toBeVisible();
    await page.getByRole('button', { name: /Release selection/i }).click();
  });

  test('14 · Review a Record: Decision Desk, rejection modal, conflict modal, and machine checks', async ({ page }) => {
    await page.goto('/review');
    await expect(page.getByRole('heading', { name: /Bilingual Verification & Concordance/i })).toBeVisible();

    // Check Devanagari text display
    await expect(page.locator('.pair-card')).toBeVisible();
    await expect(page.getByText(/Hindi Source Input/i)).toBeVisible();

    // Decision options: Approve, Correct, Reject
    const approveBtn = page.getByRole('button', { name: /Approve \(A\)/i });
    await expect(approveBtn).toBeVisible();
    await approveBtn.click();

    // Test Flag for Adjudication modal
    const flagBtn = page.getByRole('button', { name: /Flag for Adjudication/i });
    await expect(flagBtn).toBeVisible();
    await flagBtn.click();
    await expect(page.getByText(/Flag Record for Adjudication/i)).toBeVisible();
    await page.getByRole('button', { name: 'Cancel' }).click();

    // Test Reject Modal
    const rejectBtn = page.getByRole('button', { name: /Reject \(R\)/i });
    await expect(rejectBtn).toBeVisible();
    await rejectBtn.click();
    await expect(page.getByText(/Reject Record ·/i)).toBeVisible();
    await expect(page.getByText(/Reason Code \* ▾/i)).toBeVisible();
    await page.getByRole('button', { name: 'Cancel' }).click();
  });

  test('15 · Blind Second Review: double-blind masking, independent judgment, and outcome reveal', async ({ page }) => {
    await page.goto('/blind');
    await expect(page.getByRole('heading', { name: /Double-Blind Independent Verification/i })).toBeVisible();

    // Check blind banner
    await expect(page.getByText(/Blind Review Mode Active/i)).toBeVisible();
    await expect(page.getByText(/⌘ Protected Double-Blind/i)).toBeVisible();

    // Open Blind-Safe Lineage Drawer
    const lineageBtn = page.getByRole('button', { name: /Blind-Safe Lineage/i });
    await expect(lineageBtn).toBeVisible();
    await lineageBtn.click();
    await expect(page.getByText(/Double-Blind Masking Protocol/i)).toBeVisible();
    await page.getByRole('button', { name: /Return to blind review/i }).click();

    // Submit independent decision
    const submitBtn = page.getByRole('button', { name: /Submit independent decision/i });
    await expect(submitBtn).toBeVisible();
    await submitBtn.click();

    // Verify outcome reveal state
    await expect(page.getByLabel(/Blind review consensus outcome/i)).toBeVisible({ timeout: 6000 });
    await expect(page.getByRole('button', { name: /Next Blind Record/i })).toBeVisible();
  });

  test('16 · Adjudication Desk: side-by-side diff, version selection, and authoritative ruling', async ({ page }) => {
    await page.goto('/adjudication');
    await expect(page.getByRole('heading', { name: /Authoritative Consensus Settlement/i })).toBeVisible();

    // Verify Reviewer 1 and Reviewer 2 cards
    await expect(page.getByText(/Dr. Anita Sharma/i)).toBeVisible();
    await expect(page.getByText(/Priya Rawat/i)).toBeVisible();

    // Test Choose this version button
    const chooseBtn = page.getByRole('button', { name: /Choose this version \(eJldo\)/i }).first();
    await expect(chooseBtn).toBeVisible();
    await chooseBtn.click();

    // Check Authoritative Garhwali Text
    await expect(page.getByText(/Final Authoritative Garhwali Text/i)).toBeVisible();
    await expect(page.getByRole('button', { name: /Submit Final Binding Ruling/i })).toBeVisible();
  });

  test('06 · Import Data: file preview, config, column mapping, and staging commit', async ({ page }) => {
    await page.goto('/import');
    await expect(page.getByRole('heading', { name: /Candidate Batch Ingestion & Mapping/i })).toBeVisible();

    // Check Step 1 dropzone
    await expect(page.getByText(/Drop a Candidate Dataset File Here/i)).toBeVisible();

    // Advance to Step 2: Ingestion Config
    await page.getByText(/2 · Ingestion Config/i).click();
    await expect(page.getByText(/Dataset Attribution, Dialect & Routing Configuration/i)).toBeVisible();
    await expect(page.getByText(/Corpus License Gate/i)).toBeVisible();

    // Advance to Step 3: Column Mapping
    await page.getByText(/3 · Column Mapping/i).click();
    await expect(page.getByText(/Map Incoming File Columns to Platform Schema/i)).toBeVisible();

    // Advance to Step 4: Validation & Commit
    await page.getByText(/4 · Validation & Commit/i).click();
    await expect(page.getByText(/Schema Validation Passed/i)).toBeVisible();

    // Commit rows to staging
    const commitBtn = page.getByRole('button', { name: /Import 1,198 valid rows/i });
    await expect(commitBtn).toBeVisible();
    await commitBtn.click();

    // Verify receipt state
    await expect(page.getByLabel(/Import success receipt/i)).toBeVisible();
    await expect(page.getByText(/1,198 Valid Rows Successfully Ingested/i)).toBeVisible();
    await expect(page.getByRole('button', { name: /Go to My Queue/i })).toBeVisible();
  });
});
