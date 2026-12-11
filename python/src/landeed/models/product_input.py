from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ProductInput")


@_attrs_define
class ProductInput:
    """
    Attributes:
        name (str):
        label (str):
        required (bool):
        type_ (str):
        from_list (None | str):
    """

    name: str
    label: str
    required: bool
    type_: str
    from_list: None | str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        label = self.label

        required = self.required

        type_ = self.type_

        from_list: None | str
        from_list = self.from_list

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "label": label,
                "required": required,
                "type": type_,
                "from_list": from_list,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        label = d.pop("label")

        required = d.pop("required")

        type_ = d.pop("type")

        def _parse_from_list(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        from_list = _parse_from_list(d.pop("from_list"))

        product_input = cls(
            name=name,
            label=label,
            required=required,
            type_=type_,
            from_list=from_list,
        )

        return product_input
