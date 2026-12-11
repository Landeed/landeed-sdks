from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.missing_what import MissingWhat, check_missing_what

T = TypeVar("T", bound="Missing")


@_attrs_define
class Missing:
    """
    Attributes:
        what (MissingWhat):
        kind (None | str):
        level (None | str):
        field (None | str):
        for_ (None | str):
    """

    what: MissingWhat
    kind: None | str
    level: None | str
    field: None | str
    for_: None | str

    def to_dict(self) -> dict[str, Any]:
        what: str = self.what

        kind: None | str
        kind = self.kind

        level: None | str
        level = self.level

        field: None | str
        field = self.field

        for_: None | str
        for_ = self.for_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "what": what,
                "kind": kind,
                "level": level,
                "field": field,
                "for": for_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        what = check_missing_what(d.pop("what"))

        def _parse_kind(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kind = _parse_kind(d.pop("kind"))

        def _parse_level(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        level = _parse_level(d.pop("level"))

        def _parse_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        field = _parse_field(d.pop("field"))

        def _parse_for_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        for_ = _parse_for_(d.pop("for"))

        missing = cls(
            what=what,
            kind=kind,
            level=level,
            field=field,
            for_=for_,
        )

        return missing
