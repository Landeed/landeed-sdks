from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Caps")


@_attrs_define
class Caps:
    """
    Attributes:
        pulls_per_hour (int):
        pulls_per_day (int):
    """

    pulls_per_hour: int
    pulls_per_day: int

    def to_dict(self) -> dict[str, Any]:
        pulls_per_hour = self.pulls_per_hour

        pulls_per_day = self.pulls_per_day

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pulls_per_hour": pulls_per_hour,
                "pulls_per_day": pulls_per_day,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pulls_per_hour = d.pop("pulls_per_hour")

        pulls_per_day = d.pop("pulls_per_day")

        caps = cls(
            pulls_per_hour=pulls_per_hour,
            pulls_per_day=pulls_per_day,
        )

        return caps
