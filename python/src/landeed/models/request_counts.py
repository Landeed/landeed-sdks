from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RequestCounts")


@_attrs_define
class RequestCounts:
    """
    Attributes:
        this_hour (int):
        today (int):
    """

    this_hour: int
    today: int

    def to_dict(self) -> dict[str, Any]:
        this_hour = self.this_hour

        today = self.today

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "this_hour": this_hour,
                "today": today,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        this_hour = d.pop("this_hour")

        today = d.pop("today")

        request_counts = cls(
            this_hour=this_hour,
            today=today,
        )

        return request_counts
