package landeed_test

import (
	"context"
	"encoding/json"
	"io"
	"net/http"
	"net/http/httptest"
	"testing"

	"github.com/Landeed/landeed-sdks/go"
)

const documentRequest = `{"search_log_uuid":"5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11","product":"PRODUCT_CODE","address_id":12345,"fields":{"survey_number":"45/A"},"resolution_id":null,"status":"processing","outcome":null,"failure":null,"document":null,"billing":{"charged":0,"price":9900,"currency":"INR","unit":"paise"},"created_at":"2026-12-11T10:00:00Z","settled_at":null}`

type recorded struct {
	method, path, query, auth, userAgent string
	body                                 []byte
}

func serve(t *testing.T, response string) (*httptest.Server, *recorded) {
	t.Helper()
	got := &recorded{}
	server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		got.method, got.path, got.query = r.Method, r.URL.Path, r.URL.RawQuery
		got.auth, got.userAgent = r.Header.Get("Authorization"), r.Header.Get("User-Agent")
		got.body, _ = io.ReadAll(r.Body)
		w.Header().Set("Content-Type", "application/json")
		_, _ = io.WriteString(w, response)
	}))
	t.Cleanup(server.Close)
	return server, got
}

func TestCatalogueCallsNeedNoKey(t *testing.T) {
	server, got := serve(t, `{"products":[]}`)
	client, err := landeed.New("", landeed.WithBaseURL(server.URL))
	if err != nil {
		t.Fatal(err)
	}
	state := "Karnataka"
	resp, err := client.ListProductsWithResponse(context.Background(), &landeed.ListProductsParams{State: &state})
	if err != nil {
		t.Fatal(err)
	}
	if got.method != http.MethodGet || got.path != "/products" || got.query != "state=Karnataka" {
		t.Errorf("sent %s %s?%s", got.method, got.path, got.query)
	}
	if got.auth != "" {
		t.Errorf("sent Authorization %q to a catalogue endpoint", got.auth)
	}
	if got.userAgent != "landeed-go/"+landeed.Version {
		t.Errorf("sent User-Agent %q", got.userAgent)
	}
	if resp.JSON200 == nil || len(resp.JSON200.Products) != 0 {
		t.Errorf("parsed %+v", resp.JSON200)
	}
}

func TestKeyedCallsSendTheKeyAsABearerToken(t *testing.T) {
	server, got := serve(t, documentRequest)
	client, err := landeed.New("secret", landeed.WithBaseURL(server.URL))
	if err != nil {
		t.Fatal(err)
	}
	var surveyNumber landeed.DocumentRequestRequest_Fields_AdditionalProperties
	if err := surveyNumber.FromDocumentRequestRequestFields0("45/A"); err != nil {
		t.Fatal(err)
	}
	addressID := 12345
	body := landeed.DocumentRequestRequest{
		Product:   "PRODUCT_CODE",
		AddressId: &addressID,
		Fields:    &map[string]*landeed.DocumentRequestRequest_Fields_AdditionalProperties{"survey_number": &surveyNumber},
	}
	resp, err := client.CreateDocumentRequestWithResponse(context.Background(), nil, body)
	if err != nil {
		t.Fatal(err)
	}

	if got.method != http.MethodPost || got.path != "/document-requests" {
		t.Errorf("sent %s %s", got.method, got.path)
	}
	if got.auth != "Bearer secret" {
		t.Errorf("sent Authorization %q", got.auth)
	}
	var sent map[string]any
	if err := json.Unmarshal(got.body, &sent); err != nil {
		t.Fatalf("sent a body that isn't JSON: %s", got.body)
	}
	if sent["product"] != "PRODUCT_CODE" || sent["address_id"] != float64(12345) {
		t.Errorf("sent %s", got.body)
	}
	if fields, _ := sent["fields"].(map[string]any); fields["survey_number"] != "45/A" {
		t.Errorf("sent fields %v", sent["fields"])
	}

	result := resp.JSON200
	if resp.StatusCode() != http.StatusOK || result == nil {
		t.Fatalf("status %d, body %s", resp.StatusCode(), resp.Body)
	}
	if result.Status != landeed.DocumentRequestStatusProcessing {
		t.Errorf("status %q", result.Status)
	}
	if result.Billing.Price != 9900 || result.Billing.Currency != landeed.RequestBillingCurrencyINR {
		t.Errorf("billing %+v", result.Billing)
	}
	if result.SearchLogUuid == nil || result.SearchLogUuid.String() != "5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11" {
		t.Errorf("search_log_uuid %v", result.SearchLogUuid)
	}
	if result.Document != nil || result.SettledAt != nil || result.CreatedAt.IsZero() {
		t.Errorf("parsed %+v", result)
	}
}

func TestTheDefaultBaseURLIsProduction(t *testing.T) {
	client, err := landeed.New("")
	if err != nil {
		t.Fatal(err)
	}
	if client.ClientInterface.(*landeed.Client).Server != landeed.DefaultBaseURL+"/" {
		t.Errorf("server %q", client.ClientInterface.(*landeed.Client).Server)
	}
}
