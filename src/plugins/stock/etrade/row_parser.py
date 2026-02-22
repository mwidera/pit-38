from typing import ClassVar

from loguru import logger

from domain.currency_exchange_service.currencies import Currency, FiatValue


class FiatValueParser:
    SYMBOL_TO_CURRENCY: ClassVar = {
        "$": Currency.DOLLAR,
        "€": Currency.EURO,
    }

    @classmethod
    def _resolve_currency(cls, raw_currency: str) -> Currency:
        currency_symbol = raw_currency[0]
        return cls.SYMBOL_TO_CURRENCY.get(currency_symbol)

    @classmethod
    def _clean_up_raw_number(cls, raw_fiat_value: str) -> str:
        without_currency_symbol = raw_fiat_value[1:]
        without_spaces = without_currency_symbol.replace(" ", "").replace("\xa0", "")
        return without_spaces.replace(",", ".")

    @classmethod
    def parse(cls, raw_fiat_value: str) -> FiatValue:
        logger.debug(f"Parsing fiat value: {raw_fiat_value}")
        currency = cls._resolve_currency(raw_fiat_value)
        cleaned_raw_number = cls._clean_up_raw_number(raw_fiat_value)

        return FiatValue(amount=float(cleaned_raw_number), currency=currency)
