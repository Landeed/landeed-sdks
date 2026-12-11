from typing import Literal, cast

WalletPaymentStatus = Literal["attempted", "confirmed", "created", "refunded"]

WALLET_PAYMENT_STATUS_VALUES: set[WalletPaymentStatus] = {
    "attempted",
    "confirmed",
    "created",
    "refunded",
}


def check_wallet_payment_status(value: str) -> WalletPaymentStatus:
    if value in WALLET_PAYMENT_STATUS_VALUES:
        return cast(WalletPaymentStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {WALLET_PAYMENT_STATUS_VALUES!r}")
