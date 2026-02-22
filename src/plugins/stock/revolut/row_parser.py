import re
from typing import ClassVar

import pendulum

from domain.currency_exchange_service.currencies import CurrencyBuilder, FiatValue
from domain.stock.operations.operation import OperationType
from domain.transactions import Transaction


class RowParser:
    OPERATIONS: ClassVar = {
        "BUY - MARKET": OperationType.BUY,
        "BUY - LIMIT": OperationType.BUY,
        "SELL - MARKET": OperationType.SELL,
        "SELL - LIMIT": OperationType.SELL,
        "DIVIDEND": OperationType.DIVIDEND,
        "CUSTODY FEE": OperationType.SERVICE_FEE,
        "STOCK SPLIT": OperationType.STOCK_SPLIT,
    }

    @classmethod
    def parse(cls, row: dict) -> Transaction:
        raise NotImplementedError

    @classmethod
    def _fiat_value(cls, row: dict) -> FiatValue:

        currency = CurrencyBuilder.build(row["Currency"])
        amount_row = row["Total Amount"]
        amount_row = amount_row.removeprefix("-")
        # Extract numeric part (handles cases like 'SD 4.04', '$1,003.01', etc.)
        amount_match = re.search(r"[\d,.]+", amount_row)
        if not amount_match:
            msg = f"Unable to parse amount: {amount_row}"
            raise ValueError(msg)
        amount_str = amount_match.group().replace(",", "")
        amount = float(amount_str)
        return FiatValue(amount, currency)

    @classmethod
    def _stock(cls, row: dict) -> str:
        return row["Ticker"]

    @classmethod
    def _date(cls, row: dict) -> pendulum.DateTime:
        return pendulum.parse(row["Date"])

    @classmethod
    def _operation_type(cls, row: dict) -> OperationType:
        return cls.OPERATIONS.get(row["Type"])
