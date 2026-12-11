from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.options import Options
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    product: str,
    list_: str,
    q: str | Unset = "",
    address_id: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["product"] = product

    params["list"] = list_

    params["q"] = q

    json_address_id: int | None | Unset
    if isinstance(address_id, Unset):
        json_address_id = UNSET
    else:
        json_address_id = address_id
    params["address_id"] = json_address_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/options",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | Options | None:
    if response.status_code == 200:
        response_200 = Options.from_dict(response.json())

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
) -> Response[HTTPValidationError | Options]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    product: str,
    list_: str,
    q: str | Unset = "",
    address_id: int | None | Unset = UNSET,
) -> Response[HTTPValidationError | Options]:
    """List Options

    Args:
        product (str):
        list_ (str):
        q (str | Unset):  Default: ''.
        address_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Options]
    """

    kwargs = _get_kwargs(
        product=product,
        list_=list_,
        q=q,
        address_id=address_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    product: str,
    list_: str,
    q: str | Unset = "",
    address_id: int | None | Unset = UNSET,
) -> HTTPValidationError | Options | None:
    """List Options

    Args:
        product (str):
        list_ (str):
        q (str | Unset):  Default: ''.
        address_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Options
    """

    return sync_detailed(
        client=client,
        product=product,
        list_=list_,
        q=q,
        address_id=address_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    product: str,
    list_: str,
    q: str | Unset = "",
    address_id: int | None | Unset = UNSET,
) -> Response[HTTPValidationError | Options]:
    """List Options

    Args:
        product (str):
        list_ (str):
        q (str | Unset):  Default: ''.
        address_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | Options]
    """

    kwargs = _get_kwargs(
        product=product,
        list_=list_,
        q=q,
        address_id=address_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    product: str,
    list_: str,
    q: str | Unset = "",
    address_id: int | None | Unset = UNSET,
) -> HTTPValidationError | Options | None:
    """List Options

    Args:
        product (str):
        list_ (str):
        q (str | Unset):  Default: ''.
        address_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | Options
    """

    return (
        await asyncio_detailed(
            client=client,
            product=product,
            list_=list_,
            q=q,
            address_id=address_id,
        )
    ).parsed
