from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.top_up import TopUp
from ...types import Response


def _get_kwargs(
    top_up_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/account/wallet/top-ups/{top_up_id}".format(
            top_up_id=quote(str(top_up_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | TopUp | None:
    if response.status_code == 200:
        response_200 = TopUp.from_dict(response.json())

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
) -> Response[HTTPValidationError | TopUp]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    top_up_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | TopUp]:
    """Get Top Up

    Args:
        top_up_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | TopUp]
    """

    kwargs = _get_kwargs(
        top_up_id=top_up_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    top_up_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | TopUp | None:
    """Get Top Up

    Args:
        top_up_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | TopUp
    """

    return sync_detailed(
        top_up_id=top_up_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    top_up_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | TopUp]:
    """Get Top Up

    Args:
        top_up_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | TopUp]
    """

    kwargs = _get_kwargs(
        top_up_id=top_up_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    top_up_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | TopUp | None:
    """Get Top Up

    Args:
        top_up_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | TopUp
    """

    return (
        await asyncio_detailed(
            top_up_id=top_up_id,
            client=client,
        )
    ).parsed
