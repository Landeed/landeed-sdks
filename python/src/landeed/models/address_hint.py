from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AddressHint")


@_attrs_define
class AddressHint:
    """
    Attributes:
        address_id (int):
    """

    address_id: int

    def to_dict(self) -> dict[str, Any]:
        address_id = self.address_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "address_id": address_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        address_id = d.pop("address_id")

        address_hint = cls(
            address_id=address_id,
        )

        return address_hint
