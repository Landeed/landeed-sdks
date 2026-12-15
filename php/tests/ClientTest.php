<?php

namespace Landeed\Tests;

use GuzzleHttp\Client;
use GuzzleHttp\Handler\MockHandler;
use GuzzleHttp\HandlerStack;
use GuzzleHttp\Middleware;
use GuzzleHttp\Psr7\Response;
use Landeed\Api\CatalogueApi;
use Landeed\Api\RecordsApi;
use Landeed\ApiException;
use Landeed\Configuration;
use Landeed\Model\DocumentRequestRequest;
use Landeed\Model\HTTPValidationError;
use Landeed\Model\ResolveRequest;
use Landeed\Version;
use PHPUnit\Framework\TestCase;

final class ClientTest extends TestCase
{
    private const DOCUMENT_REQUEST = [
        'search_log_uuid' => '5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11',
        'product' => 'PRODUCT_CODE',
        'address_id' => 12345,
        'fields' => ['survey_number' => '45/A'],
        'resolution_id' => null,
        'status' => 'processing',
        'outcome' => null,
        'failure' => null,
        'document' => null,
        'billing' => ['charged' => 0, 'price' => 9900, 'currency' => 'INR', 'unit' => 'paise'],
        'created_at' => '2026-12-11T10:00:00Z',
        'settled_at' => null,
    ];

    /** @var array<int, array{request: \Psr\Http\Message\RequestInterface}> */
    private array $history = [];

    private function client(Response $response): Client
    {
        $stack = HandlerStack::create(new MockHandler([$response]));
        $stack->push(Middleware::history($this->history));
        return new Client(['handler' => $stack]);
    }

    private static function json(int $status, array $body): Response
    {
        return new Response($status, ['Content-Type' => 'application/json'], json_encode($body));
    }

    public function testCatalogueCallsNeedNoKey(): void
    {
        $catalogue = new CatalogueApi($this->client(self::json(200, ['products' => []])), new Configuration());

        $products = $catalogue->listProducts('Karnataka');

        $this->assertSame([], $products->getProducts());
        $sent = $this->history[0]['request'];
        $this->assertSame('https://api.landeed.com/api/v1/developer/products?state=Karnataka', (string) $sent->getUri());
        $this->assertFalse($sent->hasHeader('Authorization'));
    }

    public function testKeyedCallsSendTheKeyAsABearerToken(): void
    {
        $config = (new Configuration())->setAccessToken('secret');
        $records = new RecordsApi($this->client(self::json(200, self::DOCUMENT_REQUEST)), $config);

        $result = $records->createDocumentRequest(new DocumentRequestRequest([
            'product' => 'PRODUCT_CODE',
            'address_id' => 12345,
            'fields' => ['survey_number' => '45/A'],
        ]));

        $sent = $this->history[0]['request'];
        $this->assertSame('POST', $sent->getMethod());
        $this->assertSame('https://api.landeed.com/api/v1/developer/document-requests', (string) $sent->getUri());
        $this->assertSame('Bearer secret', $sent->getHeaderLine('Authorization'));
        $this->assertStringStartsWith('landeed-php/', $sent->getHeaderLine('User-Agent'));
        $body = json_decode((string) $sent->getBody(), true);
        $this->assertSame('PRODUCT_CODE', $body['product']);
        $this->assertSame(['survey_number' => '45/A'], $body['fields']);

        $this->assertSame('5b0e7f0c-0d8a-4a43-9a51-7f6f0b9c2a11', $result->getSearchLogUuid());
        $this->assertSame('processing', $result->getStatus());
        $this->assertSame(9900, $result->getBilling()->getPrice());
        $this->assertSame(['survey_number' => '45/A'], $result->getFields());
        $this->assertNull($result->getDocument());
        $this->assertNull($result->getSettledAt());
        $this->assertSame('2026-12-11T10:00:00+00:00', $result->getCreatedAt()->format(DATE_ATOM));
    }

    public function testAValidationErrorIsThrownWithItsParsedBody(): void
    {
        $config = (new Configuration())->setAccessToken('secret');
        $records = new RecordsApi($this->client(self::json(422, [
            'detail' => [['loc' => ['body', 'product'], 'msg' => 'Field required', 'type' => 'missing']],
        ])), $config);

        try {
            $records->createDocumentRequest(new DocumentRequestRequest(['product' => 'PRODUCT_CODE']));
            $this->fail('Expected an ApiException');
        } catch (ApiException $e) {
            $this->assertSame(422, $e->getCode());
            $error = $e->getResponseObject();
            $this->assertInstanceOf(HTTPValidationError::class, $error);
            $this->assertSame(['body', 'product'], $error->getDetail()[0]->getLoc());
            $this->assertSame('Field required', $error->getDetail()[0]->getMsg());
        }
    }

    public function testAResolveThatNeedsAChoiceListsItsCandidates(): void
    {
        $config = (new Configuration())->setAccessToken('secret');
        $records = new RecordsApi($this->client(self::json(200, [
            'resolution_id' => 'res_1',
            'reader' => null,
            'billing' => null,
            'outcome' => 'needs_choice',
            'about' => 'field',
            'message' => 'Which survey number?',
            'candidates' => [
                ['label' => 'Survey 45/A', 'value' => '45/A', 'ready_request' => self::readyRequest('45/A')],
                ['label' => 'Survey 46', 'value' => 46, 'ready_request' => self::readyRequest(46)],
            ],
            'identified' => null,
        ])), $config);

        $result = $records->postResolve(new ResolveRequest(['text' => 'Survey 45 in Hosakote']));

        $this->assertSame('needs_choice', $result->getOutcome());
        $candidates = $result->getCandidates();
        $this->assertCount(2, $candidates);
        $this->assertSame('45/A', $candidates[0]->getValue());
        $this->assertSame(46, $candidates[1]->getValue());
        $this->assertSame(['survey_number' => '45/A'], $candidates[0]->getReadyRequest()->getBody()->getFields());
    }

    private static function readyRequest(string|int $survey): array
    {
        return [
            'method' => 'POST',
            'path' => '/document-requests',
            'body' => [
                'product' => 'PRODUCT_CODE',
                'address_id' => 12345,
                'fields' => ['survey_number' => $survey],
                'resolution_id' => 'res_1',
            ],
        ];
    }

    public function testTheVersionMatchesTheVersionFile(): void
    {
        $this->assertSame(trim(file_get_contents(__DIR__ . '/../../VERSION')), Version::VERSION);
    }
}
