from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

T = TypeVar("T", bound="UsageDay")


@_attrs_define
class UsageDay:
    """
    Attributes:
        spent (int):
        documents (int):
        resolves (int):
        requests (int):
        day (datetime.date):
    """

    spent: int
    documents: int
    resolves: int
    requests: int
    day: datetime.date

    def to_dict(self) -> dict[str, Any]:
        spent = self.spent

        documents = self.documents

        resolves = self.resolves

        requests = self.requests

        day = self.day.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spent": spent,
                "documents": documents,
                "resolves": resolves,
                "requests": requests,
                "day": day,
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

        day = isoparse(d.pop("day")).date()

        usage_day = cls(
            spent=spent,
            documents=documents,
            resolves=resolves,
            requests=requests,
            day=day,
        )

        return usage_day
