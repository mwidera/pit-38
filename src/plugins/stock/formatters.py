from abc import ABC, abstractmethod
from typing import Any

from domain.stock.operations.dividend import Dividend
from domain.stock.operations.service_fee import ServiceFee
from domain.stock.operations.stock_split import StockSplit
from domain.transactions import Transaction


class BaseFormatter(ABC):
    @abstractmethod
    def format(self, item: Any) -> dict[str, Any]:
        pass

    @abstractmethod
    def item_type(self) -> type:
        pass


class TransactionFormatter(BaseFormatter):
    def format(self, transaction: Transaction) -> dict[str, Any]:
        return {
            "date": transaction.date.to_datetime_string(),
            "operation": transaction.action,
            "amount": f"{float(transaction.asset.amount):.8f}",
            "symbol": transaction.asset.asset_name,
            "fiat_value": f"{float(transaction.fiat_value.amount):.2f}",
            "currency": transaction.fiat_value.currency,
        }

    def item_type(self) -> type:
        return Transaction


class StockSplitFormatter(BaseFormatter):
    OPERATION = "STOCK_SPLIT"

    def format(self, operation: StockSplit) -> dict[str, Any]:
        return {
            "date": operation.date.to_datetime_string(),
            "operation": self.OPERATION,
            "amount": operation.ratio,
            "symbol": operation.stock,
            "fiat_value": "",
            "currency": "",
        }

    def item_type(self) -> type:
        return StockSplit


class ServiceFeeFormatter(BaseFormatter):
    OPERATION = "SERVICE_FEE"

    def format(self, operation: ServiceFee) -> dict[str, Any]:
        return {
            "date": operation.date.to_datetime_string(),
            "operation": self.OPERATION,
            "amount": "",
            "symbol": "",
            "fiat_value": f"{operation.value.amount:.2f}",
            "currency": operation.value.currency,
        }

    def item_type(self) -> type:
        return ServiceFee


class DividendFormatter(BaseFormatter):
    OPERATION = "DIVIDEND"

    def format(self, operation: Dividend) -> dict[str, Any]:
        return {
            "date": operation.date.to_datetime_string(),
            "operation": self.OPERATION,
            "amount": "",
            "symbol": "",
            "fiat_value": f"{operation.value.amount:.2f}",
            "currency": operation.value.currency,
        }

    def item_type(self) -> type:
        return Dividend
