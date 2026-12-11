from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from dateutil.parser import isoparse

from ..models.document_request_status import DocumentRequestStatus, check_document_request_status

if TYPE_CHECKING:
    from ..models.document import Document
    from ..models.document_request_fields import DocumentRequestFields
    from ..models.failure import Failure
    from ..models.request_billing import RequestBilling


T = TypeVar("T", bound="DocumentRequest")


@_attrs_define
class DocumentRequest:
    """
    Attributes:
        search_log_uuid (None | UUID):
        product (str):
        address_id (int | None):
        fields (DocumentRequestFields):
        resolution_id (None | str):
        status (DocumentRequestStatus):
        outcome (None | str):
        failure (Failure | None):
        document (Document | None):
        billing (RequestBilling):
        created_at (datetime.datetime):
        settled_at (datetime.datetime | None):
    """

    search_log_uuid: None | UUID
    product: str
    address_id: int | None
    fields: DocumentRequestFields
    resolution_id: None | str
    status: DocumentRequestStatus
    outcome: None | str
    failure: Failure | None
    document: Document | None
    billing: RequestBilling
    created_at: datetime.datetime
    settled_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.document import Document
        from ..models.failure import Failure

        search_log_uuid: None | str
        if isinstance(self.search_log_uuid, UUID):
            search_log_uuid = str(self.search_log_uuid)
        else:
            search_log_uuid = self.search_log_uuid

        product = self.product

        address_id: int | None
        address_id = self.address_id

        fields = self.fields.to_dict()

        resolution_id: None | str
        resolution_id = self.resolution_id

        status: str = self.status

        outcome: None | str
        outcome = self.outcome

        failure: dict[str, Any] | None
        if isinstance(self.failure, Failure):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        document: dict[str, Any] | None
        if isinstance(self.document, Document):
            document = self.document.to_dict()
        else:
            document = self.document

        billing = self.billing.to_dict()

        created_at = self.created_at.isoformat()

        settled_at: None | str
        if isinstance(self.settled_at, datetime.datetime):
            settled_at = self.settled_at.isoformat()
        else:
            settled_at = self.settled_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "search_log_uuid": search_log_uuid,
                "product": product,
                "address_id": address_id,
                "fields": fields,
                "resolution_id": resolution_id,
                "status": status,
                "outcome": outcome,
                "failure": failure,
                "document": document,
                "billing": billing,
                "created_at": created_at,
                "settled_at": settled_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.document import Document
        from ..models.document_request_fields import DocumentRequestFields
        from ..models.failure import Failure
        from ..models.request_billing import RequestBilling

        d = dict(src_dict)

        def _parse_search_log_uuid(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                search_log_uuid_type_0 = UUID(data)

                return search_log_uuid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        search_log_uuid = _parse_search_log_uuid(d.pop("search_log_uuid"))

        product = d.pop("product")

        def _parse_address_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        address_id = _parse_address_id(d.pop("address_id"))

        fields = DocumentRequestFields.from_dict(d.pop("fields"))

        def _parse_resolution_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        resolution_id = _parse_resolution_id(d.pop("resolution_id"))

        status = check_document_request_status(d.pop("status"))

        def _parse_outcome(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outcome = _parse_outcome(d.pop("outcome"))

        def _parse_failure(data: object) -> Failure | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                failure_type_0 = Failure.from_dict(data)

                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Failure | None, data)

        failure = _parse_failure(d.pop("failure"))

        def _parse_document(data: object) -> Document | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                document_type_0 = Document.from_dict(data)

                return document_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Document | None, data)

        document = _parse_document(d.pop("document"))

        billing = RequestBilling.from_dict(d.pop("billing"))

        created_at = isoparse(d.pop("created_at"))

        def _parse_settled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                settled_at_type_0 = isoparse(data)

                return settled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        settled_at = _parse_settled_at(d.pop("settled_at"))

        document_request = cls(
            search_log_uuid=search_log_uuid,
            product=product,
            address_id=address_id,
            fields=fields,
            resolution_id=resolution_id,
            status=status,
            outcome=outcome,
            failure=failure,
            document=document,
            billing=billing,
            created_at=created_at,
            settled_at=settled_at,
        )

        return document_request
