from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.document_request import DocumentRequest
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    search_log_uuid: UUID,
    *,
    prefer: None | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(prefer, Unset):
        headers["prefer"] = prefer

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/document-requests/{search_log_uuid}".format(
            search_log_uuid=quote(str(search_log_uuid), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DocumentRequest | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = DocumentRequest.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DocumentRequest | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    search_log_uuid: UUID,
    *,
    client: AuthenticatedClient,
    prefer: None | str | Unset = UNSET,
) -> Response[DocumentRequest | HTTPValidationError]:
    """Get Document Request

    Args:
        search_log_uuid (UUID):
        prefer (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentRequest | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        search_log_uuid=search_log_uuid,
        prefer=prefer,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    search_log_uuid: UUID,
    *,
    client: AuthenticatedClient,
    prefer: None | str | Unset = UNSET,
) -> DocumentRequest | HTTPValidationError | None:
    """Get Document Request

    Args:
        search_log_uuid (UUID):
        prefer (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentRequest | HTTPValidationError
    """

    return sync_detailed(
        search_log_uuid=search_log_uuid,
        client=client,
        prefer=prefer,
    ).parsed


async def asyncio_detailed(
    search_log_uuid: UUID,
    *,
    client: AuthenticatedClient,
    prefer: None | str | Unset = UNSET,
) -> Response[DocumentRequest | HTTPValidationError]:
    """Get Document Request

    Args:
        search_log_uuid (UUID):
        prefer (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentRequest | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        search_log_uuid=search_log_uuid,
        prefer=prefer,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    search_log_uuid: UUID,
    *,
    client: AuthenticatedClient,
    prefer: None | str | Unset = UNSET,
) -> DocumentRequest | HTTPValidationError | None:
    """Get Document Request

    Args:
        search_log_uuid (UUID):
        prefer (None | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentRequest | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            search_log_uuid=search_log_uuid,
            client=client,
            prefer=prefer,
        )
    ).parsed
