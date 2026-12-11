from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ResolvedProduct")


@_attrs_define
class ResolvedProduct:
    """
    Attributes:
        code (str):
        name (str):
        why (str):
    """

    code: str
    name: str
    why: str

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        why = self.why

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "name": name,
                "why": why,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        why = d.pop("why")

        resolved_product = cls(
            code=code,
            name=name,
            why=why,
        )

        return resolved_product
