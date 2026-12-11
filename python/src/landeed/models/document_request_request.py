from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.document_request_request_fields import DocumentRequestRequestFields


T = TypeVar("T", bound="DocumentRequestRequest")


@_attrs_define
class DocumentRequestRequest:
    """
    Attributes:
        product (str):
        address_id (int | None | Unset):
        fields (DocumentRequestRequestFields | Unset):
        resolution_id (None | str | Unset):
        max_amount (int | None | Unset):
        search_log_uuid (None | Unset | UUID):
    """

    product: str
    address_id: int | None | Unset = UNSET
    fields: DocumentRequestRequestFields | Unset = UNSET
    resolution_id: None | str | Unset = UNSET
    max_amount: int | None | Unset = UNSET
    search_log_uuid: None | Unset | UUID = UNSET

    def to_dict(self) -> dict[str, Any]:
        product = self.product

        address_id: int | None | Unset
        if isinstance(self.address_id, Unset):
            address_id = UNSET
        else:
            address_id = self.address_id

        fields: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields.to_dict()

        resolution_id: None | str | Unset
        if isinstance(self.resolution_id, Unset):
            resolution_id = UNSET
        else:
            resolution_id = self.resolution_id

        max_amount: int | None | Unset
        if isinstance(self.max_amount, Unset):
            max_amount = UNSET
        else:
            max_amount = self.max_amount

        search_log_uuid: None | str | Unset
        if isinstance(self.search_log_uuid, Unset):
            search_log_uuid = UNSET
        elif isinstance(self.search_log_uuid, UUID):
            search_log_uuid = str(self.search_log_uuid)
        else:
            search_log_uuid = self.search_log_uuid

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product": product,
            }
        )
        if address_id is not UNSET:
            field_dict["address_id"] = address_id
        if fields is not UNSET:
            field_dict["fields"] = fields
        if resolution_id is not UNSET:
            field_dict["resolution_id"] = resolution_id
        if max_amount is not UNSET:
            field_dict["max_amount"] = max_amount
        if search_log_uuid is not UNSET:
            field_dict["search_log_uuid"] = search_log_uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document_request_request_fields import DocumentRequestRequestFields

        d = dict(src_dict)
        product = d.pop("product")

        def _parse_address_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        address_id = _parse_address_id(d.pop("address_id", UNSET))

        _fields = d.pop("fields", UNSET)
        fields: DocumentRequestRequestFields | Unset
        if isinstance(_fields, Unset):
            fields = UNSET
        else:
            fields = DocumentRequestRequestFields.from_dict(_fields)

        def _parse_resolution_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        resolution_id = _parse_resolution_id(d.pop("resolution_id", UNSET))

        def _parse_max_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_amount = _parse_max_amount(d.pop("max_amount", UNSET))

        def _parse_search_log_uuid(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                search_log_uuid_type_0 = UUID(data)

                return search_log_uuid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        search_log_uuid = _parse_search_log_uuid(d.pop("search_log_uuid", UNSET))

        document_request_request = cls(
            product=product,
            address_id=address_id,
            fields=fields,
            resolution_id=resolution_id,
            max_amount=max_amount,
            search_log_uuid=search_log_uuid,
        )

        return document_request_request
