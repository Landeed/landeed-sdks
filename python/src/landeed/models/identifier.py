from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Identifier")


@_attrs_define
class Identifier:
    """
    Attributes:
        kind (str):
        value (str):
        year (int | None):
        from_ (str):
    """

    kind: str
    value: str
    year: int | None
    from_: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        value = self.value

        year: int | None
        year = self.year

        from_ = self.from_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "value": value,
                "year": year,
                "from": from_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")

        value = d.pop("value")

        def _parse_year(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        year = _parse_year(d.pop("year"))

        from_ = d.pop("from")

        identifier = cls(
            kind=kind,
            value=value,
            year=year,
            from_=from_,
        )

        return identifier
