from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.resend_hints import ResendHints


T = TypeVar("T", bound="AddressCandidate")


@_attrs_define
class AddressCandidate:
    """
    Attributes:
        label (str):
        address_id (int):
        resend_with (ResendHints):
    """

    label: str
    address_id: int
    resend_with: ResendHints

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        address_id = self.address_id

        resend_with = self.resend_with.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "label": label,
                "address_id": address_id,
                "resend_with": resend_with,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resend_hints import ResendHints

        d = dict(src_dict)
        label = d.pop("label")

        address_id = d.pop("address_id")

        resend_with = ResendHints.from_dict(d.pop("resend_with"))

        address_candidate = cls(
            label=label,
            address_id=address_id,
            resend_with=resend_with,
        )

        return address_candidate
