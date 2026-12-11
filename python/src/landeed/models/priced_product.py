from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.price import Price
    from ..models.product_address import ProductAddress
    from ..models.product_input import ProductInput


T = TypeVar("T", bound="PricedProduct")


@_attrs_define
class PricedProduct:
    """
    Attributes:
        code (str):
        name (str):
        state (str):
        document (str):
        aliases (list[str]):
        description (str):
        status (str):
        address (None | ProductAddress):
        fields (list[ProductInput]):
        one_of (list[str] | None):
        lists (list[str]):
        expected_minutes (int):
        next_steps (list[str]):
        price (Price):
    """

    code: str
    name: str
    state: str
    document: str
    aliases: list[str]
    description: str
    status: str
    address: None | ProductAddress
    fields: list[ProductInput]
    one_of: list[str] | None
    lists: list[str]
    expected_minutes: int
    next_steps: list[str]
    price: Price

    def to_dict(self) -> dict[str, Any]:
        from ..models.product_address import ProductAddress

        code = self.code

        name = self.name

        state = self.state

        document = self.document

        aliases = self.aliases

        description = self.description

        status = self.status

        address: dict[str, Any] | None
        if isinstance(self.address, ProductAddress):
            address = self.address.to_dict()
        else:
            address = self.address

        fields = []
        for fields_item_data in self.fields:
            fields_item = fields_item_data.to_dict()
            fields.append(fields_item)

        one_of: list[str] | None
        if isinstance(self.one_of, list):
            one_of = self.one_of

        else:
            one_of = self.one_of

        lists = self.lists

        expected_minutes = self.expected_minutes

        next_steps = self.next_steps

        price = self.price.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "name": name,
                "state": state,
                "document": document,
                "aliases": aliases,
                "description": description,
                "status": status,
                "address": address,
                "fields": fields,
                "one_of": one_of,
                "lists": lists,
                "expected_minutes": expected_minutes,
                "next_steps": next_steps,
                "price": price,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price import Price
        from ..models.product_address import ProductAddress
        from ..models.product_input import ProductInput

        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        state = d.pop("state")

        document = d.pop("document")

        aliases = cast(list[str], d.pop("aliases"))

        description = d.pop("description")

        status = d.pop("status")

        def _parse_address(data: object) -> None | ProductAddress:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                address_type_0 = ProductAddress.from_dict(data)

                return address_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductAddress, data)

        address = _parse_address(d.pop("address"))

        fields = []
        _fields = d.pop("fields")
        for fields_item_data in _fields:
            fields_item = ProductInput.from_dict(fields_item_data)

            fields.append(fields_item)

        def _parse_one_of(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                one_of_type_0 = cast(list[str], data)

                return one_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        one_of = _parse_one_of(d.pop("one_of"))

        lists = cast(list[str], d.pop("lists"))

        expected_minutes = d.pop("expected_minutes")

        next_steps = cast(list[str], d.pop("next_steps"))

        price = Price.from_dict(d.pop("price"))

        priced_product = cls(
            code=code,
            name=name,
            state=state,
            document=document,
            aliases=aliases,
            description=description,
            status=status,
            address=address,
            fields=fields,
            one_of=one_of,
            lists=lists,
            expected_minutes=expected_minutes,
            next_steps=next_steps,
            price=price,
        )

        return priced_product
