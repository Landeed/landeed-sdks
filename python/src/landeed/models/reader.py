from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.reader_used import ReaderUsed, check_reader_used

T = TypeVar("T", bound="Reader")


@_attrs_define
class Reader:
    """
    Attributes:
        used (ReaderUsed):
        model (None | str):
        changed_answer (bool | None):
    """

    used: ReaderUsed
    model: None | str
    changed_answer: bool | None

    def to_dict(self) -> dict[str, Any]:
        used: str = self.used

        model: None | str
        model = self.model

        changed_answer: bool | None
        changed_answer = self.changed_answer

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "used": used,
                "model": model,
                "changed_answer": changed_answer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        used = check_reader_used(d.pop("used"))

        def _parse_model(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        model = _parse_model(d.pop("model"))

        def _parse_changed_answer(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        changed_answer = _parse_changed_answer(d.pop("changed_answer"))

        reader = cls(
            used=used,
            model=model,
            changed_answer=changed_answer,
        )

        return reader
