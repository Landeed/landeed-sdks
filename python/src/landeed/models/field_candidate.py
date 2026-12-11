from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.ready_request import ReadyRequest


T = TypeVar("T", bound="FieldCandidate")


@_attrs_define
class FieldCandidate:
    """
    Attributes:
        label (str):
        value (int | str):
        ready_request (ReadyRequest):
    """

    label: str
    value: int | str
    ready_request: ReadyRequest

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        value: int | str
        value = self.value

        ready_request = self.ready_request.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "label": label,
                "value": value,
                "ready_request": ready_request,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ready_request import ReadyRequest

        d = dict(src_dict)
        label = d.pop("label")

        def _parse_value(data: object) -> int | str:
            return cast(int | str, data)

        value = _parse_value(d.pop("value"))

        ready_request = ReadyRequest.from_dict(d.pop("ready_request"))

        field_candidate = cls(
            label=label,
            value=value,
            ready_request=ready_request,
        )

        return field_candidate
