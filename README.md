# Binance Futures Testnet Trading Bot

This is a complete, well-structured, and reusable Python application for executing orders on the Binance Futures Testnet (USDT-M). It utilizes direct REST API calls avoiding heavy dependencies, providing robust input validation, and offering a user-friendly command-line interface.

## Prerequisites
- Python 3.8+
- Active Binance Futures Testnet account
- API Key and API Secret string for testnet operations

## Setup Instructions

1. **Clone or Download the Repository:**
   Ensure you have all the source files locally.

2. **Install Dependencies:**
   It is recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   Copy the `.env.example` file to a new file named `.env`:
   ```bash
   cp .env.example .env
   ```
   Open `.env` and replace the placeholder values with your actual testnet API credentials:
   ```
   BINANCE_API_KEY=your_actual_api_key_here
   BINANCE_API_SECRET=your_actual_api_secret_here
   ```

## Usage

The application provides a sleek CLI built with `click` and `rich`.

### General Usage
```bash
python cli.py place --help
```

### Place a MARKET Order
```bash
python cli.py place --symbol BTCUSDT --side BUY --type MARKET --quantity 0.05
```

### Place a LIMIT Order
```bash
python cli.py place --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.05 --price 65000
```

### Place a STOP Order (Bonus Feature)
A STOP order behaves uniquely on Binance Testnet depending on mark/last price. It requires a trigger price (`--stop-price`).
```bash
python cli.py place --symbol ETHUSDT --side BUY --type STOP --quantity 0.1 --price 3600 --stop-price 3500
```

## Project Design & Assumptions

- **Direct REST Implementation:** Instead of wrapping `python-binance`, the project uses bare `requests` to execute `POST /fapi/v1/order`. This highlights an understanding of how API payloads are authenticated via HMAC SHA256 signatures, making the logic completely decoupled from huge monolithic libraries.
- **Validation Constraints:** To reduce spamming error responses from Binance servers, local validators (`bot/validators.py`) check symbol types, positive numeric types, and require correct combinations of arguments depending on the order type (like `MARKET` not taking `price`, but `LIMIT` needing it).
- **Graceful Error Handling:** Handled `click` missing prompts gracefully fallback to interactive mode, allowing a smooth CLI UX if an option was omitted.
- **Logging Configuration:** Python's built-in `logging` module writes rotation-enabled log files to `logs/trading_bot.log`. Secrets are kept hidden in these logs.

## Output
When executed, you will get a colorful CLI summary along with robust and rotating logs appending execution history.
