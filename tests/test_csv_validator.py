import os
import tempfile
from unittest import TestCase

from data_sources.crypto_loader.csv_validator import CsvValidator


class TestCsvValidator(TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.mkdtemp()
        self.valid_csv_content = """date,operation,amount,symbol,fiat_value,currency
2025-01-10 12:34:10,BUY,0.02000000,BTC,8000.00,PLN
2025-01-11 09:01:22,SELL,0.00240000,BTC,960.00,PLN"""

    def tearDown(self) -> None:
        for file in os.listdir(self.temp_dir):
            os.remove(os.path.join(self.temp_dir, file))
        os.rmdir(self.temp_dir)

    def _create_temp_file(self, content: str) -> str:
        with tempfile.NamedTemporaryFile(mode="w", delete=False, dir=self.temp_dir) as f:
            f.write(content)
            return f.name

    def test_valid_csv(self) -> None:
        file_path = self._create_temp_file(self.valid_csv_content)
        errors = CsvValidator.validate(file_path)
        assert len(errors) == 0

    def test_missing_columns(self) -> None:
        content = """date,operation,amount,fiat_value,currency
2025-01-10 12:34:10,BUY,0.02000000,8000.00,PLN"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 1
        assert "Missing required columns: symbol" in str(errors[0])

    def test_invalid_date_format(self) -> None:
        content = """date,operation,amount,symbol,fiat_value,currency
invalid_date,BUY,0.02000000,BTC,8000.00,PLN"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 1
        assert "Invalid date format" in str(errors[0])

    def test_invalid_operation(self) -> None:
        content = """date,operation,amount,symbol,fiat_value,currency
2025-01-10 12:34:10,INVALID,0.02000000,BTC,8000.00,PLN"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 1
        assert "Operation must be one of: BUY, SELL" in str(errors[0])

    def test_invalid_amount(self) -> None:
        content = """date,operation,amount,symbol,fiat_value,currency
2025-01-10 12:34:10,BUY,-0.02000000,BTC,8000.00,PLN"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 1
        assert "Amount must be positive" in str(errors[0])

    def test_empty_symbol(self) -> None:
        content = """date,operation,amount,symbol,fiat_value,currency
2025-01-10 12:34:10,BUY,0.02000000,,8000.00,PLN"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 1
        assert "Symbol cannot be empty" in str(errors[0])

    def test_invalid_fiat_value(self) -> None:
        content = """date,operation,amount,symbol,fiat_value,currency
2025-01-10 12:34:10,BUY,0.02000000,BTC,invalid,PLN"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 1
        assert "could not convert string to float" in str(errors[0])

    def test_invalid_currency(self) -> None:
        content = """date,operation,amount,symbol,fiat_value,currency
2025-01-10 12:34:10,BUY,0.02000000,BTC,8000.00,XYZ"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 1
        assert "Row 1: Invalid value 'XYZ' in column 'currency'" in str(errors[0])

    def test_multiple_errors(self) -> None:
        content = """date,operation,amount,symbol,fiat_value,currency
invalid_date,INVALID,-0.02000000,,invalid,XYZ"""

        file_path = self._create_temp_file(content)
        errors = CsvValidator.validate(file_path)

        assert len(errors) == 6  # date, operation, amount, symbol, fiat_value, currency

    def test_nonexistent_file(self) -> None:
        errors = CsvValidator.validate("nonexistent_file.csv")

        assert len(errors) == 1
        assert "Failed to read CSV file" in str(errors[0])
