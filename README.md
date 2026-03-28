# PIT-38/8c: Polish Stock & Crypto Tax Calculator

## Environment Setup

### 1. Install Python 3

Make sure you have Python 3 installed on your system.

### 2. Install `uv` (Dependency Manager)

[`uv`](https://github.com/astral-sh/uv) is a fast Python package/dependency manager. Install it globally:

```bash
pip install uv
# or, with pipx (recommended):
pipx install uv
```

### 3. Install Project Dependencies

Use `uv` to create a virtual environment and install all dependencies:

```bash
uv venv .venv
uv pip install -r requirements.txt
```

### 4. (Optional) Activate the Virtual Environment

```bash
source .venv/bin/activate
```

---

## Using the Makefile

This project provides a `Makefile` for common tasks. You can use these commands instead of running Python scripts directly:

- **Format code:**

   ```bash
   make format
   ```

- **Lint code:**

   ```bash
   make lint
   ```

- **Run tests:**

   ```bash
   make test
   ```

- **Run stock tax calculation:**

   ```bash
   make stock
   ```

- **Run crypto tax calculation:**

   ```bash
   make crypto
   ```

---

## How to calculate tax on stocks in Poland / Jak obliczyć podatek od akcji w Polsce

### English

1. Prepare the environment (see the section above)

2. Prepare data in standardized format:
    - Use the appropriate plugin for your broker:

       ```bash
       uv run python -m plugins.stock.revolut --input-path <export_path> --output-path <output_path>
       uv run python -m plugins.stock.etrade --input-path <export_path> --output-path <output_path>
       ```

    - You can prepare multiple files from different brokers.
    - You can also prepare a file manually in the format matching the example in `src/data_sources/stock_loader/example_format.csv`.

3. Run the tax calculation script:

   ```bash
   uv run python -m stock -f <file1> -f <file2> -f <file3> -y 2022
   # or using Makefile:
   make stock
   ```

   - `-f` specifies files with transactions in standardized format
   - `-y 2022` specifies the year for tax calculation (optional, defaults to previous year)

4. For more options use:

   ```bash
   uv run python -m stock --help
   ```

### Polski

1. Przygotuj środowisko (patrz sekcja powyżej)

2. Przygotuj dane w ustandaryzowanym formacie:
   - Użyj odpowiedniego pluginu dla swojego brokera:

     ```bash
     uv run python -m plugins.stock.revolut --input-path <sciezka_do_eksportu> --output-path <sciezka_wyjsciowa>
     ```

   - Możesz przygotować kilka plików od różnych brokerów
   - Możesz też przygotować plik ręcznie w formacie zgodnym z przykładem w `src/data_sources/stock_loader/example_format.csv`

3. Uruchom skrypt obliczający podatek:

   ```bash
   uv run python -m stock -f <plik1> -f <plik2> -f <plik3> -y 2022
   # lub użyj Makefile:
   make stock
   ```

   gdzie:
   - `-f` określa pliki z transakcjami w ustandaryzowanym formacie
   - `-y 2022` określa rok, dla którego obliczany jest podatek (opcjonalne, domyślnie poprzedni rok)

4. Więcej opcji znajdziesz używając:

   ```bash
   uv run python -m stock --help
   ```

## How to calculate tax on crypto in Poland / Jak obliczyć podatek od kryptowalut w Polsce

### English

1. Prepare the environment (see the section above)

2. Prepare data in standardized format:
    - Use the appropriate plugin for your broker:

       ```bash
       uv run python -m plugins.crypto.revolut --input-path <export_path> --output-path <output_path>
       ```

    - You can prepare multiple files from different brokers.
    - You can also prepare a file manually in the format matching the example in `src/data_sources/crypto_loader/example_format.csv`.

3. Run the tax calculation script:

   ```bash
   uv run python -m crypto -f <file1> -f <file2> -f <file3> -y 2022
   # or using Makefile:
   make crypto
   ```

   - `-f` specifies files with transactions in standardized format
   - `-y 2022` specifies the year for tax calculation (optional, defaults to previous year)

4. For more options use:

   ```bash
   uv run python -m crypto --help
   ```

### Polski

1. Przygotuj środowisko (patrz sekcja powyżej)

2. Przygotuj dane w ustandaryzowanym formacie:
   - Użyj odpowiedniego pluginu dla swojego brokera (np. Revolut):

     ```bash
     uv run python -m plugins.crypto.revolut --input-path <sciezka_do_eksportu> --output-path <sciezka_wyjsciowa>
     ```

   - Możesz przygotować kilka plików od różnych brokerów
   - Możesz też przygotować plik ręcznie w formacie zgodnym z przykładem w `src/data_sources/crypto_loader/example_format.csv`

3. Uruchom skrypt obliczający podatek:

   ```bash
   uv run python -m crypto -f <plik1> -f <plik2> -f <plik3> -y 2022
   # lub użyj Makefile:
   make crypto
   ```

   gdzie:
   - `-f` określa pliki z transakcjami w ustandaryzowanym formacie
   - `-y 2022` określa rok, dla którego obliczany jest podatek (opcjonalne, domyślnie poprzedni rok)

4. Więcej opcji znajdziesz używając:

   ```bash
   uv run python -m crypto --help
   ```
