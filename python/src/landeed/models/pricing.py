from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.caps import Caps
    from ..models.price import Price
    from ..models.starting_credit_offer import StartingCreditOffer


T = TypeVar("T", bound="Pricing")


@_attrs_define
class Pricing:
    """
    Attributes:
        document (Price):
        resolve (Price):
        not_charged (list[str]):
        starting_credit (StartingCreditOffer):
        credited_accounts_per_company (int):
        caps (Caps):
    """

    document: Price
    resolve: Price
    not_charged: list[str]
    starting_credit: StartingCreditOffer
    credited_accounts_per_company: int
    caps: Caps

    def to_dict(self) -> dict[str, Any]:
        document = self.document.to_dict()

        resolve = self.resolve.to_dict()

        not_charged = self.not_charged

        starting_credit = self.starting_credit.to_dict()

        credited_accounts_per_company = self.credited_accounts_per_company

        caps = self.caps.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "document": document,
                "resolve": resolve,
                "not_charged": not_charged,
                "starting_credit": starting_credit,
                "credited_accounts_per_company": credited_accounts_per_company,
                "caps": caps,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.caps import Caps
        from ..models.price import Price
        from ..models.starting_credit_offer import StartingCreditOffer

        d = dict(src_dict)
        document = Price.from_dict(d.pop("document"))

        resolve = Price.from_dict(d.pop("resolve"))

        not_charged = cast(list[str], d.pop("not_charged"))

        starting_credit = StartingCreditOffer.from_dict(d.pop("starting_credit"))

        credited_accounts_per_company = d.pop("credited_accounts_per_company")

        caps = Caps.from_dict(d.pop("caps"))

        pricing = cls(
            document=document,
            resolve=resolve,
            not_charged=not_charged,
            starting_credit=starting_credit,
            credited_accounts_per_company=credited_accounts_per_company,
            caps=caps,
        )

        return pricing
