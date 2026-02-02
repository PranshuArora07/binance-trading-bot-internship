# Binance Futures Trading Bot (Testnet)

A command-line trading bot built in **Python** that places orders on **Binance USDT-M Futures Testnet**.  
This project was developed as part of a **Python Developer Internship assignment**, focusing on clean code, validation, logging, and API integration.

---

## 🚀 Features

- Binance Futures **Testnet (USDT-M)** support
- Market Orders (BUY / SELL)
- Limit Orders (BUY / SELL)
- CLI-based interface
- Input validation with clear error messages
- Structured logging to `bot.log`
- Modular, reusable project structure

---

## 🧩 Tech Stack

- Python 3.x
- python-binance
- argparse
- python-dotenv
- Binance Futures REST API

---

## 📁 Project Structure

# Binance Futures Trading Bot (Testnet)

A command-line trading bot built in **Python** that places orders on **Binance USDT-M Futures Testnet**.  
This project was developed as part of a **Python Developer Internship assignment**, focusing on clean code, validation, logging, and API integration.

---

## 🚀 Features

- Binance Futures **Testnet (USDT-M)** support
- Market Orders (BUY / SELL)
- Limit Orders (BUY / SELL)
- CLI-based interface
- Input validation with clear error messages
- Structured logging to `bot.log`
- Modular, reusable project structure

---

## 🧩 Tech Stack

- Python 3.x
- python-binance
- argparse
- python-dotenv
- Binance Futures REST API

---

## 📁 Project Structure

# Binance Futures Trading Bot (Testnet)

A command-line trading bot built in **Python** that places orders on **Binance USDT-M Futures Testnet**.  
This project was developed as part of a **Python Developer Internship assignment**, focusing on clean code, validation, logging, and API integration.

---

## 🚀 Features

- Binance Futures **Testnet (USDT-M)** support
- Market Orders (BUY / SELL)
- Limit Orders (BUY / SELL)
- CLI-based interface
- Input validation with clear error messages
- Structured logging to `bot.log`
- Modular, reusable project structure

---

## 🧩 Tech Stack

- Python 3.x
- python-binance
- argparse
- python-dotenv
- Binance Futures REST API

---

## 📁 Project Structure

binance-trading-bot/
│
├── cli.py                   # CLI entry point for placing orders
├── requirements.txt         # Python dependencies
├── README.md                # Project documentation
├── bot.log                  # Application logs (sample included)
├── .gitignore               # Git ignore file (.env, venv, etc.)
│
└── src/
    ├── client.py            # Binance Futures Testnet API client
    ├── market_orders.py     # Market order placement logic
    ├── limit_orders.py      # Limit order placement logic
    ├── validators.py        # Input validation functions
    └── logging_config.py    # Logging configuration


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/binance-trading-bot.git
cd binance-trading-bot

2️⃣ Create & Activate Virtual Environment
    python -m venv venv
    Windows
        venv\Scripts\activate
    Mac / Linux
        source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Binance Testnet API Keys

Create a .env file in the project root:

BINANCE_API_KEY=your_testnet_api_key
BINANCE_SECRET_KEY=your_testnet_secret_key


⚠️ Use Binance Futures Testnet keys only
⚠️ .env is excluded via .gitignore

▶️ How to Run

All commands must be executed from the project root.

▶ Market Order
python cli.py BTCUSDT BUY MARKET 0.01


Sample Output

Order Placed Successfully
Order ID     : 123456789
Status       : FILLED
Executed Qty : 0.01
Avg Price    : 73950.5

▶ Limit Order
python cli.py BTCUSDT SELL LIMIT 0.01 80000


Sample Output

Order Placed Successfully
Order ID     : 987654321
Status       : NEW
Executed Qty : 0
Limit Price  : 80000

✅ Input Validation

The bot validates all inputs before placing orders:

Symbol must end with USDT (e.g., BTCUSDT)

Side must be BUY or SELL

Order type must be MARKET or LIMIT

Quantity must be greater than 0

Price is required for LIMIT orders

Invalid inputs are rejected with clear messages.

📝 Logging

Logs are written to bot.log

Includes:

Order requests

API responses

Errors & exceptions

Log format:

YYYY-MM-DD HH:MM:SS | LEVEL | message

🧠 Assumptions

This project uses Binance Futures Testnet, not real funds

No leverage or margin configuration

Intended for evaluation and learning purposes

Binance minimum quantity and price rules apply

🔮 Possible Enhancements

Stop-Limit orders

OCO orders

TWAP / Grid strategies

Enhanced CLI UX

Simple UI dashboard

📚 References

Binance Futures API Docs
https://binance-docs.github.io/apidocs/futures/en/

Binance Futures Testnet
https://testnet.binancefuture.com/

