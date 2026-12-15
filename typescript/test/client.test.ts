import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { test } from 'node:test';

import { createDocumentRequest, listProducts } from '@landeed/sdk';
import { createClient } from '@landeed/sdk/client';

const BASE = 'https://api.landeed.com/api/v1/developer';

const DOCUMENT_REQUEST = {
  search_log_uuid: '5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11',
  product: 'PRODUCT_CODE',
  address_id: 12345,
  fields: { survey_number: '45/A' },
  resolution_id: null,
  status: 'processing',
  outcome: null,
  failure: null,
  document: null,
  billing: { charged: 0, price: 9900, currency: 'INR', unit: 'paise' },
  created_at: '2026-12-11T10:00:00Z',
  settled_at: null,
};

function mockFetch(body: unknown): { fetch: typeof fetch; calls: Request[] } {
  const calls: Request[] = [];
  const fetch = async (input: RequestInfo | URL, init?: RequestInit): Promise<Response> => {
    calls.push(new Request(input, init));
    return new Response(JSON.stringify(body), {
      status: 200,
      headers: { 'Content-Type': 'application/json' },
    });
  };
  return { fetch, calls };
}

test('catalogue calls need no key', async () => {
  const { fetch, calls } = mockFetch({ products: [] });
  const client = createClient({ baseUrl: BASE, fetch });

  const { data, error } = await listProducts({ client, query: { state: 'Karnataka' } });

  assert.equal(error, undefined);
  assert.deepEqual(data, { products: [] });
  const sent = calls.at(-1)!;
  assert.equal(sent.method, 'GET');
  assert.equal(sent.url, `${BASE}/products?state=Karnataka`);
  assert.equal(sent.headers.get('authorization'), null);
});

test('keyed calls send the key as a bearer token', async () => {
  const { fetch, calls } = mockFetch(DOCUMENT_REQUEST);
  const client = createClient({ baseUrl: BASE, auth: 'secret', fetch });

  const { data } = await createDocumentRequest({
    client,
    body: { product: 'PRODUCT_CODE', address_id: 12345, fields: { survey_number: '45/A' } },
    throwOnError: true,
  });

  const sent = calls.at(-1)!;
  assert.equal(sent.method, 'POST');
  assert.equal(sent.url, `${BASE}/document-requests`);
  assert.equal(sent.headers.get('authorization'), 'Bearer secret');
  assert.equal(sent.headers.get('content-type'), 'application/json');
  assert.equal((await sent.json()).product, 'PRODUCT_CODE');
  assert.equal(data.status, 'processing');
  assert.equal(data.billing.price, 9900);
});

test('the CommonJS build loads with require()', async () => {
  const require = createRequire(import.meta.url);
  const sdk = require('@landeed/sdk') as typeof import('@landeed/sdk');
  const { createClient: createCjsClient } = require('@landeed/sdk/client') as typeof import('@landeed/sdk/client');
  const { fetch, calls } = mockFetch({ products: [] });

  const { data } = await sdk.listProducts({ client: createCjsClient({ baseUrl: BASE, fetch }) });

  assert.deepEqual(data, { products: [] });
  assert.equal(calls.at(-1)!.url, `${BASE}/products`);
});
