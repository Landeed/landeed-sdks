using System.Net;
using System.Text;
using System.Text.Json;
using Landeed.Models;
using Xunit;

namespace Landeed.Tests;

public class ClientTests
{
    private const string DocumentRequestJson = """
        {"search_log_uuid":"5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11","product":"PRODUCT_CODE","address_id":12345,"fields":{"survey_number":"45/A"},"resolution_id":null,"status":"processing","outcome":null,"failure":null,"document":null,"billing":{"charged":0,"price":9900,"currency":"INR","unit":"paise"},"created_at":"2026-12-11T10:00:00Z","settled_at":null}
        """;

    [Fact]
    public async Task CatalogueCallsNeedNoKey()
    {
        var handler = new FakeHandler("""{"products":[]}""");
        var client = LandeedClientFactory.Create(httpClient: new HttpClient(handler));

        var products = await client.Products.GetAsync(r => r.QueryParameters.State = "Karnataka");

        Assert.NotNull(products);
        Assert.Empty(products.ProductsProp!);
        var sent = Assert.Single(handler.Requests);
        Assert.Equal(HttpMethod.Get, sent.Method);
        Assert.Equal("https://api.landeed.com/api/v1/developer/products?state=Karnataka", sent.Uri.ToString());
        Assert.Null(sent.Authorization);
    }

    [Fact]
    public async Task KeyedCallsSendTheKeyAsABearerToken()
    {
        var handler = new FakeHandler(DocumentRequestJson);
        var client = LandeedClientFactory.Create("secret", new HttpClient(handler));

        var result = await client.DocumentRequests.PostAsync(new DocumentRequestRequest
        {
            Product = "PRODUCT_CODE",
            AddressId = 12345,
            Fields = new DocumentRequestRequest_fields
            {
                AdditionalData = new Dictionary<string, object> { ["survey_number"] = "45/A" },
            },
        });

        var sent = Assert.Single(handler.Requests);
        Assert.Equal(HttpMethod.Post, sent.Method);
        Assert.Equal("https://api.landeed.com/api/v1/developer/document-requests", sent.Uri.ToString());
        Assert.Equal("Bearer secret", sent.Authorization);
        using var body = JsonDocument.Parse(sent.Body!);
        Assert.Equal("PRODUCT_CODE", body.RootElement.GetProperty("product").GetString());
        Assert.Equal(12345, body.RootElement.GetProperty("address_id").GetInt64());
        Assert.Equal("45/A", body.RootElement.GetProperty("fields").GetProperty("survey_number").GetString());

        Assert.NotNull(result);
        Assert.Equal(Guid.Parse("5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11"), result.SearchLogUuid);
        Assert.Equal(DocumentRequest_status.Processing, result.Status);
        Assert.Equal(9900, result.Billing!.Price);
        Assert.Equal("45/A", result.Fields!.AdditionalData["survey_number"]);
        Assert.Null(result.Document);
        Assert.Equal(new DateTimeOffset(2026, 12, 11, 10, 0, 0, TimeSpan.Zero), result.CreatedAt);
    }

    [Fact]
    public async Task ValidationErrorsAreThrown()
    {
        var handler = new FakeHandler(
            """{"detail":[{"loc":["body","product"],"msg":"Field required","type":"missing"}]}""",
            (HttpStatusCode)422);
        var client = LandeedClientFactory.Create("secret", new HttpClient(handler));

        var error = await Assert.ThrowsAsync<HTTPValidationError>(
            () => client.DocumentRequests.PostAsync(new DocumentRequestRequest()));

        Assert.Equal(422, error.ResponseStatusCode);
        Assert.Equal("Field required", Assert.Single(error.Detail!).Msg);
    }

    private sealed record SentRequest(HttpMethod Method, Uri Uri, string? Authorization, string? Body);

    private sealed class FakeHandler(string json, HttpStatusCode status = HttpStatusCode.OK) : HttpMessageHandler
    {
        public List<SentRequest> Requests { get; } = [];

        protected override async Task<HttpResponseMessage> SendAsync(HttpRequestMessage request, CancellationToken cancellationToken)
        {
            var body = request.Content is null ? null : await request.Content.ReadAsStringAsync(cancellationToken);
            Requests.Add(new SentRequest(
                request.Method,
                request.RequestUri!,
                request.Headers.Authorization?.ToString(),
                body));
            return new HttpResponseMessage(status)
            {
                Content = new StringContent(json, Encoding.UTF8, "application/json"),
            };
        }
    }
}
