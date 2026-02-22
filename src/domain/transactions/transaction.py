import pendulum

from domain.currency_exchange_service.currencies import FiatValue
from domain.transactions.action import Action
from domain.transactions.asset import AssetValue


class TransactionMultiplicationError(ArithmeticError):
    pass


class Transaction:
    def __init__(
        self,
        asset: AssetValue,
        fiat_value: FiatValue,
        action: Action,
        date: pendulum.DateTime,
    ) -> None:
        self.fiat_value = fiat_value
        self.asset = asset
        self.action = action
        self.date = date

    def year(self) -> int:
        return self.date.year

    def __str__(self) -> str:
        if self.action == Action.BUY:
            return f"[{self.date.to_date_string()}]: {self.fiat_value} => {self.action} {self.asset}"
        # Action.SELL
        return f"[{self.date.to_date_string()}]: {self.action} {self.asset} => {self.fiat_value}"

    def __repr__(self) -> str:
        return self.__str__()

    def __eq__(self, other):
        return self.__dict__ == other.__dict__

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            return Transaction(
                self.asset * other,
                self.fiat_value * other,
                self.action,
                self.date,
            )
        msg = "Cannot multiply by non-numeric value"
        raise TransactionMultiplicationError(msg)

    def __hash__(self):
        return hash((self.asset, self.fiat_value, self.action, self.date))
