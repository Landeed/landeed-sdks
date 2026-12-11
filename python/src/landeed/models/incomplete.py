from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.identified import Identified
    from ..models.missing import Missing
    from ..models.reader import Reader
    from ..models.resolve_billing import ResolveBilling


T = TypeVar("T", bound="Incomplete")


@_attrs_define
class Incomplete:
    """
    Attributes:
        resolution_id (str):
        reader (None | Reader):
        billing (None | ResolveBilling):
        outcome (Literal['incomplete']):
        message (str):
        identified (Identified):
        missing (list[Missing]):
        you_can_pull_now (list[str]):
    """

    resolution_id: str
    reader: None | Reader
    billing: None | ResolveBilling
    outcome: Literal["incomplete"]
    message: str
    identified: Identified
    missing: list[Missing]
    you_can_pull_now: list[str]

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

        message = self.message

        identified = self.identified.to_dict()

        missing = []
        for missing_item_data in self.missing:
            missing_item = missing_item_data.to_dict()
            missing.append(missing_item)

        you_can_pull_now = self.you_can_pull_now

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resolution_id": resolution_id,
                "reader": reader,
                "billing": billing,
                "outcome": outcome,
                "message": message,
                "identified": identified,
                "missing": missing,
                "you_can_pull_now": you_can_pull_now,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.identified import Identified
        from ..models.missing import Missing
        from ..models.reader import Reader
        from ..models.resolve_billing import ResolveBilling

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

        outcome = cast(Literal["incomplete"], d.pop("outcome"))
        if outcome != "incomplete":
            raise ValueError(f"outcome must match const 'incomplete', got '{outcome}'")

        message = d.pop("message")

        identified = Identified.from_dict(d.pop("identified"))

        missing = []
        _missing = d.pop("missing")
        for missing_item_data in _missing:
            missing_item = Missing.from_dict(missing_item_data)

            missing.append(missing_item)

        you_can_pull_now = cast(list[str], d.pop("you_can_pull_now"))

        incomplete = cls(
            resolution_id=resolution_id,
            reader=reader,
            billing=billing,
            outcome=outcome,
            message=message,
            identified=identified,
            missing=missing,
            you_can_pull_now=you_can_pull_now,
        )

        return incomplete
