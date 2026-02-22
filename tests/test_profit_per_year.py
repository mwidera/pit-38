from unittest import TestCase

from domain.tax_service.profit_per_year import ProfitPerYear
from tests.utils import zl


class TestProfitPerYear(TestCase):
    def test_add_income(self) -> None:
        profit = ProfitPerYear()
        profit.add_income(2020, zl(100))
        profit.add_income(2020, zl(100))

        assert profit.get_income(2020) == zl(200)

    def test_add_cost(self) -> None:
        profit = ProfitPerYear()
        profit.add_cost(2020, zl(100))
        profit.add_cost(2020, zl(100))

        assert profit.get_cost(2020) == zl(200)

    def test_get_profit(self) -> None:
        profit = ProfitPerYear()
        profit.add_income(2020, zl(100))
        profit.add_cost(2020, zl(50))

        assert profit.get_profit(2020) == zl(50)

    def test_add(self) -> None:
        profit1 = ProfitPerYear()
        profit1.add_income(2020, zl(100))
        profit1.add_cost(2020, zl(50))

        profit2 = ProfitPerYear()
        profit2.add_income(2020, zl(100))
        profit2.add_cost(2020, zl(50))

        profit3 = profit1 + profit2

        assert profit3.get_income(2020) == zl(200)
        assert profit3.get_cost(2020) == zl(100)
