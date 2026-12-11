from typing import Literal, cast

ReaderUsed = Literal["rules", "rules, then model"]

READER_USED_VALUES: set[ReaderUsed] = {
    "rules",
    "rules, then model",
}


def check_reader_used(value: str) -> ReaderUsed:
    if value in READER_USED_VALUES:
        return cast(ReaderUsed, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {READER_USED_VALUES!r}")
