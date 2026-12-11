from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.top_up_status import TopUpStatus, check_top_up_status

T = TypeVar("T", bound="TopUp")


@_attrs_define
class TopUp:
    """
    Attributes:
        id (UUID):
        amount (int):
        unit (Literal['paise']):
        currency (Literal['INR']):
        status (TopUpStatus):
        created_at (datetime.datetime):
    """

    id: UUID
    amount: int
    unit: Literal["paise"]
    currency: Literal["INR"]
    status: TopUpStatus
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        amount = self.amount

        unit = self.unit

        currency = self.currency

        status: str = self.status

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "amount": amount,
                "unit": unit,
                "currency": currency,
                "status": status,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        amount = d.pop("amount")

        unit = cast(Literal["paise"], d.pop("unit"))
        if unit != "paise":
            raise ValueError(f"unit must match const 'paise', got '{unit}'")

        currency = cast(Literal["INR"], d.pop("currency"))
        if currency != "INR":
            raise ValueError(f"currency must match const 'INR', got '{currency}'")

        status = check_top_up_status(d.pop("status"))

        created_at = isoparse(d.pop("created_at"))

        top_up = cls(
            id=id,
            amount=amount,
            unit=unit,
            currency=currency,
            status=status,
            created_at=created_at,
        )

        return top_up
