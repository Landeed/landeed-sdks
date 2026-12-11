from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.outcomes import Outcomes
    from ..models.product_usage import ProductUsage
    from ..models.usage_day import UsageDay
    from ..models.usage_totals import UsageTotals


T = TypeVar("T", bound="Usage")


@_attrs_define
class Usage:
    """
    Attributes:
        days (int):
        by_day (list[UsageDay]):
        totals (UsageTotals):
        outcomes (Outcomes):
        by_product (list[ProductUsage]):
    """

    days: int
    by_day: list[UsageDay]
    totals: UsageTotals
    outcomes: Outcomes
    by_product: list[ProductUsage]

    def to_dict(self) -> dict[str, Any]:
        days = self.days

        by_day = []
        for by_day_item_data in self.by_day:
            by_day_item = by_day_item_data.to_dict()
            by_day.append(by_day_item)

        totals = self.totals.to_dict()

        outcomes = self.outcomes.to_dict()

        by_product = []
        for by_product_item_data in self.by_product:
            by_product_item = by_product_item_data.to_dict()
            by_product.append(by_product_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "days": days,
                "by_day": by_day,
                "totals": totals,
                "outcomes": outcomes,
                "by_product": by_product,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.outcomes import Outcomes
        from ..models.product_usage import ProductUsage
        from ..models.usage_day import UsageDay
        from ..models.usage_totals import UsageTotals

        d = dict(src_dict)
        days = d.pop("days")

        by_day = []
        _by_day = d.pop("by_day")
        for by_day_item_data in _by_day:
            by_day_item = UsageDay.from_dict(by_day_item_data)

            by_day.append(by_day_item)

        totals = UsageTotals.from_dict(d.pop("totals"))

        outcomes = Outcomes.from_dict(d.pop("outcomes"))

        by_product = []
        _by_product = d.pop("by_product")
        for by_product_item_data in _by_product:
            by_product_item = ProductUsage.from_dict(by_product_item_data)

            by_product.append(by_product_item)

        usage = cls(
            days=days,
            by_day=by_day,
            totals=totals,
            outcomes=outcomes,
            by_product=by_product,
        )

        return usage
