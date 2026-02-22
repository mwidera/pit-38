import enum
from typing import ClassVar


class InvalidCurrencyError(Exception):
    pass


class Currency(enum.Enum):
    DOLLAR = "USD"
    EURO = "EUR"
    ZLOTY = "PLN"

    def __str__(self) -> str:
        return self.value


class CurrencyBuilder:
    # TODO: rewrite - it's not a builder, but simple factory
    CURRENCIES: ClassVar = {
        "USD": Currency.DOLLAR,
        "$": Currency.DOLLAR,
        "EUR": Currency.EURO,
        "€": Currency.EURO,
        "PLN": Currency.ZLOTY,
    }

    @staticmethod
    def build(currency: str) -> Currency:
        if currency in CurrencyBuilder.CURRENCIES:
            return CurrencyBuilder.CURRENCIES[currency]
        msg = f"Invalid currency: {currency}"
        raise InvalidCurrencyError(msg)


class FiatValue:
    def __init__(self, amount: float = 0, currency: Currency = Currency.ZLOTY) -> None:
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        if self.currency != other.currency:
            msg = f"Cannot add different currencies: {self.currency} and {other.currency}"
            raise InvalidCurrencyError(msg)
        new_amount = round(self.amount + other.amount, 2)
        return FiatValue(new_amount, self.currency)

    def __sub__(self, other):
        return self.__add__(other * -1)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            new_amount = round(self.amount * other, 2)
            return FiatValue(new_amount, self.currency)
        msg = "Cannot multiply by non-numeric value"
        raise ValueError(msg)

    def __gt__(self, other):
        if self.currency != other.currency:
            msg = "Cannot compare different currencies"
            raise InvalidCurrencyError(msg)
        return self.amount > other.amount

    def __lt__(self, other):
        if self.currency != other.currency:
            msg = "Cannot compare different currencies"
            raise InvalidCurrencyError(msg)
        return self.amount < other.amount

    def __ge__(self, other):
        return not self.__lt__(other)

    def __le__(self, other):
        return not self.__gt__(other)

    def __str__(self) -> str:
        return f"{self.amount} {self.currency}"

    def __repr__(self) -> str:
        return f"{self.amount} {self.currency}"

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
