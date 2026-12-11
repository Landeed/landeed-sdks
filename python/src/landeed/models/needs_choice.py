from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.address_candidate import AddressCandidate
    from ..models.field_candidate import FieldCandidate
    from ..models.identified import Identified
    from ..models.reader import Reader
    from ..models.resolve_billing import ResolveBilling
    from ..models.state_candidate import StateCandidate


T = TypeVar("T", bound="NeedsChoice")


@_attrs_define
class NeedsChoice:
    """
    Attributes:
        resolution_id (str):
        reader (None | Reader):
        billing (None | ResolveBilling):
        outcome (Literal['needs_choice']):
        about (str):
        message (str):
        candidates (list[AddressCandidate] | list[FieldCandidate] | list[StateCandidate]):
        identified (Identified):
    """

    resolution_id: str
    reader: None | Reader
    billing: None | ResolveBilling
    outcome: Literal["needs_choice"]
    about: str
    message: str
    candidates: list[AddressCandidate] | list[FieldCandidate] | list[StateCandidate]
    identified: Identified

    def to_dict(self) -> dict[str, Any]:
        from ..models.reader import Reader
        from ..models.resolve_billing import ResolveBilling

        resolution_id = self.resolution_id

        reader: dict[str, Any] | None
        if isinstance(self.reader, Reader):
            reader = self.reader.to_dict()
        else:
            reader = self.reader

        billing: dict[str, Any] | None
        if isinstance(self.billing, ResolveBilling):
            billing = self.billing.to_dict()
        else:
            billing = self.billing

        outcome = self.outcome

        about = self.about

        message = self.message

        candidates: list[dict[str, Any]]
        if isinstance(self.candidates, list):
            candidates = []
            for candidates_type_0_item_data in self.candidates:
                candidates_type_0_item = candidates_type_0_item_data.to_dict()
                candidates.append(candidates_type_0_item)

        elif isinstance(self.candidates, list):
            candidates = []
            for candidates_type_1_item_data in self.candidates:
                candidates_type_1_item = candidates_type_1_item_data.to_dict()
                candidates.append(candidates_type_1_item)

        else:
            candidates = []
            for candidates_type_2_item_data in self.candidates:
                candidates_type_2_item = candidates_type_2_item_data.to_dict()
                candidates.append(candidates_type_2_item)

        identified = self.identified.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resolution_id": resolution_id,
                "reader": reader,
                "billing": billing,
                "outcome": outcome,
                "about": about,
                "message": message,
                "candidates": candidates,
                "identified": identified,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.address_candidate import AddressCandidate
        from ..models.field_candidate import FieldCandidate
        from ..models.identified import Identified
        from ..models.reader import Reader
        from ..models.resolve_billing import ResolveBilling
        from ..models.state_candidate import StateCandidate

        d = dict(src_dict)
        resolution_id = d.pop("resolution_id")

        def _parse_reader(data: object) -> None | Reader:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reader_type_0 = Reader.from_dict(data)

                return reader_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Reader, data)

        reader = _parse_reader(d.pop("reader"))

        def _parse_billing(data: object) -> None | ResolveBilling:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                billing_type_0 = ResolveBilling.from_dict(data)

                return billing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ResolveBilling, data)

        billing = _parse_billing(d.pop("billing"))

        outcome = cast(Literal["needs_choice"], d.pop("outcome"))
        if outcome != "needs_choice":
            raise ValueError(f"outcome must match const 'needs_choice', got '{outcome}'")

        about = d.pop("about")

        message = d.pop("message")

        def _parse_candidates(data: object) -> list[AddressCandidate] | list[FieldCandidate] | list[StateCandidate]:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                candidates_type_0 = []
                _candidates_type_0 = data
                for candidates_type_0_item_data in _candidates_type_0:
                    candidates_type_0_item = StateCandidate.from_dict(candidates_type_0_item_data)

                    candidates_type_0.append(candidates_type_0_item)

                return candidates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, list):
                    raise TypeError()
                candidates_type_1 = []
                _candidates_type_1 = data
                for candidates_type_1_item_data in _candidates_type_1:
                    candidates_type_1_item = AddressCandidate.from_dict(candidates_type_1_item_data)

                    candidates_type_1.append(candidates_type_1_item)

                return candidates_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            candidates_type_2 = []
            _candidates_type_2 = data
            for candidates_type_2_item_data in _candidates_type_2:
                candidates_type_2_item = FieldCandidate.from_dict(candidates_type_2_item_data)

                candidates_type_2.append(candidates_type_2_item)

            return candidates_type_2

        candidates = _parse_candidates(d.pop("candidates"))

        identified = Identified.from_dict(d.pop("identified"))

        needs_choice = cls(
            resolution_id=resolution_id,
            reader=reader,
            billing=billing,
            outcome=outcome,
            about=about,
            message=message,
            candidates=candidates,
            identified=identified,
        )

        return needs_choice
