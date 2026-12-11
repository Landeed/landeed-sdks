from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SignupRequest")


@_attrs_define
class SignupRequest:
    """
    Attributes:
        name (str | Unset):  Default: ''.
        role (str | Unset):  Default: ''.
        company (str | Unset):  Default: ''.
        phone (str | Unset):  Default: ''.
        website (str | Unset):  Default: ''.
        use_case (str | Unset):  Default: ''.
        shown_to (str | Unset):  Default: ''.
        volume (str | Unset):  Default: ''.
        description (str | Unset):  Default: ''.
        terms (bool | Unset):  Default: False.
    """

    name: str | Unset = ""
    role: str | Unset = ""
    company: str | Unset = ""
    phone: str | Unset = ""
    website: str | Unset = ""
    use_case: str | Unset = ""
    shown_to: str | Unset = ""
    volume: str | Unset = ""
    description: str | Unset = ""
    terms: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role = self.role

        company = self.company

        phone = self.phone

        website = self.website

        use_case = self.use_case

        shown_to = self.shown_to

        volume = self.volume

        description = self.description

        terms = self.terms

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if role is not UNSET:
            field_dict["role"] = role
        if company is not UNSET:
            field_dict["company"] = company
        if phone is not UNSET:
            field_dict["phone"] = phone
        if website is not UNSET:
            field_dict["website"] = website
        if use_case is not UNSET:
            field_dict["use_case"] = use_case
        if shown_to is not UNSET:
            field_dict["shown_to"] = shown_to
        if volume is not UNSET:
            field_dict["volume"] = volume
        if description is not UNSET:
            field_dict["description"] = description
        if terms is not UNSET:
            field_dict["terms"] = terms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        role = d.pop("role", UNSET)

        company = d.pop("company", UNSET)

        phone = d.pop("phone", UNSET)

        website = d.pop("website", UNSET)

        use_case = d.pop("use_case", UNSET)

        shown_to = d.pop("shown_to", UNSET)

        volume = d.pop("volume", UNSET)

        description = d.pop("description", UNSET)

        terms = d.pop("terms", UNSET)

        signup_request = cls(
            name=name,
            role=role,
            company=company,
            phone=phone,
            website=website,
            use_case=use_case,
            shown_to=shown_to,
            volume=volume,
            description=description,
            terms=terms,
        )

        return signup_request
