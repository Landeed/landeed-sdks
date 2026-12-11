from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.document_request import DocumentRequest


T = TypeVar("T", bound="DocumentRequests")


@_attrs_define
class DocumentRequests:
    """
    Attributes:
        document_requests (list[DocumentRequest]):
    """

    document_requests: list[DocumentRequest]

    def to_dict(self) -> dict[str, Any]:
        document_requests = []
        for document_requests_item_data in self.document_requests:
            document_requests_item = document_requests_item_data.to_dict()
            document_requests.append(document_requests_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "document_requests": document_requests,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_request import DocumentRequest

        d = dict(src_dict)
        document_requests = []
        _document_requests = d.pop("document_requests")
        for document_requests_item_data in _document_requests:
            document_requests_item = DocumentRequest.from_dict(document_requests_item_data)

            document_requests.append(document_requests_item)

        document_requests = cls(
            document_requests=document_requests,
        )

        return document_requests
