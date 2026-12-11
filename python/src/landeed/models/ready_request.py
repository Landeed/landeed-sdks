from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.ready_request_body import ReadyRequestBody


T = TypeVar("T", bound="ReadyRequest")


@_attrs_define
class ReadyRequest:
    """
    Attributes:
        method (Literal['POST']):
        path (str):
        body (ReadyRequestBody):
    """

    method: Literal["POST"]
    path: str
    body: ReadyRequestBody

    def to_dict(self) -> dict[str, Any]:
        method = self.method

        path = self.path

        body = self.body.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
                "path": path,
                "body": body,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ready_request_body import ReadyRequestBody

        d = dict(src_dict)
        method = cast(Literal["POST"], d.pop("method"))
        if method != "POST":
            raise ValueError(f"method must match const 'POST', got '{method}'")

        path = d.pop("path")

        body = ReadyRequestBody.from_dict(d.pop("body"))

        ready_request = cls(
            method=method,
            path=path,
            body=body,
        )

        return ready_request
