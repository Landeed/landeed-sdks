from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="NamedPlace")


@_attrs_define
class NamedPlace:
    """
    Attributes:
        level (None | str):
        name (str):
    """

    level: None | str
    name: str

    def to_dict(self) -> dict[str, Any]:
        level: None | str
        level = self.level

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "level": level,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_level(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        level = _parse_level(d.pop("level"))

        name = d.pop("name")

        named_place = cls(
            level=level,
            name=name,
        )

        return named_place
