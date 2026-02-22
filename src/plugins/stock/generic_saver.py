import csv
import pathlib
from typing import Any, ClassVar

from domain.stock.operations.dividend import Dividend
from domain.stock.operations.service_fee import ServiceFee
from domain.stock.operations.stock_split import StockSplit
from domain.transactions import Transaction

from .formatters import (
    DividendFormatter,
    ServiceFeeFormatter,
    StockSplitFormatter,
    TransactionFormatter,
)


class GenericCsvSaver:
    FORMATTERS: ClassVar = {
        formatter.item_type(): formatter
        for formatter in [
            TransactionFormatter(),
            StockSplitFormatter(),
            ServiceFeeFormatter(),
            DividendFormatter(),
        ]
    }

    @staticmethod
    def _format_item(
        item: Transaction | StockSplit | ServiceFee | Dividend,
    ) -> dict[str, Any]:
        formatter = GenericCsvSaver.FORMATTERS.get(type(item))
        if not formatter:
            msg = f"Unsupported item type: {type(item)}"
            raise ValueError(msg)
        return formatter.format(item)

    @staticmethod
    def _write_entries(entries: list[dict[str, Any]], writer: csv.DictWriter) -> None:
        for entry in entries:
            writer.writerow(entry)

    @staticmethod
    def save(
        transactions: list[Transaction],
        operations: list[StockSplit | ServiceFee | Dividend],
        file_path: str,
    ) -> None:
        file_path = pathlib.Path(file_path)
        with file_path.open(mode="w", newline="") as csvfile:
            writer = csv.DictWriter(
                csvfile,
                fieldnames=[
                    "date",
                    "operation",
                    "amount",
                    "symbol",
                    "fiat_value",
                    "currency",
                ],
            )
            writer.writeheader()

            all_entries = [GenericCsvSaver._format_item(t) for t in transactions] + [
                GenericCsvSaver._format_item(o) for o in operations
            ]

            all_entries.sort(key=lambda x: x["date"])
            GenericCsvSaver._write_entries(all_entries, writer)
