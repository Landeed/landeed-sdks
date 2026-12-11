from typing import Literal, cast

AddressMatchMatch = Literal["none", "several", "similar", "unique"]

ADDRESS_MATCH_MATCH_VALUES: set[AddressMatchMatch] = {
    "none",
    "several",
    "similar",
    "unique",
}


def check_address_match_match(value: str) -> AddressMatchMatch:
    if value in ADDRESS_MATCH_MATCH_VALUES:
        return cast(AddressMatchMatch, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {ADDRESS_MATCH_MATCH_VALUES!r}")
