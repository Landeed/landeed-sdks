# Landeed PHP SDK

The official PHP client for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

```bash
composer require landeed/landeed-php
```

Requires PHP 8.1 or later, with the `curl`, `json` and `mbstring` extensions. HTTP goes through
[Guzzle 7](https://docs.guzzlephp.org).

## Quick start

Create an API key in your Landeed developer account, then:

```php
<?php

require 'vendor/autoload.php';

use GuzzleHttp\Client;
use Landeed\Api\CatalogueApi;
use Landeed\Api\RecordsApi;
use Landeed\Configuration;
use Landeed\Model\DocumentRequestRequest;

$http = new Client();
$config = (new Configuration())->setAccessToken('YOUR_API_KEY');
$catalogue = new CatalogueApi($http, $config);
$records = new RecordsApi($http, $config);

// What can be ordered, optionally for one state.
foreach ($catalogue->listProducts('Karnataka')->getProducts() as $product) {
    echo $product->getCode(), ' ', $product->getName(), PHP_EOL;
}

// Order a document.
$request = $records->createDocumentRequest(new DocumentRequestRequest([
    'product' => 'PRODUCT_CODE',
    'address_id' => 12345,
    'fields' => ['survey_number' => '45/A'],
]));
echo $request->getStatus(), PHP_EOL; // processing, completed or failed

// Check on it later.
$request = $records->getDocumentRequest($request->getSearchLogUuid());
if ($request->getStatus() === 'completed') {
    foreach ($request->getDocument()->getFiles() as $file) {
        echo $file->getUrl(), PHP_EOL;
    }
}
```

The API classes follow the API's sections: `CatalogueApi`, `RecordsApi`, `AccountApi` and
`AuthApi`, with one method per endpoint (`listProducts`, `createDocumentRequest`, ...). Each method
also has a `...WithHttpInfo` form that returns `[$body, $statusCode, $headers]`, and `...Async`
forms that return Guzzle promises. Request and response bodies are model classes under
`Landeed\Model`, with a getter and setter per field; a model built from an array, as above, takes
the API's field names.

## Authentication

- **Catalogue** calls (`listProducts`, `getProduct`, `listAddressLists`, `getPricing`) need no key;
  `new CatalogueApi($http, new Configuration())` is enough.
- **Records** calls (`RecordsApi`) take your API key as a bearer token:
  `(new Configuration())->setAccessToken('YOUR_API_KEY')`.
- **Account** calls (`AccountApi`, and `AuthApi` after `sendLoginCode`) take a session token, which
  is also a bearer token. `sendLoginCode` emails a code and returns a token for `verifyLoginCode`,
  which returns the session token:

```php
use Landeed\Api\AccountApi;
use Landeed\Api\AuthApi;
use Landeed\Model\LoginCodeRequest;
use Landeed\Model\VerifyLoginRequest;

$sent = (new AuthApi($http, new Configuration()))
    ->sendLoginCode(new LoginCodeRequest(['email' => 'you@example.com']));
$session = (new AuthApi($http, (new Configuration())->setAccessToken($sent->getToken())))
    ->verifyLoginCode(new VerifyLoginRequest(['code' => '123456']));
$account = new AccountApi($http, (new Configuration())->setAccessToken($session->getToken()));
```

To point the client somewhere other than `https://api.landeed.com/api/v1/developer`, call
`$config->setHost(...)`.

## Errors

A response outside 2xx throws `Landeed\ApiException`. `getCode()` is the HTTP status,
`getResponseBody()` the raw body and `getResponseHeaders()` the headers. For a 422, when the
request didn't validate, `getResponseObject()` is the parsed `HTTPValidationError`:

```php
use Landeed\ApiException;

try {
    $records->createDocumentRequest(new DocumentRequestRequest(['product' => 'PRODUCT_CODE']));
} catch (ApiException $e) {
    echo $e->getCode(), ' ', $e->getResponseBody(), PHP_EOL;
    if ($e->getCode() === 422) {
        foreach ($e->getResponseObject()->getDetail() as $error) {
            echo implode('.', $error->getLoc()), ': ', $error->getMsg(), PHP_EOL;
        }
    }
}
```

## Versioning

The SDK follows [semantic versioning](https://semver.org), and its major version matches the
API's version:

- a **patch** release changes documentation or packaging only;
- a **minor** release adds endpoints, models or optional fields, so code written for `1.2` keeps
  working on `1.3`;
- a **major** release removes or renames something, or makes something required.

Releases before the first stable one are pre-releases (`1.0.0-alpha.1`, `1.0.0-alpha.2`, ...).
Composer's default `minimum-stability` is `stable`, so it skips them unless asked for one:
`composer require landeed/landeed-php:^1.0@alpha`, or set `"minimum-stability": "alpha"` with
`"prefer-stable": true` in your `composer.json`.

Pin the major you built against, e.g. `"landeed/landeed-php": "^1.4"`. The version in use is
`Landeed\Version::VERSION`. The client is generated from the API's OpenAPI schema (`openapi.json`
at the repository root) and regenerated whenever that schema changes; the
[releases](https://github.com/Landeed/landeed-sdks/releases) list what changed in each.

## Contributing

The code under `lib/` is generated: change `openapi.json` (or `scripts/prepare_openapi.py`, which
adapts it for the generator) and run `scripts/generate.sh php` from the
repository root, never edit it by hand. Generating needs
Docker and Python 3. CI regenerates it and fails when the two differ. Bug reports about the API
itself are welcome as issues here too.

## Licence

MIT, see [LICENSE](LICENSE).
