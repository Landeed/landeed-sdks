import json

import httpx
import respx

from landeed import AuthenticatedClient, Client
from landeed.api.catalogue import list_products
from landeed.api.records import create_document_request
from landeed.models import DocumentRequestRequest, DocumentRequestRequestFields

BASE = "https://api.landeed.com/api/v1/developer"

DOCUMENT_REQUEST = {
    "search_log_uuid": "5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11",
    "product": "PRODUCT_CODE",
    "address_id": 12345,
    "fields": {"survey_number": "45/A"},
    "resolution_id": None,
    "status": "processing",
    "outcome": None,
    "failure": None,
    "document": None,
    "billing": {"charged": 0, "price": 9900, "currency": "INR", "unit": "paise"},
    "created_at": "2026-12-11T10:00:00Z",
    "settled_at": None,
}


@respx.mock
def test_catalogue_calls_need_no_key() -> None:
    route = respx.get(f"{BASE}/products", params={"state": "Karnataka"}).mock(
        return_value=httpx.Response(200, json={"products": []})
    )
    products = list_products.sync(client=Client(base_url=BASE), state="Karnataka")
    assert products is not None
    assert products.products == []
    assert "authorization" not in route.calls.last.request.headers


@respx.mock
def test_keyed_calls_send_the_key_as_a_bearer_token() -> None:
    route = respx.post(f"{BASE}/document-requests").mock(return_value=httpx.Response(200, json=DOCUMENT_REQUEST))
    client = AuthenticatedClient(base_url=BASE, token="secret")
    body = DocumentRequestRequest(
        product="PRODUCT_CODE",
        address_id=12345,
        fields=DocumentRequestRequestFields.from_dict({"survey_number": "45/A"}),
    )
    result = create_document_request.sync(client=client, body=body)

    sent = route.calls.last.request
    assert sent.headers["authorization"] == "Bearer secret"
    assert json.loads(sent.content)["product"] == "PRODUCT_CODE"
    assert result is not None
    assert result.status == "processing"
    assert result.billing.price == 9900
