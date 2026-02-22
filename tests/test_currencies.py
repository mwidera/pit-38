from unittest import TestCase

import pytest

from domain.currency_exchange_service.currencies import (
    Currency,
    FiatValue,
    InvalidCurrencyError,
)
from tests.utils import usd, zl


class TestFiatValue(TestCase):
    def test_add(self) -> None:
        a = usd(100)
        b = usd(200)

        assert a + b == FiatValue(300, Currency.DOLLAR)

    def test_add_different_currencies(self) -> None:
        a = usd(100)
        b = zl(200)

        with pytest.raises(InvalidCurrencyError):
            a + b

    def test_mul(self) -> None:
        a = usd(100)

        assert a * 2 == FiatValue(200, Currency.DOLLAR)

    def test_mul_by_non_numeric(self) -> None:
        a = usd(100)

        with pytest.raises(ValueError):
            a * "a"

    def test_gt(self) -> None:
        a = usd(100)
        b = usd(200)

        assert b > a

    def test_gt_different_currencies(self) -> None:
        a = usd(100)
        b = zl(200)

        with pytest.raises(InvalidCurrencyError):
            _ = a > b
