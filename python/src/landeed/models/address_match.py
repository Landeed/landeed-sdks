from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.address_match_match import AddressMatchMatch, check_address_match_match

if TYPE_CHECKING:
    from ..models.found_address import FoundAddress


T = TypeVar("T", bound="AddressMatch")


@_attrs_define
class AddressMatch:
    """
    Attributes:
        match (AddressMatchMatch):
        address (FoundAddress | None):
        candidates (list[FoundAddress]):
        message (None | str):
    """

    match: AddressMatchMatch
    address: FoundAddress | None
    candidates: list[FoundAddress]
    message: None | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.found_address import FoundAddress

        match: str = self.match

        address: dict[str, Any] | None
        if isinstance(self.address, FoundAddress):
            address = self.address.to_dict()
        else:
            address = self.address

        candidates = []
        for candidates_item_data in self.candidates:
            candidates_item = candidates_item_data.to_dict()
            candidates.append(candidates_item)

        message: None | str
        message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "match": match,
                "address": address,
                "candidates": candidates,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.found_address import FoundAddress

        d = dict(src_dict)
        match = check_address_match_match(d.pop("match"))

        def _parse_address(data: object) -> FoundAddress | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                address_type_0 = FoundAddress.from_dict(data)

                return address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FoundAddress | None, data)

        address = _parse_address(d.pop("address"))

        candidates = []
        _candidates = d.pop("candidates")
        for candidates_item_data in _candidates:
            candidates_item = FoundAddress.from_dict(candidates_item_data)

            candidates.append(candidates_item)

        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))

        address_match = cls(
            match=match,
            address=address,
            candidates=candidates,
            message=message,
        )

        return address_match
