from unittest import TestCase

from domain.stock.profit.per_stock_calculator import PerStockProfitCalculator
from tests.utils import StubExchanger, apple, buy, sell, usd, zl


class TestPerStockProfitCalculator(TestCase):
    def test_only_purchases(self) -> None:
        calculator = PerStockProfitCalculator(StubExchanger())
        transactions = [
            buy(apple(1), usd(100), "2020-01-01 12:00"),
            buy(apple(10), usd(100), "2020-11-01 12:00"),
        ]
        profit = calculator.calculate_cost_and_income(transactions)

        assert profit.get_cost(2020) == zl(0)
        assert profit.get_income(2020) == zl(0)

    def test_sell_the_same_year(self) -> None:
        calculator = PerStockProfitCalculator(StubExchanger())
        transactions = [
            buy(apple(1), usd(100), "2020-01-01 12:00"),
            sell(apple(1), usd(200), "2020-02-01 12:00"),
        ]
        profit = calculator.calculate_cost_and_income(transactions)

        assert profit.get_cost(2020) == zl(400)
        assert profit.get_income(2020) == zl(800)

    def test_sell_next_year(self) -> None:
        calculator = PerStockProfitCalculator(StubExchanger())
        transactions = [
            buy(apple(1), usd(100), "2020-01-01 12:00"),
            sell(apple(1), usd(200), "2021-02-01 12:00"),
        ]
        profit = calculator.calculate_cost_and_income(transactions)

        assert profit.get_cost(2020) == zl(0)
        assert profit.get_income(2020) == zl(0)

        assert profit.get_cost(2021) == zl(400)
        assert profit.get_income(2021) == zl(800)

    def test_sell_next_year_and_buy(self) -> None:
        calculator = PerStockProfitCalculator(StubExchanger())
        transactions = [
            buy(apple(1), usd(100), "2020-01-01 12:00"),
            sell(apple(1), usd(200), "2021-02-01 12:00"),
            buy(apple(1), usd(100), "2021-03-01 12:00"),
        ]
        profit = calculator.calculate_cost_and_income(transactions)

        assert profit.get_cost(2020) == zl(0)
        assert profit.get_income(2020) == zl(0)

        assert profit.get_cost(2021) == zl(400)
        assert profit.get_income(2021) == zl(800)

    def test_multiple_buys(self) -> None:
        calculator = PerStockProfitCalculator(StubExchanger())
        transactions = [
            buy(apple(1), usd(100), "2020-01-01 12:00"),
            buy(apple(1), usd(100), "2020-02-01 12:00"),
            buy(apple(1), usd(100), "2020-03-01 12:00"),
            sell(apple(3), usd(200), "2020-12-01 12:00"),
        ]
        profit = calculator.calculate_cost_and_income(transactions)

        assert profit.get_cost(2020) == zl(1200)
        assert profit.get_income(2020) == zl(800)

    def test_multiple_buys_and_sells(self) -> None:
        calculator = PerStockProfitCalculator(StubExchanger())
        transactions = [
            buy(apple(1), usd(100), "2020-01-01 12:00"),
            buy(apple(1), usd(100), "2020-02-01 12:00"),
            buy(apple(1), usd(100), "2020-03-01 12:00"),
            sell(apple(1), usd(200), "2020-04-01 12:00"),
            # 2021
            buy(apple(1), usd(50), "2021-01-01 12:00"),
            sell(apple(3), usd(200), "2021-02-01 12:00"),
        ]
        profit = calculator.calculate_cost_and_income(transactions)

        assert profit.get_cost(2020) == zl(400)
        assert profit.get_income(2020) == zl(800)

        assert profit.get_cost(2021) == zl(1000)
        assert profit.get_income(2021) == zl(800)

    def test_regression(self) -> None:
        calculator = PerStockProfitCalculator(StubExchanger())
        transactions = [
            buy(apple(34.24657534), usd(1000), "2022-02-01 12:00"),
            buy(apple(127.388535), usd(4000), "2022-02-04 12:00"),
            sell(apple(161.6351104), usd(5500), "2022-03-01 12:00"),
        ]

        profit = calculator.calculate_cost_and_income(transactions)

        assert profit.get_cost(2022) == zl(20000)
        assert profit.get_income(2022) == zl(22000)
