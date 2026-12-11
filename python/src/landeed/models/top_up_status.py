from typing import Literal, cast

TopUpStatus = Literal["paid", "pending", "refunded"]

TOP_UP_STATUS_VALUES: set[TopUpStatus] = {
    "paid",
    "pending",
    "refunded",
}


def check_top_up_status(value: str) -> TopUpStatus:
    if value in TOP_UP_STATUS_VALUES:
        return cast(TopUpStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {TOP_UP_STATUS_VALUES!r}")
