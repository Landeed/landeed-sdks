from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="FileLink")


@_attrs_define
class FileLink:
    """
    Attributes:
        url (str):
        name (str):
        expires_in_seconds (int):
    """

    url: str
    name: str
    expires_in_seconds: int

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        name = self.name

        expires_in_seconds = self.expires_in_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
                "name": name,
                "expires_in_seconds": expires_in_seconds,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        name = d.pop("name")

        expires_in_seconds = d.pop("expires_in_seconds")

        file_link = cls(
            url=url,
            name=name,
            expires_in_seconds=expires_in_seconds,
        )

        return file_link
