from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.resend_state import ResendState


T = TypeVar("T", bound="StateCandidate")


@_attrs_define
class StateCandidate:
    """
    Attributes:
        label (str):
        state (str):
        resend_with (ResendState):
    """

    label: str
    state: str
    resend_with: ResendState

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        state = self.state

        resend_with = self.resend_with.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "label": label,
                "state": state,
                "resend_with": resend_with,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.resend_state import ResendState

        d = dict(src_dict)
        label = d.pop("label")

        state = d.pop("state")

        resend_with = ResendState.from_dict(d.pop("resend_with"))

        state_candidate = cls(
            label=label,
            state=state,
            resend_with=resend_with,
        )

        return state_candidate
