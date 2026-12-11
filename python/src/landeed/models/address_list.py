from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AddressList")


@_attrs_define
class AddressList:
    """
    Attributes:
        list_ (str):
        state (str):
        level (str):
        levels (list[str]):
        products (list[str]):
    """

    list_: str
    state: str
    level: str
    levels: list[str]
    products: list[str]

    def to_dict(self) -> dict[str, Any]:
        list_ = self.list_

        state = self.state

        level = self.level

        levels = self.levels

        products = self.products

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "list": list_,
                "state": state,
                "level": level,
                "levels": levels,
                "products": products,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        list_ = d.pop("list")

        state = d.pop("state")

        level = d.pop("level")

        levels = cast(list[str], d.pop("levels"))

        products = cast(list[str], d.pop("products"))

        address_list = cls(
            list_=list_,
            state=state,
            level=level,
            levels=levels,
            products=products,
        )

        return address_list
