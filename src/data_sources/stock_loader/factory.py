from typing import ClassVar

import pendulum

from domain.currency_exchange_service.currencies import FiatValue
from domain.stock.operations.dividend import Dividend
from domain.stock.operations.operation import Operation, OperationType
from domain.stock.operations.service_fee import ServiceFee
from domain.stock.operations.stock_split import StockSplit
from domain.transactions.action import Action
from domain.transactions.asset import AssetValue
from domain.transactions.transaction import Transaction


class OperationFactory:
    _creators: ClassVar = {
        OperationType.SERVICE_FEE: lambda date, _, fiat_value: ServiceFee(date=date, value=fiat_value),
        OperationType.DIVIDEND: lambda date, _, fiat_value: Dividend(date=date, value=fiat_value),
        OperationType.STOCK_SPLIT: lambda date, asset, _: StockSplit(
            date=date,
            stock=asset.asset_name,
            ratio=int(asset.amount),
        ),
        OperationType.BUY: lambda date, asset, fiat_value: Transaction(
            date=date,
            action=Action.BUY,
            asset=asset,
            fiat_value=fiat_value,
        ),
        OperationType.SELL: lambda date, asset, fiat_value: Transaction(
            date=date,
            action=Action.SELL,
            asset=asset,
            fiat_value=fiat_value,
        ),
    }

    @classmethod
    def create_operation(
        cls,
        operation_type: OperationType,
        date: pendulum.DateTime,
        asset: AssetValue | None = None,
        fiat_value: FiatValue | None = None,
    ) -> Operation:
        creator = cls._creators.get(operation_type)
        if not creator:
            msg = f"Invalid operation type: {operation_type}"
            raise ValueError(msg)

        return creator(date, asset, fiat_value)
