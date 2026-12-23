import { test, expect } from '@playwright/test';

test('NorthStar health API returns healthy status', async ({ request }) => {
  const response = await request.get('/health');
  expect(response.status()).toBe(200);

  const body = await response.json();

  expect(body.status).toBe('healthy');
  expect(body.platform).toBe('NorthStar AI-QE');
});