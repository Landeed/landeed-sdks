from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.address_hint import AddressHint


T = TypeVar("T", bound="ResendHints")


@_attrs_define
class ResendHints:
    """
    Attributes:
        hints (AddressHint):
    """

    hints: AddressHint

    def to_dict(self) -> dict[str, Any]:
        hints = self.hints.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hints": hints,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_hint import AddressHint

        d = dict(src_dict)
        hints = AddressHint.from_dict(d.pop("hints"))

        resend_hints = cls(
            hints=hints,
        )

        return resend_hints
