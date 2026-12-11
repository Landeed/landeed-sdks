from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.account import Account


T = TypeVar("T", bound="KeyOwner")


@_attrs_define
class KeyOwner:
    """
    Attributes:
        key_prefix (str):
        label (str):
        created_at (datetime.datetime):
        developer (Account):
    """

    key_prefix: str
    label: str
    created_at: datetime.datetime
    developer: Account

    def to_dict(self) -> dict[str, Any]:
        key_prefix = self.key_prefix

        label = self.label

        created_at = self.created_at.isoformat()

        developer = self.developer.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key_prefix": key_prefix,
                "label": label,
                "created_at": created_at,
                "developer": developer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account import Account

        d = dict(src_dict)
        key_prefix = d.pop("key_prefix")

        label = d.pop("label")

        created_at = isoparse(d.pop("created_at"))

        developer = Account.from_dict(d.pop("developer"))

        key_owner = cls(
            key_prefix=key_prefix,
            label=label,
            created_at=created_at,
            developer=developer,
        )

        return key_owner
