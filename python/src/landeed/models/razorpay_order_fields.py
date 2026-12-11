from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.plan_category import PlanCategory, check_plan_category
from ..models.razorpay_order_status import RazorpayOrderStatus, check_razorpay_order_status
from ..models.search_type import SearchType, check_search_type

if TYPE_CHECKING:
    from ..models.razorpay_order_fields_context_type_0 import RazorpayOrderFieldsContextType0


T = TypeVar("T", bound="RazorpayOrderFields")


@_attrs_define
class RazorpayOrderFields:
    """
    Attributes:
        order_id (str):
        amount (int):
        status (RazorpayOrderStatus):
        created_at (int):
        created_at_datetime (datetime.datetime | None):
        user_id (int):
        free_trial (bool):
        category (None | PlanCategory):
        duration (int | None):
        plan_id (int | None):
        remaining_credits (int | None):
        search_types (list[SearchType] | None):
        quantity (int | None):
        expires_at (int | None):
        expires_at_datetime (datetime.datetime | None):
        plan_credits (int | None):
        refunded_at (datetime.datetime | None):
        context (None | RazorpayOrderFieldsContextType0):
        gs_plan_uuid (None | UUID):
        seconds_remaining (int | None):
        use_credit_cost (bool):
    """

    order_id: str
    amount: int
    status: RazorpayOrderStatus
    created_at: int
    created_at_datetime: datetime.datetime | None
    user_id: int
    free_trial: bool
    category: None | PlanCategory
    duration: int | None
    plan_id: int | None
    remaining_credits: int | None
    search_types: list[SearchType] | None
    quantity: int | None
    expires_at: int | None
    expires_at_datetime: datetime.datetime | None
    plan_credits: int | None
    refunded_at: datetime.datetime | None
    context: None | RazorpayOrderFieldsContextType0
    gs_plan_uuid: None | UUID
    seconds_remaining: int | None
    use_credit_cost: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.razorpay_order_fields_context_type_0 import RazorpayOrderFieldsContextType0

        order_id = self.order_id

        amount = self.amount

        status: str = self.status

        created_at = self.created_at

        created_at_datetime: None | str
        if isinstance(self.created_at_datetime, datetime.datetime):
            created_at_datetime = self.created_at_datetime.isoformat()
        else:
            created_at_datetime = self.created_at_datetime

        user_id = self.user_id

        free_trial = self.free_trial

        category: None | str
        if isinstance(self.category, str):
            category = self.category
        else:
            category = self.category

        duration: int | None
        duration = self.duration

        plan_id: int | None
        plan_id = self.plan_id

        remaining_credits: int | None
        remaining_credits = self.remaining_credits

        search_types: list[str] | None
        if isinstance(self.search_types, list):
            search_types = []
            for search_types_type_0_item_data in self.search_types:
                search_types_type_0_item: str = search_types_type_0_item_data
                search_types.append(search_types_type_0_item)

        else:
            search_types = self.search_types

        quantity: int | None
        quantity = self.quantity

        expires_at: int | None
        expires_at = self.expires_at

        expires_at_datetime: None | str
        if isinstance(self.expires_at_datetime, datetime.datetime):
            expires_at_datetime = self.expires_at_datetime.isoformat()
        else:
            expires_at_datetime = self.expires_at_datetime

        plan_credits: int | None
        plan_credits = self.plan_credits

        refunded_at: None | str
        if isinstance(self.refunded_at, datetime.datetime):
            refunded_at = self.refunded_at.isoformat()
        else:
            refunded_at = self.refunded_at

        context: dict[str, Any] | None
        if isinstance(self.context, RazorpayOrderFieldsContextType0):
            context = self.context.to_dict()
        else:
            context = self.context

        gs_plan_uuid: None | str
        if isinstance(self.gs_plan_uuid, UUID):
            gs_plan_uuid = str(self.gs_plan_uuid)
        else:
            gs_plan_uuid = self.gs_plan_uuid

        seconds_remaining: int | None
        seconds_remaining = self.seconds_remaining

        use_credit_cost = self.use_credit_cost

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "order_id": order_id,
                "amount": amount,
                "status": status,
                "created_at": created_at,
                "created_at_datetime": created_at_datetime,
                "user_id": user_id,
                "free_trial": free_trial,
                "category": category,
                "duration": duration,
                "plan_id": plan_id,
                "remaining_credits": remaining_credits,
                "search_types": search_types,
                "quantity": quantity,
                "expires_at": expires_at,
                "expires_at_datetime": expires_at_datetime,
                "plan_credits": plan_credits,
                "refunded_at": refunded_at,
                "context": context,
                "gs_plan_uuid": gs_plan_uuid,
                "seconds_remaining": seconds_remaining,
                "use_credit_cost": use_credit_cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.razorpay_order_fields_context_type_0 import RazorpayOrderFieldsContextType0

        d = dict(src_dict)
        order_id = d.pop("order_id")

        amount = d.pop("amount")

        status = check_razorpay_order_status(d.pop("status"))

        created_at = d.pop("created_at")

        def _parse_created_at_datetime(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_datetime_type_0 = isoparse(data)

                return created_at_datetime_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at_datetime = _parse_created_at_datetime(d.pop("created_at_datetime"))

        user_id = d.pop("user_id")

        free_trial = d.pop("free_trial")

        def _parse_category(data: object) -> None | PlanCategory:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_type_0 = check_plan_category(data)

                return category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PlanCategory, data)

        category = _parse_category(d.pop("category"))

        def _parse_duration(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        duration = _parse_duration(d.pop("duration"))

        def _parse_plan_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        plan_id = _parse_plan_id(d.pop("plan_id"))

        def _parse_remaining_credits(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        remaining_credits = _parse_remaining_credits(d.pop("remaining_credits"))

        def _parse_search_types(data: object) -> list[SearchType] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                search_types_type_0 = []
                _search_types_type_0 = data
                for search_types_type_0_item_data in _search_types_type_0:
                    search_types_type_0_item = check_search_type(search_types_type_0_item_data)

                    search_types_type_0.append(search_types_type_0_item)

                return search_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SearchType] | None, data)

        search_types = _parse_search_types(d.pop("search_types"))

        def _parse_quantity(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        quantity = _parse_quantity(d.pop("quantity"))

        def _parse_expires_at(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))

        def _parse_expires_at_datetime(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_datetime_type_0 = isoparse(data)

                return expires_at_datetime_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at_datetime = _parse_expires_at_datetime(d.pop("expires_at_datetime"))

        def _parse_plan_credits(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        plan_credits = _parse_plan_credits(d.pop("plan_credits"))

        def _parse_refunded_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refunded_at_type_0 = isoparse(data)

                return refunded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        refunded_at = _parse_refunded_at(d.pop("refunded_at"))

        def _parse_context(data: object) -> None | RazorpayOrderFieldsContextType0:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = RazorpayOrderFieldsContextType0.from_dict(data)

                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RazorpayOrderFieldsContextType0, data)

        context = _parse_context(d.pop("context"))

        def _parse_gs_plan_uuid(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gs_plan_uuid_type_0 = UUID(data)

                return gs_plan_uuid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        gs_plan_uuid = _parse_gs_plan_uuid(d.pop("gs_plan_uuid"))

        def _parse_seconds_remaining(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        seconds_remaining = _parse_seconds_remaining(d.pop("seconds_remaining"))

        use_credit_cost = d.pop("use_credit_cost")

        razorpay_order_fields = cls(
            order_id=order_id,
            amount=amount,
            status=status,
            created_at=created_at,
            created_at_datetime=created_at_datetime,
            user_id=user_id,
            free_trial=free_trial,
            category=category,
            duration=duration,
            plan_id=plan_id,
            remaining_credits=remaining_credits,
            search_types=search_types,
            quantity=quantity,
            expires_at=expires_at,
            expires_at_datetime=expires_at_datetime,
            plan_credits=plan_credits,
            refunded_at=refunded_at,
            context=context,
            gs_plan_uuid=gs_plan_uuid,
            seconds_remaining=seconds_remaining,
            use_credit_cost=use_credit_cost,
        )

        razorpay_order_fields.additional_properties = d
        return razorpay_order_fields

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
