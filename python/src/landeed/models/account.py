from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.caps import Caps


T = TypeVar("T", bound="Account")


@_attrs_define
class Account:
    """
    Attributes:
        status (str):
        name (str):
        company (str):
        email (str):
        caps (Caps):
        created_at (datetime.datetime):
    """

    status: str
    name: str
    company: str
    email: str
    caps: Caps
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        name = self.name

        company = self.company

        email = self.email

        caps = self.caps.to_dict()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "name": name,
                "company": company,
                "email": email,
                "caps": caps,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.caps import Caps

        d = dict(src_dict)
        status = d.pop("status")

        name = d.pop("name")

        company = d.pop("company")

        email = d.pop("email")

        caps = Caps.from_dict(d.pop("caps"))

        created_at = isoparse(d.pop("created_at"))

        account = cls(
            status=status,
            name=name,
            company=company,
            email=email,
            caps=caps,
            created_at=created_at,
        )

        return account
