from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="StartingCreditOffer")


@_attrs_define
class StartingCreditOffer:
    """
    Attributes:
        amount (int):
        unit (Literal['paise']):
        covers (str):
    """

    amount: int
    unit: Literal["paise"]
    covers: str

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        unit = self.unit

        covers = self.covers

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amount": amount,
                "unit": unit,
                "covers": covers,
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

        covers = d.pop("covers")

        starting_credit_offer = cls(
            amount=amount,
            unit=unit,
            covers=covers,
        )

        return starting_credit_offer
