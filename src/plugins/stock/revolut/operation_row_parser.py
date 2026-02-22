from typing import ClassVar

import pendulum

from domain.stock.operations.dividend import Dividend
from domain.stock.operations.operation import Operation, OperationType
from domain.stock.operations.service_fee import ServiceFee
from domain.stock.operations.stock_split import StockSplit
from plugins.stock.revolut.row_parser import RowParser


class OperationRowParser(RowParser):
    OPERATIONS_HANDLED: ClassVar = {
        OperationType.DIVIDEND,
        OperationType.SERVICE_FEE,
        OperationType.STOCK_SPLIT,
    }
    SPLIT_RATIO_PARTS: int = 2

    @classmethod
    def parse(cls, row: dict) -> Operation:
        operation_type = cls._operation_type(row)
        if operation_type not in cls.OPERATIONS_HANDLED:
            return None
        if operation_type == OperationType.DIVIDEND:
            return cls._parse_dividend(row)
        if operation_type == OperationType.SERVICE_FEE:
            return cls._parse_service_fee(row)
        if operation_type == OperationType.STOCK_SPLIT:
            return cls._parse_stock_split(row)
        return None

    @classmethod
    def _parse_service_fee(cls, row: dict) -> ServiceFee:
        return ServiceFee(date=cls._date(row), value=cls._fiat_value(row))

    @classmethod
    def _parse_dividend(cls, row: dict) -> Dividend:
        return Dividend(date=cls._date(row), value=cls._fiat_value(row))

    @classmethod
    def _parse_stock_split(cls, row: dict) -> StockSplit:
        date = cls._date(row)
        stock = cls._stock(row)
        ratio = cls._ratio(date, stock)
        return StockSplit(date=date, stock=stock, ratio=ratio)

    @classmethod
    def _ratio(cls, date: pendulum.Date, stock: str) -> int | tuple[int, int] | None:
        split_ratio = input(
            f"Enter split ratio for stock {stock} on {date.to_date_string()} "
            f"(e.g. if 20 shares for 1 - 20:1 - then type 20 or 8:9):",
        )
        if ":" in split_ratio:
            parts = split_ratio.split(":")
            if len(parts) == cls.SPLIT_RATIO_PARTS:
                try:
                    a = int(parts[0])
                    b = int(parts[1])
                except ValueError as err:
                    msg = f"Invalid split ratio format: {split_ratio}"
                    raise ValueError(msg) from err
                else:
                    return (a, b)
            else:
                msg = f"Invalid split ratio format: {split_ratio}"
                raise ValueError(msg)
        else:
            try:
                return int(split_ratio)
            except ValueError as err:
                msg = f"Invalid split ratio format: {split_ratio}"
                raise ValueError(msg) from err
