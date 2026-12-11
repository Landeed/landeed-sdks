from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.account import Account
    from ..models.form_options import FormOptions
    from ..models.key import Key
    from ..models.pricing import Pricing
    from ..models.wallet import Wallet


T = TypeVar("T", bound="AccountState")


@_attrs_define
class AccountState:
    """
    Attributes:
        email (str):
        account (Account | None):
        keys (list[Key]):
        wallet (None | Wallet):
        form (FormOptions):
        pricing (Pricing):
    """

    email: str
    account: Account | None
    keys: list[Key]
    wallet: None | Wallet
    form: FormOptions
    pricing: Pricing

    def to_dict(self) -> dict[str, Any]:
        from ..models.account import Account
        from ..models.wallet import Wallet

        email = self.email

        account: dict[str, Any] | None
        if isinstance(self.account, Account):
            account = self.account.to_dict()
        else:
            account = self.account

        keys = []
        for keys_item_data in self.keys:
            keys_item = keys_item_data.to_dict()
            keys.append(keys_item)

        wallet: dict[str, Any] | None
        if isinstance(self.wallet, Wallet):
            wallet = self.wallet.to_dict()
        else:
            wallet = self.wallet

        form = self.form.to_dict()

        pricing = self.pricing.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
                "account": account,
                "keys": keys,
                "wallet": wallet,
                "form": form,
                "pricing": pricing,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account import Account
        from ..models.form_options import FormOptions
        from ..models.key import Key
        from ..models.pricing import Pricing
        from ..models.wallet import Wallet

        d = dict(src_dict)
        email = d.pop("email")

        def _parse_account(data: object) -> Account | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                account_type_0 = Account.from_dict(data)

                return account_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Account | None, data)

        account = _parse_account(d.pop("account"))

        keys = []
        _keys = d.pop("keys")
        for keys_item_data in _keys:
            keys_item = Key.from_dict(keys_item_data)

            keys.append(keys_item)

        def _parse_wallet(data: object) -> None | Wallet:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                wallet_type_0 = Wallet.from_dict(data)

                return wallet_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Wallet, data)

        wallet = _parse_wallet(d.pop("wallet"))

        form = FormOptions.from_dict(d.pop("form"))

        pricing = Pricing.from_dict(d.pop("pricing"))

        account_state = cls(
            email=email,
            account=account,
            keys=keys,
            wallet=wallet,
            form=form,
            pricing=pricing,
        )

        return account_state
