from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ProductUsage")


@_attrs_define
class ProductUsage:
    """
    Attributes:
        product (str):
        requests (int):
        documents (int):
        spent (int):
    """

    product: str
    requests: int
    documents: int
    spent: int

    def to_dict(self) -> dict[str, Any]:
        product = self.product

        requests = self.requests

        documents = self.documents

        spent = self.spent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product": product,
                "requests": requests,
                "documents": documents,
                "spent": spent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product = d.pop("product")

        requests = d.pop("requests")

        documents = d.pop("documents")

        spent = d.pop("spent")

        product_usage = cls(
            product=product,
            requests=requests,
            documents=documents,
            spent=spent,
        )

        return product_usage
