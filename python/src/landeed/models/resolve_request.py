from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resolve_hints import ResolveHints


T = TypeVar("T", bound="ResolveRequest")


@_attrs_define
class ResolveRequest:
    """
    Attributes:
        text (str):
        state (None | str | Unset):
        document (None | str | Unset):
        hints (ResolveHints | Unset):
    """

    text: str
    state: None | str | Unset = UNSET
    document: None | str | Unset = UNSET
    hints: ResolveHints | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        document: None | str | Unset
        if isinstance(self.document, Unset):
            document = UNSET
        else:
            document = self.document

        hints: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hints, Unset):
            hints = self.hints.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
            }
        )
        if state is not UNSET:
            field_dict["state"] = state
        if document is not UNSET:
            field_dict["document"] = document
        if hints is not UNSET:
            field_dict["hints"] = hints

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resolve_hints import ResolveHints

        d = dict(src_dict)
        text = d.pop("text")

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_document(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        document = _parse_document(d.pop("document", UNSET))

        _hints = d.pop("hints", UNSET)
        hints: ResolveHints | Unset
        if isinstance(_hints, Unset):
            hints = UNSET
        else:
            hints = ResolveHints.from_dict(_hints)

        resolve_request = cls(
            text=text,
            state=state,
            document=document,
            hints=hints,
        )

        return resolve_request
