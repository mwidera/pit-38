import csv

import pendulum
from loguru import logger

from domain.currency_exchange_service.currencies import (
    CurrencyBuilder,
    FiatValue,
    InvalidCurrencyError,
)
from domain.transactions import Action, AssetValue, Transaction


class Loader:
    @classmethod
    def load(cls, file_path: str) -> list[Transaction]:
        transactions = []
        logger.info(f"Loading transactions from {file_path}...")

        with open(file_path) as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                transaction = cls._parse_row(row)
                if transaction:
                    logger.debug(f"Parsed transaction: {transaction}")
                    transactions.append(transaction)

        logger.info(f"Loaded {len(transactions)} transactions")
        return transactions

    @classmethod
    def _parse_row(cls, row: dict) -> Transaction | None:
        try:
            return Transaction(
                asset=cls._asset_value(row),
                fiat_value=cls._fiat_value(row),
                action=cls._action(row),
                date=cls._datetime(row),
            )
        except (ValueError, KeyError) as e:
            logger.warning(f"Skipping invalid row: {row}. Error: {e!s}")
            return None

    @classmethod
    def _asset_value(cls, row: dict) -> AssetValue:
        try:
            amount = float(row["amount"])
            symbol = row["symbol"]
            if not symbol:
                msg = "Cryptocurrency symbol cannot be empty"
                raise ValueError(msg)
            return AssetValue(amount, symbol)
        except (ValueError, KeyError) as e:
            msg = f"Failed to parse cryptocurrency value: {e!s}"
            raise ValueError(msg) from e

    @classmethod
    def _fiat_value(cls, row: dict) -> FiatValue:
        try:
            amount = float(row["fiat_value"])
            currency = CurrencyBuilder.build(row["currency"])
            return FiatValue(amount, currency)
        except (ValueError, KeyError) as e:
            msg = f"Failed to parse fiat value: {e!s}"
            raise ValueError(msg) from e
        except InvalidCurrencyError as e:
            msg = f"Failed to parse currency: {e!s}"
            raise ValueError(msg) from e

    @classmethod
    def _action(cls, row: dict) -> Action:
        try:
            action = row["operation"]
            if action not in Action.available_actions():
                msg = f"Unknown operation: {action}"
                raise ValueError(msg)
            return Action[action]
        except (KeyError, ValueError) as e:
            msg = f"Failed to parse operation type: {e!s}"
            raise ValueError(msg) from e

    @classmethod
    def _datetime(cls, row: dict) -> pendulum.DateTime:
        try:
            return pendulum.parse(row["date"])
        except (ValueError, KeyError) as e:
            msg = f"Failed to parse date: {e!s}"
            raise ValueError(msg) from e
