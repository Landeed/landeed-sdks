from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ProductAddress")


@_attrs_define
class ProductAddress:
    """
    Attributes:
        list_ (str):
        level (str):
        levels (list[str]):
    """

    list_: str
    level: str
    levels: list[str]

    def to_dict(self) -> dict[str, Any]:
        list_ = self.list_

        level = self.level

        levels = self.levels

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "list": list_,
                "level": level,
                "levels": levels,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        list_ = d.pop("list")

        level = d.pop("level")

        levels = cast(list[str], d.pop("levels"))

        product_address = cls(
            list_=list_,
            level=level,
            levels=levels,
        )

        return product_address
