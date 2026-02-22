from typing import ClassVar

from loguru import logger

from domain.stock.operations.operation import OperationType
from domain.transactions import AssetValue, Transaction
from plugins.stock.revolut.row_parser import RowParser


class TransactionRowParser(RowParser):
    OPERATIONS_HANDLED: ClassVar = (
        OperationType.BUY,
        OperationType.SELL,
    )

    @classmethod
    def parse(cls, row: dict) -> Transaction:
        operation_type = cls._operation_type(row)
        if operation_type not in cls.OPERATIONS_HANDLED:
            return None

        transaction = cls._parse_transaction(row)
        logger.debug(f"Parsed transaction: {transaction}")
        return transaction

    @classmethod
    def _parse_transaction(cls, row: dict) -> Transaction:
        return Transaction(
            asset=cls._asset(row),
            fiat_value=cls._fiat_value(row),
            action=cls._operation_type(row),
            date=cls._date(row),
        )

    @classmethod
    def _asset(cls, row: dict) -> AssetValue:
        return AssetValue(cls._quantity(row), cls._stock(row))

    @classmethod
    def _quantity(cls, row: dict) -> float:
        return float(row["Quantity"])
