# Landeed Go SDK

The official Go client for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

```bash
go get github.com/Landeed/landeed-sdks/go
```

Requires Go 1.22 or later. Import it as `github.com/Landeed/landeed-sdks/go`; the package is `landeed`.

## Quick start

Create an API key in your Landeed developer account, then:

```go
package main

import (
	"context"
	"fmt"
	"log"

	"github.com/Landeed/landeed-sdks/go"
)

func main() {
	ctx := context.Background()
	client, err := landeed.New("YOUR_API_KEY")
	if err != nil {
		log.Fatal(err)
	}

	// What can be ordered, optionally for one state.
	state := "Karnataka"
	products, err := client.ListProductsWithResponse(ctx, &landeed.ListProductsParams{State: &state})
	if err != nil {
		log.Fatal(err)
	}
	if products.JSON200 == nil {
		log.Fatalf("list products: %d %s", products.StatusCode(), products.Body)
	}
	for _, product := range products.JSON200.Products {
		fmt.Println(product.Code, product.Name)
	}

	// Order a document. A field's value is a string or an integer.
	var surveyNumber landeed.DocumentRequestRequest_Fields_AdditionalProperties
	if err := surveyNumber.FromDocumentRequestRequestFields0("45/A"); err != nil {
		log.Fatal(err)
	}
	addressID := 12345
	created, err := client.CreateDocumentRequestWithResponse(ctx, nil, landeed.DocumentRequestRequest{
		Product:   "PRODUCT_CODE",
		AddressId: &addressID,
		Fields:    &map[string]*landeed.DocumentRequestRequest_Fields_AdditionalProperties{"survey_number": &surveyNumber},
	})
	if err != nil {
		log.Fatal(err)
	}
	if created.JSON200 == nil {
		log.Fatalf("create document request: %d %s", created.StatusCode(), created.Body)
	}
	fmt.Println(created.JSON200.Status) // processing, completed or failed

	// Check on it later.
	request, err := client.GetDocumentRequestWithResponse(ctx, *created.JSON200.SearchLogUuid, nil)
	if err != nil {
		log.Fatal(err)
	}
	if request.JSON200 != nil && request.JSON200.Status == landeed.DocumentRequestStatusCompleted {
		for _, file := range request.JSON200.Document.Files {
			fmt.Println(file.Url)
		}
	}
}
```

Every operation is a method on the client named after its operation, with a `WithResponse`
suffix: `ListProductsWithResponse`, `FindAddressWithResponse`, `GetWalletWithResponse`, and so on.
Optional and nullable fields are pointers.

## Authentication

`landeed.New(token)` sends `token` as `Authorization: Bearer <token>` on every request:

- **records** endpoints (addresses, options, resolve, document requests, wallet, usage, key) take
  an **API key**;
- **account** and **auth** endpoints take the **session token** a sign-in gives you;
- **catalogue** endpoints (products, address lists, pricing) need neither: `landeed.New("")`
  sends no `Authorization` header.

`New` uses `https://api.landeed.com/api/v1/developer` and accepts the generated options after its own:
`landeed.WithBaseURL(url)` for another address, `landeed.WithHTTPClient(c)` for your own
`*http.Client` (timeouts, proxies, retries), and `landeed.WithRequestEditorFn(fn)` to change every
request. `landeed.NewClientWithResponses(server, opts...)` is the generated constructor, with no
defaults.

## Errors

A method returns an `error` only when the request could not be made or its response could not
be read. An HTTP error status is not an `error`: check the response.

- `JSON200` holds the parsed body of a successful call, and is `nil` for any other status.
- `JSON422` holds the validation errors (`HTTPValidationError`) when the request's parameters or
  body were rejected.
- For every other status (an invalid key, an empty wallet, an unknown document request, ...),
  `StatusCode()` gives the status and `Body` the raw response, an
  [RFC 7807](https://www.rfc-editor.org/rfc/rfc7807) problem-details JSON document.

## Versioning

The SDK follows [semantic versioning](https://semver.org), and its major version matches the
API's version:

- a **patch** release changes documentation or packaging only;
- a **minor** release adds endpoints, models or optional fields, so code written for `1.2` keeps
  working on `1.3`;
- a **major** release removes or renames something, or makes something required.

A release is the Git tag `go/v<version>` (the module lives in the `go/` folder of this
repository); `go get` takes the version without the prefix (`@v1.0.0-alpha.1`). Releases before the first stable one are pre-releases
(`v1.0.0-alpha.1`, `v1.0.0-alpha.2`, ...). While only pre-releases exist, `go get
github.com/Landeed/landeed-sdks/go` (`@latest`) picks the newest of them; once a stable release
exists, `@latest` takes the newest stable one and skips pre-releases, which you then get only by
naming them (`@v1.1.0-alpha.1`). Go selects the version your `go.mod` names, so upgrades happen
only when you run `go get`.

A new major version from `v2` on will live at a new module path (`github.com/Landeed/landeed-sdks/go/v2`),
as Go requires. The client is generated from the API's OpenAPI schema (`openapi.json` at the
repository root) and regenerated whenever that schema changes; the
[releases](https://github.com/Landeed/landeed-sdks/go/releases) list what changed in each.

## Contributing

`client.gen.go` and `version.gen.go` are generated: change `openapi.json` (or
`oapi-codegen.yaml`) and run `scripts/generate.sh go` from the
repository root, never edit them by hand. CI regenerates them
and fails when they differ. `landeed.go` is the only hand-written code. Bug reports about the API
itself are welcome as issues here too.

## Licence

MIT, see [LICENSE](LICENSE).
