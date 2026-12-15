# Landeed TypeScript SDK

The official TypeScript and JavaScript client for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

```bash
npm install @landeed/sdk
```

Runs on Node.js 18 or later and in browsers: it uses the platform's `fetch` and has no
runtime dependencies. It ships ES modules and CommonJS, with types for both.

## Quick start

Create an API key in your Landeed developer account, then:

```ts
import { client, createDocumentRequest, getDocumentRequest, listProducts } from '@landeed/sdk';

client.setConfig({ auth: 'YOUR_API_KEY' });

// What can be ordered, optionally for one state.
const { data: products } = await listProducts({ query: { state: 'Karnataka' }, throwOnError: true });
for (const product of products.products) {
  console.log(product.code, product.name);
}

// Order a document.
const { data: created } = await createDocumentRequest({
  body: { product: 'PRODUCT_CODE', address_id: 12345, fields: { survey_number: '45/A' } },
  throwOnError: true,
});
console.log(created.status); // processing, completed or failed

// Check on it later.
if (created.search_log_uuid) {
  const { data: request } = await getDocumentRequest({
    path: { search_log_uuid: created.search_log_uuid },
    throwOnError: true,
  });
  if (request.status === 'completed' && request.document) {
    for (const file of request.document.files) {
      console.log(file.url);
    }
  }
}
```

Every endpoint is a function named after its operation (`listProducts`, `createDocumentRequest`,
`getWallet`, ...), and every request and response body has a type of the same name as its schema
(`DocumentRequest`, `Product`, ...), all exported from `@landeed/sdk`. Every call returns a promise.

## Authentication

`listProducts` and the other catalogue calls need no key: they never send an `Authorization` header,
whether or not the client has one. Every other call sends `Authorization: Bearer <auth>`.

`client` is a shared, module-level client pointed at `https://api.landeed.com/api/v1/developer`. To use more
than one key, or another base URL, create a client per key and pass it to each call:

```ts
import { createClient } from '@landeed/sdk/client';
import { getWallet } from '@landeed/sdk';

const landeed = createClient({ baseUrl: 'https://api.landeed.com/api/v1/developer', auth: 'YOUR_API_KEY' });
const { data: wallet } = await getWallet({ client: landeed });
```

Keep API keys on your server: a key in browser code is visible to everyone who loads the page.

The account and sign-in endpoints (`getAccount`, `addKey`, `startTopUp`, ...) take a session token
instead of an API key. `auth` can be a function, which is told which scheme the call needs:

```ts
import { client } from '@landeed/sdk';

const apiKey = 'YOUR_API_KEY';
const sessionToken = 'YOUR_SESSION_TOKEN';

client.setConfig({
  auth: (scheme) => (scheme.key === 'DeveloperSession' ? sessionToken : apiKey),
});
```

## Errors

By default a call doesn't throw on an error status. It resolves to `{ data, error, request, response }`:
`data` on a 2xx, otherwise `error`, the parsed JSON body (the API's errors are
[RFC 7807](https://www.rfc-editor.org/rfc/rfc7807) problem details), and `response.status`.

```ts
import { getProduct } from '@landeed/sdk';

const { data, error, response } = await getProduct({ path: { code: 'PRODUCT_CODE' } });
if (error) {
  console.error(response?.status, error);
} else {
  console.log(data.name);
}
```

Pass `throwOnError: true` to a call, or to `client.setConfig`, to throw the parsed body instead; `data`
is then never `undefined`. A network failure is returned (or thrown) the same way.

## Versioning

The SDK follows [semantic versioning](https://semver.org), and its major version matches the
API's version:

- a **patch** release changes documentation or packaging only;
- a **minor** release adds endpoints, types or optional fields, so code written for `1.2` keeps
  working on `1.3`;
- a **major** release removes or renames something, or makes something required.

Releases before the first stable one are pre-releases (`1.0.0-alpha.1`, `1.0.0-alpha.2`, ...),
published under npm's `next` tag, so `npm install @landeed/sdk` never picks one. Install one
by asking for it: `npm install @landeed/sdk@next`, or an exact version.

Depend on the major you built against, e.g. `"@landeed/sdk": "^1.4.0"`. The client is generated
from the API's OpenAPI schema (`openapi.json` at the repository root) and regenerated whenever that
schema changes; the [releases](https://github.com/Landeed/landeed-sdks/releases) list what
changed in each.

## Contributing

The code under `src/` is generated: change `openapi.json` (or `openapi-ts.config.mjs`) and run
`npm ci` here, then `scripts/generate.sh typescript` from the repository root; never edit it by hand. CI regenerates it and fails when the two
differ. Bug reports about the API itself are welcome as issues here too.

```bash
npm ci
(cd .. && scripts/generate.sh typescript)   # regenerate src/ from the root openapi.json
npm run build         # dist/esm and dist/cjs
npm run typecheck
npm test
```

## Licence

MIT, see [LICENSE](LICENSE).
