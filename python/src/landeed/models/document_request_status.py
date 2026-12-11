from typing import Literal, cast

DocumentRequestStatus = Literal["completed", "failed", "processing"]

DOCUMENT_REQUEST_STATUS_VALUES: set[DocumentRequestStatus] = {
    "completed",
    "failed",
    "processing",
}


def check_document_request_status(value: str) -> DocumentRequestStatus:
    if value in DOCUMENT_REQUEST_STATUS_VALUES:
        return cast(DocumentRequestStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DOCUMENT_REQUEST_STATUS_VALUES!r}")
