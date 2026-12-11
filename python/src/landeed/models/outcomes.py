from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Outcomes")


@_attrs_define
class Outcomes:
    """
    Attributes:
        processing (int):
        timed_out (int):
        not_started (int):
        found (int):
        no_record (int):
        no_file (int):
        invalid_input (int):
        handed_off (int):
        source_unavailable (int):
    """

    processing: int
    timed_out: int
    not_started: int
    found: int
    no_record: int
    no_file: int
    invalid_input: int
    handed_off: int
    source_unavailable: int

    def to_dict(self) -> dict[str, Any]:
        processing = self.processing

        timed_out = self.timed_out

        not_started = self.not_started

        found = self.found

        no_record = self.no_record

        no_file = self.no_file

        invalid_input = self.invalid_input

        handed_off = self.handed_off

        source_unavailable = self.source_unavailable

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "processing": processing,
                "timed_out": timed_out,
                "not_started": not_started,
                "found": found,
                "no_record": no_record,
                "no_file": no_file,
                "invalid_input": invalid_input,
                "handed_off": handed_off,
                "source_unavailable": source_unavailable,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        processing = d.pop("processing")

        timed_out = d.pop("timed_out")

        not_started = d.pop("not_started")

        found = d.pop("found")

        no_record = d.pop("no_record")

        no_file = d.pop("no_file")

        invalid_input = d.pop("invalid_input")

        handed_off = d.pop("handed_off")

        source_unavailable = d.pop("source_unavailable")

        outcomes = cls(
            processing=processing,
            timed_out=timed_out,
            not_started=not_started,
            found=found,
            no_record=no_record,
            no_file=no_file,
            invalid_input=invalid_input,
            handed_off=handed_off,
            source_unavailable=source_unavailable,
        )

        return outcomes
