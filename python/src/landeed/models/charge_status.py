from typing import Literal, cast

ChargeStatus = Literal["confirmed", "refunded"]

CHARGE_STATUS_VALUES: set[ChargeStatus] = {
    "confirmed",
    "refunded",
}


def check_charge_status(value: str) -> ChargeStatus:
    if value in CHARGE_STATUS_VALUES:
        return cast(ChargeStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CHARGE_STATUS_VALUES!r}")
