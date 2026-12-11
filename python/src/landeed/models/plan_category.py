from typing import Literal, cast

PlanCategory = Literal[
    "APPLICATION",
    "CERTIFIED_COPY",
    "GENERAL_SEARCH",
    "LEGAL_OPINION",
    "LIMITED_ACCESS",
    "PLAN_CATEGORY_UNKNOWN",
    "PROPERTY_REGISTRATION",
    "UNLIMITED_ACCESS",
    "WALLET_RECHARGE",
]

PLAN_CATEGORY_VALUES: set[PlanCategory] = {
    "APPLICATION",
    "CERTIFIED_COPY",
    "GENERAL_SEARCH",
    "LEGAL_OPINION",
    "LIMITED_ACCESS",
    "PLAN_CATEGORY_UNKNOWN",
    "PROPERTY_REGISTRATION",
    "UNLIMITED_ACCESS",
    "WALLET_RECHARGE",
}


def check_plan_category(value: str) -> PlanCategory:
    if value in PLAN_CATEGORY_VALUES:
        return cast(PlanCategory, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PLAN_CATEGORY_VALUES!r}")
