from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.razorpay_order_fields import RazorpayOrderFields


T = TypeVar("T", bound="CreateWalletPaymentRazorpayOrder")


@_attrs_define
class CreateWalletPaymentRazorpayOrder:
    """
    Attributes:
        razorpay_order_fields (RazorpayOrderFields):
    """

    razorpay_order_fields: RazorpayOrderFields
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        razorpay_order_fields = self.razorpay_order_fields.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "razorpay_order_fields": razorpay_order_fields,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.razorpay_order_fields import RazorpayOrderFields

        d = dict(src_dict)
        razorpay_order_fields = RazorpayOrderFields.from_dict(d.pop("razorpay_order_fields"))

        create_wallet_payment_razorpay_order = cls(
            razorpay_order_fields=razorpay_order_fields,
        )

        create_wallet_payment_razorpay_order.additional_properties = d
        return create_wallet_payment_razorpay_order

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
