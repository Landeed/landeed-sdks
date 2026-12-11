from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.ready_request_body_fields import ReadyRequestBodyFields


T = TypeVar("T", bound="ReadyRequestBody")


@_attrs_define
class ReadyRequestBody:
    """
    Attributes:
        product (str):
        address_id (int | None):
        fields (ReadyRequestBodyFields):
        resolution_id (str):
    """

    product: str
    address_id: int | None
    fields: ReadyRequestBodyFields
    resolution_id: str

    def to_dict(self) -> dict[str, Any]:
        product = self.product

        address_id: int | None
        address_id = self.address_id

        fields = self.fields.to_dict()

        resolution_id = self.resolution_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product": product,
                "address_id": address_id,
                "fields": fields,
                "resolution_id": resolution_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ready_request_body_fields import ReadyRequestBodyFields

        d = dict(src_dict)
        product = d.pop("product")

        def _parse_address_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        address_id = _parse_address_id(d.pop("address_id"))

        fields = ReadyRequestBodyFields.from_dict(d.pop("fields"))

        resolution_id = d.pop("resolution_id")

        ready_request_body = cls(
            product=product,
            address_id=address_id,
            fields=fields,
            resolution_id=resolution_id,
        )

        return ready_request_body
