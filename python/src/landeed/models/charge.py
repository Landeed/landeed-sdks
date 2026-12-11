from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.charge_kind import ChargeKind, check_charge_kind
from ..models.charge_status import ChargeStatus, check_charge_status

T = TypeVar("T", bound="Charge")


@_attrs_define
class Charge:
    """
    Attributes:
        kind (ChargeKind):
        amount (int):
        status (ChargeStatus):
        reference (None | str):
        product (None | str):
        at (datetime.datetime):
    """

    kind: ChargeKind
    amount: int
    status: ChargeStatus
    reference: None | str
    product: None | str
    at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        amount = self.amount

        status: str = self.status

        reference: None | str
        reference = self.reference

        product: None | str
        product = self.product

        at = self.at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "amount": amount,
                "status": status,
                "reference": reference,
                "product": product,
                "at": at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_charge_kind(d.pop("kind"))

        amount = d.pop("amount")

        status = check_charge_status(d.pop("status"))

        def _parse_reference(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reference = _parse_reference(d.pop("reference"))

        def _parse_product(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product = _parse_product(d.pop("product"))

        at = isoparse(d.pop("at"))

        charge = cls(
            kind=kind,
            amount=amount,
            status=status,
            reference=reference,
            product=product,
            at=at,
        )

        return charge
