from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ResolvePrice")


@_attrs_define
class ResolvePrice:
    """
    Attributes:
        document (int):
        resolve (int):
        total (int):
        unit (Literal['paise']):
        charged (str):
    """

    document: int
    resolve: int
    total: int
    unit: Literal["paise"]
    charged: str

    def to_dict(self) -> dict[str, Any]:
        document = self.document

        resolve = self.resolve

        total = self.total

        unit = self.unit

        charged = self.charged

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "document": document,
                "resolve": resolve,
                "total": total,
                "unit": unit,
                "charged": charged,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        document = d.pop("document")

        resolve = d.pop("resolve")

        total = d.pop("total")

        unit = cast(Literal["paise"], d.pop("unit"))
        if unit != "paise":
            raise ValueError(f"unit must match const 'paise', got '{unit}'")

        charged = d.pop("charged")

        resolve_price = cls(
            document=document,
            resolve=resolve,
            total=total,
            unit=unit,
            charged=charged,
        )

        return resolve_price
