from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="FoundAddress")


@_attrs_define
class FoundAddress:
    """
    Attributes:
        address_id (int):
        display (None | str):
        list_ (str):
        level (str):
    """

    address_id: int
    display: None | str
    list_: str
    level: str

    def to_dict(self) -> dict[str, Any]:
        address_id = self.address_id

        display: None | str
        display = self.display

        list_ = self.list_

        level = self.level

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "address_id": address_id,
                "display": display,
                "list": list_,
                "level": level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address_id = d.pop("address_id")

        def _parse_display(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display = _parse_display(d.pop("display"))

        list_ = d.pop("list")

        level = d.pop("level")

        found_address = cls(
            address_id=address_id,
            display=display,
            list_=list_,
            level=level,
        )

        return found_address
