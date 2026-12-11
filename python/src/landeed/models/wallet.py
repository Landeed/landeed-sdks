from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.caps import Caps
    from ..models.charge import Charge
    from ..models.request_counts import RequestCounts


T = TypeVar("T", bound="Wallet")


@_attrs_define
class Wallet:
    """
    Attributes:
        balance (int):
        unit (Literal['paise']):
        currency (Literal['INR']):
        price_per_document (int):
        price_per_resolve (int):
        documents_left (int):
        charges (list[Charge]):
        document_requests (RequestCounts):
        caps (Caps):
    """

    balance: int
    unit: Literal["paise"]
    currency: Literal["INR"]
    price_per_document: int
    price_per_resolve: int
    documents_left: int
    charges: list[Charge]
    document_requests: RequestCounts
    caps: Caps

    def to_dict(self) -> dict[str, Any]:
        balance = self.balance

        unit = self.unit

        currency = self.currency

        price_per_document = self.price_per_document

        price_per_resolve = self.price_per_resolve

        documents_left = self.documents_left

        charges = []
        for charges_item_data in self.charges:
            charges_item = charges_item_data.to_dict()
            charges.append(charges_item)

        document_requests = self.document_requests.to_dict()

        caps = self.caps.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "balance": balance,
                "unit": unit,
                "currency": currency,
                "price_per_document": price_per_document,
                "price_per_resolve": price_per_resolve,
                "documents_left": documents_left,
                "charges": charges,
                "document_requests": document_requests,
                "caps": caps,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.caps import Caps
        from ..models.charge import Charge
        from ..models.request_counts import RequestCounts

        d = dict(src_dict)
        balance = d.pop("balance")

        unit = cast(Literal["paise"], d.pop("unit"))
        if unit != "paise":
            raise ValueError(f"unit must match const 'paise', got '{unit}'")

        currency = cast(Literal["INR"], d.pop("currency"))
        if currency != "INR":
            raise ValueError(f"currency must match const 'INR', got '{currency}'")

        price_per_document = d.pop("price_per_document")

        price_per_resolve = d.pop("price_per_resolve")

        documents_left = d.pop("documents_left")

        charges = []
        _charges = d.pop("charges")
        for charges_item_data in _charges:
            charges_item = Charge.from_dict(charges_item_data)

            charges.append(charges_item)

        document_requests = RequestCounts.from_dict(d.pop("document_requests"))

        caps = Caps.from_dict(d.pop("caps"))

        wallet = cls(
            balance=balance,
            unit=unit,
            currency=currency,
            price_per_document=price_per_document,
            price_per_resolve=price_per_resolve,
            documents_left=documents_left,
            charges=charges,
            document_requests=document_requests,
            caps=caps,
        )

        return wallet
