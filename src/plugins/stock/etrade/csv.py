import csv

import pendulum
from loguru import logger

from domain.transactions.action import Action
from domain.transactions.asset import AssetValue
from domain.transactions.transaction import Transaction
from plugins.stock.etrade.row_parser import FiatValueParser


class CsvService:
    @classmethod
    def read(cls, file_path: str) -> list[Transaction]:
        transactions = []
        logger.info(f"Reading transactions from {file_path}...")
        with open(file_path) as csvfile:
            reader = csv.DictReader(csvfile, delimiter=",")
            for row in reader:
                if row["Record Type"] == "Summary":
                    continue
                buy, sell = cls.parse_row(row)
                transactions.extend((buy, sell))

        logger.info(f"Parsed {len(transactions)} transactions")
        return transactions

    @classmethod
    def parse_row(cls, row: dict) -> tuple[Transaction, Transaction]:
        buy = cls._buy_transaction(row)
        logger.debug(f"Parsed buy transaction: {buy}")

        sell = cls._sell_transaction(row)
        logger.debug(f"Parsed sell transaction: {sell}")

        return buy, sell

    @classmethod
    def _buy_transaction(cls, row: dict) -> Transaction:
        return Transaction(
            asset=cls._asset(row),
            fiat_value=cls._buy_cost(row),
            action=Action.BUY,
            date=pendulum.parse(str(row["Date Acquired"]), strict=False),
        )

    @classmethod
    def _sell_transaction(cls, row: dict) -> Transaction:
        return Transaction(
            asset=cls._asset(row),
            fiat_value=cls._sell_cost(row),
            action=Action.SELL,
            date=pendulum.parse(str(row["Date Sold"]), strict=False),
        )

    @classmethod
    def _asset(cls, row: dict) -> AssetValue:
        quantity = float(row["Qty."])
        stock_name = row["Symbol"]
        return AssetValue(quantity, stock_name)

    def _buy_cost(self: dict) -> float:
        return FiatValueParser.parse(self["Acquisition Cost"])

    def _sell_cost(self: dict) -> float:
        return FiatValueParser.parse(self["Total Proceeds"])
