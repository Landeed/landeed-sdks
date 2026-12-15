# Landeed Java SDK

The official Java client for the [Landeed Developer API](https://web.landeed.com/developers/docs):
order Indian land records, encumbrance certificates and property documents from code.

Maven:

```xml
<dependency>
  <groupId>com.landeed</groupId>
  <artifactId>landeed-java</artifactId>
  <version>1.0.0-alpha.1</version>
</dependency>
```

Gradle:

```kotlin
implementation("com.landeed:landeed-java:1.0.0-alpha.1")
```

Requires Java 11 or later; it works from Kotlin too. HTTP goes through the JDK's own
`java.net.http.HttpClient` and JSON through Jackson, so there is no other HTTP library to pull in.
Android does not ship `java.net.http`, so the SDK does not run on Android.

## Quick start

Create an API key in your Landeed developer account, then:

```java
import com.landeed.sdk.ApiClient;
import com.landeed.sdk.ApiException;
import com.landeed.sdk.api.CatalogueApi;
import com.landeed.sdk.api.RecordsApi;
import com.landeed.sdk.model.DocumentRequest;
import com.landeed.sdk.model.DocumentRequestRequest;
import com.landeed.sdk.model.FileLink;
import com.landeed.sdk.model.Product;
import com.landeed.sdk.model.Products;
import java.util.Map;

public class QuickStart {
  public static void main(String[] args) throws ApiException {
    // Talks to https://api.landeed.com/api/v1/developer.
    ApiClient client = new ApiClient()
        .setRequestInterceptor(request -> request.header("Authorization", "Bearer YOUR_API_KEY"));
    CatalogueApi catalogue = new CatalogueApi(client);
    RecordsApi records = new RecordsApi(client);

    // What can be ordered, optionally for one state.
    Products products = catalogue.listProducts("Karnataka");
    for (Product product : products.getProducts()) {
      System.out.println(product.getCode() + " " + product.getName());
    }

    // Order a document.
    DocumentRequest request = records.createDocumentRequest(
        new DocumentRequestRequest()
            .product("PRODUCT_CODE")
            .addressId(12345L)
            .fields(Map.of("survey_number", "45/A")),
        null);
    System.out.println(request.getStatus()); // processing, completed or failed

    // Check on it later.
    request = records.getDocumentRequest(request.getSearchLogUuid(), null);
    if (request.getStatus() == DocumentRequest.StatusEnum.COMPLETED) {
      for (FileLink file : request.getDocument().getFiles()) {
        System.out.println(file.getUrl());
      }
    }
  }
}
```

The operations are grouped as in the API reference: `CatalogueApi`, `RecordsApi`, `AccountApi`
and `AuthApi`. Every model has fluent setters (`.product(...)`) and getters (`getProduct()`).
A value the API leaves untyped, such as a document request's `fields`, is an `Object` (a `String`,
`Integer` or `Long`, as the JSON had it).

### Authentication

The client sends no credentials by itself. Records endpoints take your API key as a bearer
token, which the request interceptor above adds to every request; the account and auth endpoints
take a session token the same way. The catalogue (`listProducts`, `getProduct`, `getPricing`,
`listAddressLists`) needs no key, so a plain `new ApiClient()` is enough for it.

### Concurrency

Calls block the calling thread. To run several at once, call them from your own executor, or from
a Kotlin coroutine on `Dispatchers.IO`.

### Errors, status codes and headers

A response other than 2xx throws `ApiException`, whose `getCode()`, `getResponseHeaders()` and
`getResponseBody()` hold the status, headers and raw body. A network failure throws
`ApiException` too, with code 0. Each method also has a `...WithHttpInfo` form that returns an
`ApiResponse` with `getStatusCode()`, `getHeaders()` and `getData()`:

```java
ApiResponse<DocumentRequest> response =
    records.getDocumentRequestWithHttpInfo(request.getSearchLogUuid(), null);
System.out.println(response.getStatusCode());
```

### Resolve outcomes

`postResolve` returns one of three outcomes; ask the result which one it holds:

```java
ResponsePostResolve resolved = records.postResolve(new ResolveRequest().text("Survey 45/A, Daanta, Ajmer"));
if (resolved.getActualInstance() instanceof NeedsChoice) {
  NeedsChoice choice = resolved.getNeedsChoice();
  // choice.getAbout() says what the candidates are: convert each to that model.
  for (Object candidate : choice.getCandidates()) {
    AddressCandidate address = JSON.getDefault().getMapper().convertValue(candidate, AddressCandidate.class);
    System.out.println(address.getLabel());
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
Maven and Gradle use the exact version you declare, so you get a pre-release only by naming it.
Version ranges and dynamic versions are the exception: `[1.4,2)` or `1.+` can resolve to a
pre-release such as `2.0.0-alpha.1`, so declare an exact version and update it on purpose. An
enum value the SDK doesn't know yet reads as `UNKNOWN_DEFAULT_OPEN_API` instead of failing, so a
minor release of the API doesn't break code built against an older SDK.

The client is generated from the API's OpenAPI schema (`openapi.json` at the repository root) and
regenerated whenever that schema changes; the
[releases](https://github.com/Landeed/landeed-sdks/releases) list what changed in each.

## Contributing

The code under `src/main/java` is generated: change `openapi.json` (or
`openapi-generator-java.yaml`) and run `scripts/generate.sh java` from the
repository root, never edit it by hand. CI regenerates
it and fails when the two differ. The generator runs in Docker, and `scripts/prepare_openapi.py`
rewrites two kinds of union the generator mishandles before it sees the schema. Build and test
with `mvn verify` (Java 11 or later). Bug reports about the API itself are welcome as issues here
too.

## Licence

MIT, see [LICENSE](LICENSE).
