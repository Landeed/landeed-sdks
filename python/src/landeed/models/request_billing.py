from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="RequestBilling")


@_attrs_define
class RequestBilling:
    """
    Attributes:
        charged (int):
        price (int):
        currency (Literal['INR']):
        unit (Literal['paise']):
    """

    charged: int
    price: int
    currency: Literal["INR"]
    unit: Literal["paise"]

    def to_dict(self) -> dict[str, Any]:
        charged = self.charged

        price = self.price

        currency = self.currency

        unit = self.unit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "charged": charged,
                "price": price,
                "currency": currency,
                "unit": unit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        charged = d.pop("charged")

        price = d.pop("price")

        currency = cast(Literal["INR"], d.pop("currency"))
        if currency != "INR":
            raise ValueError(f"currency must match const 'INR', got '{currency}'")

        unit = cast(Literal["paise"], d.pop("unit"))
        if unit != "paise":
            raise ValueError(f"unit must match const 'paise', got '{unit}'")

        request_billing = cls(
            charged=charged,
            price=price,
            currency=currency,
            unit=unit,
        )

        return request_billing
