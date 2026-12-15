# Landeed Rust SDK

The official Rust client for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

```toml
[dependencies]
landeed = "1.0.0-alpha.1"
tokio = { version = "1", features = ["macros", "rt-multi-thread"] }
```

The client is async, built on [reqwest](https://docs.rs/reqwest) with rustls (no OpenSSL), and
runs on any Tokio runtime. Every type in the API is a Rust type in `landeed::types`.

## Quick start

Create an API key in your Landeed developer account, then:

```rust,no_run
use std::num::NonZeroU64;

use landeed::types::DocumentRequestStatus;
use landeed::{Client, BASE_URL};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = Client::with_token(BASE_URL, "YOUR_API_KEY")?;

    // What can be ordered, optionally for one state.
    let products = client.list_products().state("Karnataka".to_string()).send().await?;
    for product in &products.products {
        println!("{} {}", product.code, product.name);
    }

    // Order a document.
    let request = client
        .create_document_request()
        .body_map(|body| {
            body.product("PRODUCT_CODE")
                .address_id(NonZeroU64::new(12345))
                .fields([("survey_number".to_string(), Some("45/A".parse().unwrap()))])
        })
        .send()
        .await?
        .into_inner();
    println!("{}", request.status); // processing, completed or failed

    // Check on it later.
    let request = client
        .get_document_request()
        .search_log_uuid(request.search_log_uuid.expect("a new request has an id"))
        .send()
        .await?
        .into_inner();
    if request.status == DocumentRequestStatus::Completed {
        for file in request.document.iter().flat_map(|document| &document.files) {
            println!("{}", file.url);
        }
    }
    Ok(())
}
```

Each call is a builder: set its parameters, then `.send().await`. A request body is set with
`.body(...)`, or field by field with `.body_map(|body| ...)`; a required field left unset is an
`Error::InvalidRequest` from `send`, before anything goes over the network.

## Authentication

`list_products` and the other catalogue calls need no key, so `Client::new(BASE_URL)` is enough
for them. `Client::with_token(BASE_URL, token)` sends `Authorization: Bearer <token>` on every
request: your API key for the records endpoints (document requests, addresses, wallet, usage), or
a session token from `verify_login_code` for the account endpoints.

`with_token` gives requests 5 minutes, so a call that waits for a document can finish. For
anything else (proxies, timeouts, other headers), build a `reqwest::Client` yourself and pass it
to `Client::new_with_client(BASE_URL, client)`; `landeed::reqwest` is the version this crate uses.

## Responses and errors

`send()` returns a `ResponseValue<T>`, which dereferences to the parsed body; `.status()` and
`.headers()` give the rest, and `.into_inner()` takes the body. It fails with `landeed::Error`:

```rust,no_run
async fn print_usage(client: &landeed::Client) {
    match client.get_usage().days(7).send().await {
        Ok(usage) => println!("{:?}", usage.totals),
        // A status the API documents with a body: 422, with what was wrong with the request.
        Err(landeed::Error::ErrorResponse(response)) => {
            eprintln!("{}: {:?}", response.status(), response.detail)
        }
        // 401, 402, 404, 429 and other statuses the schema doesn't describe.
        Err(landeed::Error::UnexpectedResponse(response)) => eprintln!("{}", response.status()),
        Err(error) => eprintln!("{error}"),
    }
}
```

## Versioning

The crate follows [semantic versioning](https://semver.org), and its major version matches the
API's version:

- a **patch** release changes documentation or packaging only;
- a **minor** release adds endpoints, models or optional fields, so code written for `1.2` keeps
  working on `1.3`;
- a **major** release removes or renames something, or makes something required.

Releases before the first stable one are pre-releases (`1.0.0-alpha.1`, `1.0.0-alpha.2`, ...).
Cargo never picks a pre-release for a requirement like `landeed = "1"`, and `cargo add landeed`
skips them, so ask for one by its full version: `cargo add landeed@1.0.0-alpha.1`.

Depend on the major you built against, e.g. `landeed = "1.4"`. The client is generated from the
API's OpenAPI schema (`openapi.json` at the repository root) and regenerated whenever that schema
changes; the [releases](https://github.com/Landeed/landeed-sdks/releases) list what changed in
each.

## Contributing

`src/generated.rs` is generated: change `openapi.json` and run `scripts/generate.sh rust` from the
repository root (it needs
Docker and Python 3.11+), never edit it by hand. CI regenerates it and fails when the two differ.
The generator is [progenitor](https://github.com/oxidecomputer/progenitor), which reads OpenAPI
3.0, so `scripts/prepare_openapi.py` gives it a 3.0 copy of the schema. `src/lib.rs` holds the few
hand-written conveniences (`BASE_URL`, `Client::with_token`).

Bug reports about the API itself are welcome as issues here too.

## Licence

MIT, see [LICENSE](LICENSE).
