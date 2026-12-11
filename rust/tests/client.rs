use std::num::NonZeroU64;

use landeed::types::DocumentRequestStatus;
use landeed::Client;
use serde_json::json;
use wiremock::matchers::{header, method, path, query_param};
use wiremock::{Mock, MockServer, ResponseTemplate};

fn document_request() -> serde_json::Value {
    json!({
        "search_log_uuid": "5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11",
        "product": "PRODUCT_CODE",
        "address_id": 12345,
        "fields": {"survey_number": "45/A"},
        "resolution_id": null,
        "status": "processing",
        "outcome": null,
        "failure": null,
        "document": null,
        "billing": {"charged": 0, "price": 9900, "currency": "INR", "unit": "paise"},
        "created_at": "2026-12-11T10:00:00Z",
        "settled_at": null
    })
}

#[tokio::test]
async fn catalogue_calls_need_no_key() {
    let server = MockServer::start().await;
    Mock::given(method("GET"))
        .and(path("/products"))
        .and(query_param("state", "Karnataka"))
        .respond_with(ResponseTemplate::new(200).set_body_json(json!({"products": []})))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::new(&server.uri()).unwrap();
    let products = client
        .list_products()
        .state("Karnataka".to_string())
        .send()
        .await
        .unwrap()
        .into_inner();

    assert!(products.products.is_empty());
    let sent = server.received_requests().await.unwrap();
    assert!(!sent[0].headers.contains_key("authorization"));
}

#[tokio::test]
async fn keyed_calls_send_the_key_as_a_bearer_token() {
    let server = MockServer::start().await;
    Mock::given(method("POST"))
        .and(path("/document-requests"))
        .and(header("authorization", "Bearer secret"))
        .respond_with(ResponseTemplate::new(200).set_body_json(document_request()))
        .expect(1)
        .mount(&server)
        .await;

    let client = Client::with_token(&server.uri(), "secret").unwrap();
    let request = client
        .create_document_request()
        .body_map(|body| {
            body.product("PRODUCT_CODE")
                .address_id(NonZeroU64::new(12345))
                .fields([("survey_number".to_string(), Some("45/A".parse().unwrap()))])
        })
        .send()
        .await
        .unwrap()
        .into_inner();

    let sent = server.received_requests().await.unwrap();
    let body: serde_json::Value = serde_json::from_slice(&sent[0].body).unwrap();
    assert_eq!(body["product"], "PRODUCT_CODE");
    assert_eq!(body["fields"]["survey_number"], "45/A");
    assert_eq!(request.status, DocumentRequestStatus::Processing);
    assert_eq!(request.billing.price, 9900);
    assert_eq!(
        request.search_log_uuid.unwrap().to_string(),
        "5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11"
    );
}

#[tokio::test]
async fn an_undocumented_field_in_a_response_is_ignored() {
    let server = MockServer::start().await;
    let mut body = document_request();
    body["added_later"] = json!(true);
    Mock::given(method("GET"))
        .and(path("/document-requests/5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11"))
        .respond_with(ResponseTemplate::new(200).set_body_json(body))
        .mount(&server)
        .await;

    let client = Client::with_token(&server.uri(), "secret").unwrap();
    let request = client
        .get_document_request()
        .search_log_uuid(uuid::Uuid::parse_str("5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11").unwrap())
        .send()
        .await
        .unwrap();

    assert_eq!(request.product, "PRODUCT_CODE");
}
