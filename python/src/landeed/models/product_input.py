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
        filled_by_list (None | str):
        choices (list[int | str] | None):
    """

    name: str
    label: str
    required: bool
    type_: str
    from_list: None | str
    filled_by_list: None | str
    choices: list[int | str] | None

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        label = self.label

        required = self.required

        type_ = self.type_

        from_list: None | str
        from_list = self.from_list

        filled_by_list: None | str
        filled_by_list = self.filled_by_list

        choices: list[int | str] | None
        if isinstance(self.choices, list):
            choices = []
            for choices_type_0_item_data in self.choices:
                choices_type_0_item: int | str
                choices_type_0_item = choices_type_0_item_data
                choices.append(choices_type_0_item)

        else:
            choices = self.choices

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "label": label,
                "required": required,
                "type": type_,
                "from_list": from_list,
                "filled_by_list": filled_by_list,
                "choices": choices,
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

        def _parse_filled_by_list(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filled_by_list = _parse_filled_by_list(d.pop("filled_by_list"))

        def _parse_choices(data: object) -> list[int | str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                choices_type_0 = []
                _choices_type_0 = data
                for choices_type_0_item_data in _choices_type_0:

                    def _parse_choices_type_0_item(data: object) -> int | str:
                        return cast(int | str, data)

                    choices_type_0_item = _parse_choices_type_0_item(choices_type_0_item_data)

                    choices_type_0.append(choices_type_0_item)

                return choices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | str] | None, data)

        choices = _parse_choices(d.pop("choices"))

        product_input = cls(
            name=name,
            label=label,
            required=required,
            type_=type_,
            from_list=from_list,
            filled_by_list=filled_by_list,
            choices=choices,
        )

        return product_input
