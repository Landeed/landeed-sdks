from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.option_fields_type_0 import OptionFieldsType0


T = TypeVar("T", bound="Option")


@_attrs_define
class Option:
    """
    Attributes:
        value (int | str):
        label (str):
        fields (None | OptionFieldsType0 | Unset):
    """

    value: int | str
    label: str
    fields: None | OptionFieldsType0 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.option_fields_type_0 import OptionFieldsType0

        value: int | str
        value = self.value

        label = self.label

        fields: dict[str, Any] | None | Unset
        if isinstance(self.fields, Unset):
            fields = UNSET
        elif isinstance(self.fields, OptionFieldsType0):
            fields = self.fields.to_dict()
        else:
            fields = self.fields

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "label": label,
            }
        )
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.option_fields_type_0 import OptionFieldsType0

        d = dict(src_dict)

        def _parse_value(data: object) -> int | str:
            return cast(int | str, data)

        value = _parse_value(d.pop("value"))

        label = d.pop("label")

        def _parse_fields(data: object) -> None | OptionFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fields_type_0 = OptionFieldsType0.from_dict(data)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OptionFieldsType0 | Unset, data)

        fields = _parse_fields(d.pop("fields", UNSET))

        option = cls(
            value=value,
            label=label,
            fields=fields,
        )

        return option
