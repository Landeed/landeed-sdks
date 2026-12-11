from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Session")


@_attrs_define
class Session:
    """
    Attributes:
        token (str):
        email (str):
    """

    token: str
    email: str

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "token": token,
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token = d.pop("token")

        email = d.pop("email")

        session = cls(
            token=token,
            email=email,
        )

        return session
