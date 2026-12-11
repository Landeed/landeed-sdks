from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ResolveBilling")


@_attrs_define
class ResolveBilling:
    """
    Attributes:
        charged (int):
        unit (Literal['paise']):
        wallet_balance (int):
    """

    charged: int
    unit: Literal["paise"]
    wallet_balance: int

    def to_dict(self) -> dict[str, Any]:
        charged = self.charged

        unit = self.unit

        wallet_balance = self.wallet_balance

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "charged": charged,
                "unit": unit,
                "wallet_balance": wallet_balance,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        charged = d.pop("charged")

        unit = cast(Literal["paise"], d.pop("unit"))
        if unit != "paise":
            raise ValueError(f"unit must match const 'paise', got '{unit}'")

        wallet_balance = d.pop("wallet_balance")

        resolve_billing = cls(
            charged=charged,
            unit=unit,
            wallet_balance=wallet_balance,
        )

        return resolve_billing
