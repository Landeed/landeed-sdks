from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UsageTotals")


@_attrs_define
class UsageTotals:
    """
    Attributes:
        spent (int):
        documents (int):
        resolves (int):
        requests (int):
    """

    spent: int
    documents: int
    resolves: int
    requests: int

    def to_dict(self) -> dict[str, Any]:
        spent = self.spent

        documents = self.documents

        resolves = self.resolves

        requests = self.requests

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spent": spent,
                "documents": documents,
                "resolves": resolves,
                "requests": requests,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        spent = d.pop("spent")

        documents = d.pop("documents")

        resolves = d.pop("resolves")

        requests = d.pop("requests")

        usage_totals = cls(
            spent=spent,
            documents=documents,
            resolves=resolves,
            requests=requests,
        )

        return usage_totals
