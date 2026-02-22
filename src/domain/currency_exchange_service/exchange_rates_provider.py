import json
from collections import defaultdict

import pendulum
import requests
from loguru import logger

from domain.calendar_service.calendar import (
    current_year,
    year_end,
    year_start,
    yesterday,
)
from domain.currency_exchange_service.currencies import Currency


class ExchangeRatesProvider:
    NBP_API_URL = "https://api.nbp.pl/api/exchangerates/rates/a/{currency}/{start_date}/{end_date}/?format=json"

    def __init__(self) -> None:
        self._rates = defaultdict(dict)

    def get_rate(self, currency: Currency, day: pendulum.Date) -> float:
        if currency not in self._rates or day not in self._rates[currency]:
            self._rates[currency].update(self._fetch_rates(currency, day.year))

        if day not in self._rates[currency]:
            msg = f"No rate for {currency} on {day}"
            raise ValueError(msg)

        return self._rates[currency][day]

    def _fetch_rates(self, currency: str, year: int) -> dict[pendulum.Date, float]:
        start_date = year_start(year)
        end_date = year_end(year) if year < current_year() else yesterday()

        api_url = self._prepare_url(currency, start_date, end_date)
        logger.debug("Querying NBP API: {}", api_url)
        payload = self._fetch_payload(api_url)
        return self._parse(payload)

    def _prepare_url(self, currency: str, start_date: pendulum.Date, end_date: pendulum.Date) -> str:
        return self.NBP_API_URL.format(currency=currency, start_date=start_date, end_date=end_date)

    def _fetch_payload(self, api_url: str) -> dict[str, any]:
        response = requests.get(api_url)
        response.raise_for_status()
        return json.loads(response.text)

    def _parse(self, payload: dict[str, any]) -> dict[pendulum.Date, float]:
        rates = {pendulum.parse(rate["effectiveDate"]).date(): rate["mid"] for rate in payload["rates"]}
        logger.debug(
            f"Fetched rates for {len(rates)} days",
        )
        return rates
