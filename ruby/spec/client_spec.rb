require "json"

RSpec.describe "Landeed client" do
  base = "https://api.landeed.com/api/v1/developer"

  document_request = {
    "search_log_uuid" => "5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11",
    "product" => "PRODUCT_CODE",
    "address_id" => 12345,
    "fields" => {"survey_number" => "45/A"},
    "resolution_id" => nil,
    "status" => "processing",
    "outcome" => nil,
    "failure" => nil,
    "document" => nil,
    "billing" => {"charged" => 0, "price" => 9900, "currency" => "INR", "unit" => "paise"},
    "created_at" => "2026-12-11T10:00:00Z",
    "settled_at" => nil,
  }

  def client(token = nil)
    config = Landeed::Configuration.new
    config.access_token = token
    Landeed::ApiClient.new(config)
  end

  it "sends no key on catalogue calls, even when one is configured" do
    stub = stub_request(:get, "#{base}/products")
      .with(query: {"state" => "Karnataka"})
      .to_return(status: 200, body: {products: []}.to_json, headers: {"Content-Type" => "application/json"})

    products = Landeed::CatalogueApi.new(client("secret")).list_products(state: "Karnataka")

    expect(products.products).to eq([])
    expect(stub.with { |request| !request.headers.key?("Authorization") }).to have_been_requested
  end

  it "sends the key as a bearer token on keyed calls and parses the response" do
    stub = stub_request(:post, "#{base}/document-requests")
      .to_return(status: 200, body: document_request.to_json, headers: {"Content-Type" => "application/json"})

    body = Landeed::DocumentRequestRequest.new(product: "PRODUCT_CODE", address_id: 12345, fields: {"survey_number" => "45/A"})
    result = Landeed::RecordsApi.new(client("secret")).create_document_request(body)

    expect(stub.with(headers: {"Authorization" => "Bearer secret"}) { |request|
      JSON.parse(request.body)["product"] == "PRODUCT_CODE"
    }).to have_been_requested
    expect(result).to be_a(Landeed::DocumentRequest)
    expect(result.status).to eq("processing")
    expect(result.billing.price).to eq(9900)
    expect(result.document).to be_nil
  end

  it "raises ApiError with the status and body on an error response" do
    stub_request(:get, "#{base}/document-requests/missing")
      .to_return(status: 404, body: {detail: "Not found"}.to_json, headers: {"Content-Type" => "application/json"})

    expect { Landeed::RecordsApi.new(client("secret")).get_document_request("missing") }
      .to raise_error(Landeed::ApiError) { |error|
        expect(error.code).to eq(404)
        expect(error.response_body).to include("Not found")
      }
  end
end
