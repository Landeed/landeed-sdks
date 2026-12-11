from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NewKey")


@_attrs_define
class NewKey:
    """
    Attributes:
        key (str):
        key_prefix (str):
    """

    key: str
    key_prefix: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        key_prefix = self.key_prefix

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "key_prefix": key_prefix,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        key_prefix = d.pop("key_prefix")

        new_key = cls(
            key=key,
            key_prefix=key_prefix,
        )

        return new_key
