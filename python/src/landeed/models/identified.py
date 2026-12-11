from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.found_address import FoundAddress
    from ..models.identifier import Identifier
    from ..models.named_place import NamedPlace


T = TypeVar("T", bound="Identified")


@_attrs_define
class Identified:
    """
    Attributes:
        state (None | str):
        identifiers (list[Identifier]):
        places (list[NamedPlace]):
        product (None | str):
        address (FoundAddress | None):
    """

    state: None | str
    identifiers: list[Identifier]
    places: list[NamedPlace]
    product: None | str
    address: FoundAddress | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.found_address import FoundAddress

        state: None | str
        state = self.state

        identifiers = []
        for identifiers_item_data in self.identifiers:
            identifiers_item = identifiers_item_data.to_dict()
            identifiers.append(identifiers_item)

        places = []
        for places_item_data in self.places:
            places_item = places_item_data.to_dict()
            places.append(places_item)

        product: None | str
        product = self.product

        address: dict[str, Any] | None
        if isinstance(self.address, FoundAddress):
            address = self.address.to_dict()
        else:
            address = self.address

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "state": state,
                "identifiers": identifiers,
                "places": places,
                "product": product,
                "address": address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.found_address import FoundAddress
        from ..models.identifier import Identifier
        from ..models.named_place import NamedPlace

        d = dict(src_dict)

        def _parse_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        state = _parse_state(d.pop("state"))

        identifiers = []
        _identifiers = d.pop("identifiers")
        for identifiers_item_data in _identifiers:
            identifiers_item = Identifier.from_dict(identifiers_item_data)

            identifiers.append(identifiers_item)

        places = []
        _places = d.pop("places")
        for places_item_data in _places:
            places_item = NamedPlace.from_dict(places_item_data)

            places.append(places_item)

        def _parse_product(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product = _parse_product(d.pop("product"))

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

        identified = cls(
            state=state,
            identifiers=identifiers,
            places=places,
            product=product,
            address=address,
        )

        return identified
