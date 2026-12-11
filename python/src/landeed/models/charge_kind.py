from typing import Literal, cast

ChargeKind = Literal["document", "resolve", "starting_credit", "top_up"]

CHARGE_KIND_VALUES: set[ChargeKind] = {
    "document",
    "resolve",
    "starting_credit",
    "top_up",
}


def check_charge_kind(value: str) -> ChargeKind:
    if value in CHARGE_KIND_VALUES:
        return cast(ChargeKind, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHARGE_KIND_VALUES!r}")
