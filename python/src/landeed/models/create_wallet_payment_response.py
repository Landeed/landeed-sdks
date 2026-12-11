from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.create_wallet_payment_razorpay_order import CreateWalletPaymentRazorpayOrder
    from ..models.wallet_payment_fields import WalletPaymentFields


T = TypeVar("T", bound="CreateWalletPaymentResponse")


@_attrs_define
class CreateWalletPaymentResponse:
    """
    Attributes:
        wallet_payment (WalletPaymentFields):
        razorpay_order (CreateWalletPaymentRazorpayOrder | None):
    """

    wallet_payment: WalletPaymentFields
    razorpay_order: CreateWalletPaymentRazorpayOrder | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_wallet_payment_razorpay_order import CreateWalletPaymentRazorpayOrder

        wallet_payment = self.wallet_payment.to_dict()

        razorpay_order: dict[str, Any] | None
        if isinstance(self.razorpay_order, CreateWalletPaymentRazorpayOrder):
            razorpay_order = self.razorpay_order.to_dict()
        else:
            razorpay_order = self.razorpay_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "wallet_payment": wallet_payment,
                "razorpay_order": razorpay_order,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_wallet_payment_razorpay_order import CreateWalletPaymentRazorpayOrder
        from ..models.wallet_payment_fields import WalletPaymentFields

        d = dict(src_dict)
        wallet_payment = WalletPaymentFields.from_dict(d.pop("wallet_payment"))

        def _parse_razorpay_order(data: object) -> CreateWalletPaymentRazorpayOrder | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                razorpay_order_type_0 = CreateWalletPaymentRazorpayOrder.from_dict(data)

                return razorpay_order_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateWalletPaymentRazorpayOrder | None, data)

        razorpay_order = _parse_razorpay_order(d.pop("razorpay_order"))

        create_wallet_payment_response = cls(
            wallet_payment=wallet_payment,
            razorpay_order=razorpay_order,
        )

        create_wallet_payment_response.additional_properties = d
        return create_wallet_payment_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
