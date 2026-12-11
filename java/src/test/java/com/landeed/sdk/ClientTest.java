package com.landeed.sdk;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertTrue;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.landeed.sdk.api.CatalogueApi;
import com.landeed.sdk.api.RecordsApi;
import com.landeed.sdk.model.AddressCandidate;
import com.landeed.sdk.model.DocumentRequest;
import com.landeed.sdk.model.DocumentRequestRequest;
import com.landeed.sdk.model.NeedsChoice;
import com.landeed.sdk.model.Products;
import com.landeed.sdk.model.ResolveRequest;
import com.landeed.sdk.model.ResponsePostResolve;
import com.sun.net.httpserver.HttpServer;
import java.io.IOException;
import java.io.OutputStream;
import java.net.InetSocketAddress;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

class ClientTest {
  static final String DOCUMENT_REQUEST =
      "{\"search_log_uuid\":\"5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11\",\"product\":\"PRODUCT_CODE\","
          + "\"address_id\":12345,\"fields\":{\"survey_number\":\"45/A\"},\"resolution_id\":null,"
          + "\"status\":\"processing\",\"outcome\":null,\"failure\":null,\"document\":null,"
          + "\"billing\":{\"charged\":0,\"price\":9900,\"currency\":\"INR\",\"unit\":\"paise\"},"
          + "\"created_at\":\"2026-12-11T10:00:00Z\",\"settled_at\":null}";

  static final String NEEDS_ADDRESS_CHOICE =
      "{\"resolution_id\":\"r1\",\"reader\":null,\"billing\":null,\"outcome\":\"needs_choice\","
          + "\"about\":\"address\",\"message\":\"Which village?\",\"identified\":null,"
          + "\"candidates\":[{\"label\":\"Daanta, Ajmer\",\"address_id\":42,"
          + "\"resend_with\":{\"hints\":{}}}]}";

  HttpServer server;
  String body;
  String method;
  String path;
  String query;
  String authorization;
  String requestBody;

  @BeforeEach
  void start() throws IOException {
    server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
    server.createContext(
        "/",
        exchange -> {
          method = exchange.getRequestMethod();
          path = exchange.getRequestURI().getPath();
          query = exchange.getRequestURI().getQuery();
          authorization = exchange.getRequestHeaders().getFirst("Authorization");
          requestBody = new String(exchange.getRequestBody().readAllBytes(), StandardCharsets.UTF_8);
          byte[] bytes = body.getBytes(StandardCharsets.UTF_8);
          exchange.getResponseHeaders().add("Content-Type", "application/json");
          exchange.sendResponseHeaders(200, bytes.length);
          try (OutputStream out = exchange.getResponseBody()) {
            out.write(bytes);
          }
        });
    server.start();
  }

  @AfterEach
  void stop() {
    server.stop(0);
  }

  ApiClient client() {
    ApiClient client = new ApiClient();
    client.updateBaseUri("http://127.0.0.1:" + server.getAddress().getPort() + "/developer");
    return client;
  }

  ApiClient keyedClient(String key) {
    ApiClient client = client();
    client.setRequestInterceptor(request -> request.header("Authorization", "Bearer " + key));
    return client;
  }

  @Test
  void catalogueCallsNeedNoKey() throws ApiException {
    body = "{\"products\":[]}";
    Products products = new CatalogueApi(client()).listProducts("Karnataka");

    assertEquals("GET", method);
    assertEquals("/developer/products", path);
    assertEquals("state=Karnataka", query);
    assertNull(authorization);
    assertTrue(products.getProducts().isEmpty());
  }

  @Test
  void keyedCallsSendTheKeyAsABearerToken() throws Exception {
    body = DOCUMENT_REQUEST;
    DocumentRequestRequest order =
        new DocumentRequestRequest()
            .product("PRODUCT_CODE")
            .addressId(12345L)
            .fields(Map.of("survey_number", "45/A"));
    DocumentRequest result = new RecordsApi(keyedClient("secret")).createDocumentRequest(order, null);

    assertEquals("POST", method);
    assertEquals("/developer/document-requests", path);
    assertEquals("Bearer secret", authorization);
    JsonNode sent = new ObjectMapper().readTree(requestBody);
    assertEquals("PRODUCT_CODE", sent.get("product").asText());
    assertEquals("45/A", sent.get("fields").get("survey_number").asText());

    assertEquals(DocumentRequest.StatusEnum.PROCESSING, result.getStatus());
    assertEquals("5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11", result.getSearchLogUuid().toString());
    assertEquals(12345L, result.getAddressId());
    assertEquals("45/A", result.getFields().get("survey_number"));
    assertEquals(9900L, result.getBilling().getPrice());
    assertNull(result.getDocument());
  }

  @Test
  void resolveOutcomesAndCandidatesKeepTheirShape() throws ApiException {
    body = NEEDS_ADDRESS_CHOICE;
    ResponsePostResolve response =
        new RecordsApi(keyedClient("secret")).postResolve(new ResolveRequest().text("Daanta"));

    NeedsChoice choice = response.getNeedsChoice();
    assertEquals("address", choice.getAbout());
    List<Object> candidates = choice.getCandidates();
    AddressCandidate candidate =
        JSON.getDefault().getMapper().convertValue(candidates.get(0), AddressCandidate.class);
    assertEquals(42L, candidate.getAddressId());
    assertEquals("Daanta, Ajmer", candidate.getLabel());
  }
}
