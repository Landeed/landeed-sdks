from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.address_list import AddressList


T = TypeVar("T", bound="AddressLists")


@_attrs_define
class AddressLists:
    """
    Attributes:
        address_lists (list[AddressList]):
    """

    address_lists: list[AddressList]

    def to_dict(self) -> dict[str, Any]:
        address_lists = []
        for address_lists_item_data in self.address_lists:
            address_lists_item = address_lists_item_data.to_dict()
            address_lists.append(address_lists_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "address_lists": address_lists,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_list import AddressList

        d = dict(src_dict)
        address_lists = []
        _address_lists = d.pop("address_lists")
        for address_lists_item_data in _address_lists:
            address_lists_item = AddressList.from_dict(address_lists_item_data)

            address_lists.append(address_lists_item)

        address_lists = cls(
            address_lists=address_lists,
        )

        return address_lists
