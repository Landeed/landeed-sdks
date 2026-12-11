from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Price")


@_attrs_define
class Price:
    """
    Attributes:
        amount (int):
        unit (Literal['paise']):
        currency (Literal['INR']):
        charged (str):
    """

    amount: int
    unit: Literal["paise"]
    currency: Literal["INR"]
    charged: str

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        unit = self.unit

        currency = self.currency

        charged = self.charged

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amount": amount,
                "unit": unit,
                "currency": currency,
                "charged": charged,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        amount = d.pop("amount")

        unit = cast(Literal["paise"], d.pop("unit"))
        if unit != "paise":
            raise ValueError(f"unit must match const 'paise', got '{unit}'")

        currency = cast(Literal["INR"], d.pop("currency"))
        if currency != "INR":
            raise ValueError(f"currency must match const 'INR', got '{currency}'")

        charged = d.pop("charged")

        price = cls(
            amount=amount,
            unit=unit,
            currency=currency,
            charged=charged,
        )

        return price
