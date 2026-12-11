from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="FormOptions")


@_attrs_define
class FormOptions:
    """
    Attributes:
        use_cases (list[str]):
        shown_to (list[str]):
        volumes (list[str]):
        terms (str):
    """

    use_cases: list[str]
    shown_to: list[str]
    volumes: list[str]
    terms: str

    def to_dict(self) -> dict[str, Any]:
        use_cases = self.use_cases

        shown_to = self.shown_to

        volumes = self.volumes

        terms = self.terms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "use_cases": use_cases,
                "shown_to": shown_to,
                "volumes": volumes,
                "terms": terms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        use_cases = cast(list[str], d.pop("use_cases"))

        shown_to = cast(list[str], d.pop("shown_to"))

        volumes = cast(list[str], d.pop("volumes"))

        terms = d.pop("terms")

        form_options = cls(
            use_cases=use_cases,
            shown_to=shown_to,
            volumes=volumes,
            terms=terms,
        )

        return form_options
