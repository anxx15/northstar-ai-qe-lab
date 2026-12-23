import { test, expect } from '@playwright/test';

test('NorthStar API documentation opens successfully', async ({ page }) => {
    await page.goto('/docs');

    await expect(page).toHaveTitle(/NorthStar AI-QE Platform API/);
});