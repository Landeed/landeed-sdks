from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CodeSent")


@_attrs_define
class CodeSent:
    """
    Attributes:
        email (str):
        token (str):
        message (str):
    """

    email: str
    token: str
    message: str

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        token = self.token

        message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "token": token,
                "message": message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        token = d.pop("token")

        message = d.pop("message")

        code_sent = cls(
            email=email,
            token=token,
            message=message,
        )

        return code_sent
