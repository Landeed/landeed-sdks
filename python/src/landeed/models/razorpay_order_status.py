from typing import Literal, cast

RazorpayOrderStatus = Literal["attempted", "created", "paid"]

RAZORPAY_ORDER_STATUS_VALUES: set[RazorpayOrderStatus] = {
    "attempted",
    "created",
    "paid",
}


def check_razorpay_order_status(value: str) -> RazorpayOrderStatus:
    if value in RAZORPAY_ORDER_STATUS_VALUES:
        return cast(RazorpayOrderStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {RAZORPAY_ORDER_STATUS_VALUES!r}")
