from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.wallet_payment_status import WalletPaymentStatus, check_wallet_payment_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.wallet_payment_fields_reference_info_type_0 import WalletPaymentFieldsReferenceInfoType0


T = TypeVar("T", bound="WalletPaymentFields")


@_attrs_define
class WalletPaymentFields:
    """
    Attributes:
        uuid (UUID):
        wallet_balance_uuid (UUID):
        created_by_user_id (int):
        is_credit (bool):
        amount_paisa (int):
        reference_info (None | WalletPaymentFieldsReferenceInfoType0):
        status (WalletPaymentStatus):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        razorpay_order_id (int | None | Unset):
    """

    uuid: UUID
    wallet_balance_uuid: UUID
    created_by_user_id: int
    is_credit: bool
    amount_paisa: int
    reference_info: None | WalletPaymentFieldsReferenceInfoType0
    status: WalletPaymentStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    razorpay_order_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.wallet_payment_fields_reference_info_type_0 import WalletPaymentFieldsReferenceInfoType0

        uuid = str(self.uuid)

        wallet_balance_uuid = str(self.wallet_balance_uuid)

        created_by_user_id = self.created_by_user_id

        is_credit = self.is_credit

        amount_paisa = self.amount_paisa

        reference_info: dict[str, Any] | None
        if isinstance(self.reference_info, WalletPaymentFieldsReferenceInfoType0):
            reference_info = self.reference_info.to_dict()
        else:
            reference_info = self.reference_info

        status: str = self.status

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        razorpay_order_id: int | None | Unset
        if isinstance(self.razorpay_order_id, Unset):
            razorpay_order_id = UNSET
        else:
            razorpay_order_id = self.razorpay_order_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "wallet_balance_uuid": wallet_balance_uuid,
                "created_by_user_id": created_by_user_id,
                "is_credit": is_credit,
                "amount_paisa": amount_paisa,
                "reference_info": reference_info,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if razorpay_order_id is not UNSET:
            field_dict["razorpay_order_id"] = razorpay_order_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wallet_payment_fields_reference_info_type_0 import WalletPaymentFieldsReferenceInfoType0

        d = dict(src_dict)
        uuid = UUID(d.pop("uuid"))

        wallet_balance_uuid = UUID(d.pop("wallet_balance_uuid"))

        created_by_user_id = d.pop("created_by_user_id")

        is_credit = d.pop("is_credit")

        amount_paisa = d.pop("amount_paisa")

        def _parse_reference_info(data: object) -> None | WalletPaymentFieldsReferenceInfoType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                reference_info_type_0 = WalletPaymentFieldsReferenceInfoType0.from_dict(data)

                return reference_info_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WalletPaymentFieldsReferenceInfoType0, data)

        reference_info = _parse_reference_info(d.pop("reference_info"))

        status = check_wallet_payment_status(d.pop("status"))

        created_at = isoparse(d.pop("created_at"))

        updated_at = isoparse(d.pop("updated_at"))

        def _parse_razorpay_order_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        razorpay_order_id = _parse_razorpay_order_id(d.pop("razorpay_order_id", UNSET))

        wallet_payment_fields = cls(
            uuid=uuid,
            wallet_balance_uuid=wallet_balance_uuid,
            created_by_user_id=created_by_user_id,
            is_credit=is_credit,
            amount_paisa=amount_paisa,
            reference_info=reference_info,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            razorpay_order_id=razorpay_order_id,
        )

        wallet_payment_fields.additional_properties = d
        return wallet_payment_fields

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
