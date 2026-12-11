from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="Matched")


@_attrs_define
class Matched:
    """
    Attributes:
        from_ (str):
        to (str):
        level (None | str):
        how (str):
    """

    from_: str
    to: str
    level: None | str
    how: str

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        level: None | str
        level = self.level

        how = self.how

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "from": from_,
                "to": to,
                "level": level,
                "how": how,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ = d.pop("from")

        to = d.pop("to")

        def _parse_level(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        level = _parse_level(d.pop("level"))

        how = d.pop("how")

        matched = cls(
            from_=from_,
            to=to,
            level=level,
            how=how,
        )

        return matched
