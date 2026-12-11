from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SignedOut")


@_attrs_define
class SignedOut:
    """
    Attributes:
        signed_out (bool):
    """

    signed_out: bool

    def to_dict(self) -> dict[str, Any]:
        signed_out = self.signed_out

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "signed_out": signed_out,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        signed_out = d.pop("signed_out")

        signed_out = cls(
            signed_out=signed_out,
        )

        return signed_out
