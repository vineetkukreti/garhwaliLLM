import { expect, test, Page } from '@playwright/test';

const protectedRoutes = [
  'dashboard', 'playground', 'benchmark', 'comparison-model', 'annotate',
  'explorer', 'sources', 'queue', 'review', 'lexicon', 'morphology', 'grammar',
  'blind', 'comparison', 'adjudication', 'audit', 'voice', 'vision', 'copilot',
  'analytics', 'import', 'users', 'taxonomy', 'release', 'apikeys', 'settings',
  'preferences',
];

async function signIn(page: Page) {
  await page.goto('/#/login');
  await page.getByLabel('Email address').fill('tester@kafal-ai.local');
  await page.getByLabel('Password').fill('browser-test');
  await page.getByRole('button', { name: /Sign in to workspace/i }).click();
  await expect(page).toHaveURL(/#\/dashboard$/);
  await expect(page.locator('.sidebar')).toBeVisible();
}

test('public landing is shell-free and private URL is guarded', async ({ page }) => {
  await page.goto('/');
  await page.evaluate(() => sessionStorage.clear());
  await page.goto('/');
  await expect(page.locator('.lp-root')).toBeVisible();
  await expect(page.locator('.sidebar')).toHaveCount(0);
  await page.goto('/#/adjudication');
  await expect(page).toHaveURL(/#\/login$/);
  await expect(page.getByRole('heading', { name: 'Welcome back' })).toBeVisible();
});

test('all protected routes render without browser exceptions', async ({ page }) => {
  const errors: string[] = [];
  const failedResponses: string[] = [];
  page.on('pageerror', error => errors.push(error.message));
  page.on('response', response => {
    if (response.status() >= 400 && new URL(response.url()).origin === new URL(page.url() || 'http://localhost:5174').origin) {
      failedResponses.push(`${response.status()} ${response.url()}`);
    }
  });
  await signIn(page);
  for (const route of protectedRoutes) {
    await page.goto(`/#/${route}`);
    await expect(page.locator('.main-content')).toBeVisible();
    await expect(page.locator('.main-content')).not.toBeEmpty();
    await expect(page).toHaveURL(new RegExp(`#/${route}$`));
  }
  expect(errors).toEqual([]);
  expect(failedResponses).toEqual([]);
});

test('import wizard does not claim validation before a file is selected', async ({ page }) => {
  await signIn(page);
  await page.goto('/#/import');
  await expect(page.getByRole('button', { name: /Continue/ })).toBeDisabled();
});

test('frontend proxy reaches backend and Mongo-backed UI state', async ({ page, request }) => {
  await signIn(page);
  const health = await request.get('/v1/persistence/health');
  expect(health.ok()).toBeTruthy();
  expect(await health.json()).toMatchObject({ status: 'connected', database: 'garhwali_mt_platform' });
  await page.goto('/#/grammar');
  await expect.poll(async () => {
    const response = await request.get('/v1/platform/ui-state/vineet-local/navigation');
    return (await response.json()).state?.last_route;
  }).toBe('grammar');
});

test('login validation and sign-out work', async ({ page }) => {
  await page.goto('/#/login');
  await page.getByRole('button', { name: /Sign in to workspace/i }).click();
  await expect(page.getByRole('alert')).toContainText('Enter your email and password');
  await signIn(page);
  await page.getByRole('button', { name: 'Sign out' }).click();
  await expect(page).toHaveURL(/#\/portal$/);
  await expect(page.locator('.sidebar')).toHaveCount(0);
});

test('mobile authenticated navigation opens and closes', async ({ page, isMobile }) => {
  test.skip(!isMobile, 'mobile project only');
  await signIn(page);
  await page.getByRole('button', { name: 'Open sidebar menu' }).click();
  await expect(page.locator('.sidebar')).toHaveClass(/mobile-open/);
  await page.locator('.sidebar').getByRole('button', { name: /Review Queue/ }).click();
  await expect(page).toHaveURL(/#\/queue$/);
  await expect(page.locator('.sidebar')).not.toHaveClass(/mobile-open/);
});
