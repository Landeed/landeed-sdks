# Landeed Ruby SDK

The official Ruby client for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

```bash
gem install landeed --pre
```

or, in a Gemfile, `gem "landeed", "~> 1.0.0.alpha.1"` (see [Versioning](#versioning) for why
`--pre` is needed for now). Requires Ruby 3.1 or later.

## Quick start

Create an API key in your Landeed developer account, then:

```ruby
require "landeed"

config = Landeed::Configuration.new
config.access_token = "YOUR_API_KEY"
client = Landeed::ApiClient.new(config)

# What can be ordered, optionally for one state.
products = Landeed::CatalogueApi.new(client).list_products(state: "Karnataka")
products.products.each { |product| puts "#{product.code} #{product.name}" }

# Order a document.
records = Landeed::RecordsApi.new(client)
request = records.create_document_request(
  Landeed::DocumentRequestRequest.new(
    product: "PRODUCT_CODE",
    address_id: 12345,
    fields: {"survey_number" => "45/A"},
  ),
)
puts request.status # processing, completed or failed

# Check on it later.
request = records.get_document_request(request.search_log_uuid)
if request.status == "completed"
  request.document.files.each { |file| puts file.url }
end
```

To set the key once for the whole process instead, configure the default client and leave the
client argument out:

```ruby
Landeed.configure { |config| config.access_token = "YOUR_API_KEY" }
products = Landeed::CatalogueApi.new.list_products
```

## Authentication

The API sends `config.access_token` as `Authorization: Bearer <token>`, on the calls that need one:

- `CatalogueApi` (`list_products`, `get_product`, `list_address_lists`, `get_pricing`) needs no
  key, and none is sent even when one is configured.
- `RecordsApi` (document requests, addresses, options, wallet, usage, `get_key`) takes an API key.
- `AuthApi` and `AccountApi` (signing in, keys, top-ups) take a developer session token, returned
  by `AuthApi#verify_login_code`. Use a separate `Configuration` and `ApiClient` for it, since a
  client holds one token.

## Errors

A response with a status outside 2xx raises `Landeed::ApiError`, with the status in `code`, the
headers in `response_headers` and the raw body in `response_body`:

```ruby
begin
  records.get_document_request("5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11")
rescue Landeed::ApiError => error
  warn "#{error.code}: #{error.response_body}"
end
```

Every call also has a `*_with_http_info` form, which returns `[data, status_code, headers]`.

## Versioning

The SDK follows [semantic versioning](https://semver.org), and its major version matches the
API's version:

- a **patch** release changes documentation or packaging only;
- a **minor** release adds endpoints, models or optional fields, so code written for `1.2` keeps
  working on `1.3`;
- a **major** release removes or renames something, or makes something required.

Releases before the first stable one are pre-releases (`1.0.0.alpha.1`, `1.0.0.alpha.2`, ...),
which RubyGems installs only when asked: `gem install landeed --pre`, or a Gemfile requirement
that names a pre-release, such as `"~> 1.0.0.alpha.1"`. A plain `gem install landeed` or
`gem "landeed"` skips them.

Pin the major you built against, e.g. `gem "landeed", "~> 1.4"`. The client is generated from the
API's OpenAPI schema (`openapi.json` at the repository root) and regenerated whenever that schema
changes; the [releases](https://github.com/Landeed/landeed-sdks/releases) list what changed in
each.

## Contributing

The code under `lib/` is generated: change `openapi.json` and run `scripts/generate.sh ruby` from the
repository root (it needs
Docker), never edit it by hand. CI regenerates it and fails when the two differ. Run the tests
with `bundle install && bundle exec rspec`. Bug reports about the API itself are welcome as issues
here too.

## Licence

MIT, see [LICENSE](LICENSE).
