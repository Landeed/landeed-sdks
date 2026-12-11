from typing import Literal, cast

MissingWhat = Literal["address", "document", "field", "identifier", "state"]

MISSING_WHAT_VALUES: set[MissingWhat] = {
    "address",
    "document",
    "field",
    "identifier",
    "state",
}


def check_missing_what(value: str) -> MissingWhat:
    if value in MISSING_WHAT_VALUES:
        return cast(MissingWhat, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MISSING_WHAT_VALUES!r}")
