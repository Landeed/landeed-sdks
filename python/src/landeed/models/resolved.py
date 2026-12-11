from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.found_address import FoundAddress
    from ..models.matched import Matched
    from ..models.reader import Reader
    from ..models.ready_request import ReadyRequest
    from ..models.resolve_billing import ResolveBilling
    from ..models.resolve_price import ResolvePrice
    from ..models.resolved_product import ResolvedProduct


T = TypeVar("T", bound="Resolved")


@_attrs_define
class Resolved:
    """
    Attributes:
        resolution_id (str):
        reader (None | Reader):
        billing (None | ResolveBilling):
        outcome (Literal['resolved']):
        product (ResolvedProduct):
        ready_request (ReadyRequest):
        address (FoundAddress | None):
        matched (list[Matched]):
        price (ResolvePrice):
        expected_minutes (int):
        other_products (list[str]):
        next_steps (list[str]):
    """

    resolution_id: str
    reader: None | Reader
    billing: None | ResolveBilling
    outcome: Literal["resolved"]
    product: ResolvedProduct
    ready_request: ReadyRequest
    address: FoundAddress | None
    matched: list[Matched]
    price: ResolvePrice
    expected_minutes: int
    other_products: list[str]
    next_steps: list[str]

    def to_dict(self) -> dict[str, Any]:
        from ..models.found_address import FoundAddress
        from ..models.reader import Reader
        from ..models.resolve_billing import ResolveBilling

        resolution_id = self.resolution_id

        reader: dict[str, Any] | None
        if isinstance(self.reader, Reader):
            reader = self.reader.to_dict()
        else:
            reader = self.reader

        billing: dict[str, Any] | None
        if isinstance(self.billing, ResolveBilling):
            billing = self.billing.to_dict()
        else:
            billing = self.billing

        outcome = self.outcome

        product = self.product.to_dict()

        ready_request = self.ready_request.to_dict()

        address: dict[str, Any] | None
        if isinstance(self.address, FoundAddress):
            address = self.address.to_dict()
        else:
            address = self.address

        matched = []
        for matched_item_data in self.matched:
            matched_item = matched_item_data.to_dict()
            matched.append(matched_item)

        price = self.price.to_dict()

        expected_minutes = self.expected_minutes

        other_products = self.other_products

        next_steps = self.next_steps

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resolution_id": resolution_id,
                "reader": reader,
                "billing": billing,
                "outcome": outcome,
                "product": product,
                "ready_request": ready_request,
                "address": address,
                "matched": matched,
                "price": price,
                "expected_minutes": expected_minutes,
                "other_products": other_products,
                "next_steps": next_steps,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.found_address import FoundAddress
        from ..models.matched import Matched
        from ..models.reader import Reader
        from ..models.ready_request import ReadyRequest
        from ..models.resolve_billing import ResolveBilling
        from ..models.resolve_price import ResolvePrice
        from ..models.resolved_product import ResolvedProduct

        d = dict(src_dict)
        resolution_id = d.pop("resolution_id")

        def _parse_reader(data: object) -> None | Reader:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reader_type_0 = Reader.from_dict(data)

                return reader_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Reader, data)

        reader = _parse_reader(d.pop("reader"))

        def _parse_billing(data: object) -> None | ResolveBilling:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                billing_type_0 = ResolveBilling.from_dict(data)

                return billing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResolveBilling, data)

        billing = _parse_billing(d.pop("billing"))

        outcome = cast(Literal["resolved"], d.pop("outcome"))
        if outcome != "resolved":
            raise ValueError(f"outcome must match const 'resolved', got '{outcome}'")

        product = ResolvedProduct.from_dict(d.pop("product"))

        ready_request = ReadyRequest.from_dict(d.pop("ready_request"))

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

        matched = []
        _matched = d.pop("matched")
        for matched_item_data in _matched:
            matched_item = Matched.from_dict(matched_item_data)

            matched.append(matched_item)

        price = ResolvePrice.from_dict(d.pop("price"))

        expected_minutes = d.pop("expected_minutes")

        other_products = cast(list[str], d.pop("other_products"))

        next_steps = cast(list[str], d.pop("next_steps"))

        resolved = cls(
            resolution_id=resolution_id,
            reader=reader,
            billing=billing,
            outcome=outcome,
            product=product,
            ready_request=ready_request,
            address=address,
            matched=matched,
            price=price,
            expected_minutes=expected_minutes,
            other_products=other_products,
            next_steps=next_steps,
        )

        return resolved
