from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SignedUp")


@_attrs_define
class SignedUp:
    """
    Attributes:
        key (str):
        key_prefix (str):
        starting_credit (int):
        message (str):
    """

    key: str
    key_prefix: str
    starting_credit: int
    message: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        key_prefix = self.key_prefix

        starting_credit = self.starting_credit

        message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "key_prefix": key_prefix,
                "starting_credit": starting_credit,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        key_prefix = d.pop("key_prefix")

        starting_credit = d.pop("starting_credit")

        message = d.pop("message")

        signed_up = cls(
            key=key,
            key_prefix=key_prefix,
            starting_credit=starting_credit,
            message=message,
        )

        return signed_up
