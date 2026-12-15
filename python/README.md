# Landeed Python SDK

The official Python client for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

```bash
pip install landeed
```

Requires Python 3.10 or later. The client is fully typed, and every call has a sync and an async form.

## Quick start

Create an API key in your Landeed developer account, then:

```python
from landeed import AuthenticatedClient
from landeed.api.catalogue import list_products
from landeed.api.records import create_document_request, get_document_request
from landeed.models import DocumentRequestRequest, DocumentRequestRequestFields

client = AuthenticatedClient(
    base_url="https://api.landeed.com/api/v1/developer",
    token="YOUR_API_KEY",
)

# What can be ordered, optionally for one state.
products = list_products.sync(client=client, state="Karnataka")
for product in products.products:
    print(product.code, product.name)

# Order a document.
fields = DocumentRequestRequestFields.from_dict({"survey_number": "45/A"})
request = create_document_request.sync(
    client=client,
    body=DocumentRequestRequest(product="PRODUCT_CODE", address_id=12345, fields=fields),
)
print(request.status)  # processing, completed or failed

# Check on it later.
request = get_document_request.sync(client=client, search_log_uuid=request.search_log_uuid)
if request.status == "completed":
    for file in request.document.files:
        print(file.url)
```

`list_products` and the other catalogue calls need no key. Use `Client` instead of
`AuthenticatedClient` for them.

### Async

Every endpoint module has `asyncio` and `asyncio_detailed` next to `sync` and `sync_detailed`:

```python
async with AuthenticatedClient(base_url="https://api.landeed.com/api/v1/developer", token="YOUR_API_KEY") as client:
    products = await list_products.asyncio(client=client)
```

### Status codes and headers

`sync` returns the parsed body. `sync_detailed` returns a `Response` with `status_code`,
`headers`, `content` and `parsed`. To raise on a status the API doesn't document, pass
`raise_on_unexpected_status=True` to the client.

## Versioning

The SDK follows [semantic versioning](https://semver.org), and its major version matches the
API's version:

- a **patch** release changes documentation or packaging only;
- a **minor** release adds endpoints, models or optional fields, so code written for `1.2` keeps
  working on `1.3`;
- a **major** release removes or renames something, or makes something required.

Releases before the first stable one are pre-releases (`1.0.0a1`, `1.0.0a2`, ...), which pip
installs only when asked: `pip install --pre landeed`.

Pin the major you built against, e.g. `landeed>=1.4,<2`. The client is generated from the API's
OpenAPI schema (`openapi.json` at the repository root) and regenerated whenever that schema changes;
the [releases](https://github.com/Landeed/landeed-sdks/releases) list what changed in each.

## Contributing

The code under `src/landeed` is generated: change `openapi.json` (or the generator config) and run `scripts/generate.sh python` from the
repository root, never edit it by hand. CI regenerates it and fails when the two differ.
Bug reports about the API itself are welcome as issues here too.

## Licence

MIT, see [LICENSE](LICENSE).
