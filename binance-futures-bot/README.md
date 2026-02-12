# Binance Futures Trading Bot (Testnet)

A simple, well-structured Python application for placing orders on Binance Futures Testnet (USDT-M). This bot supports Market and Limit orders with proper logging, error handling, and a clean CLI interface.

## 🌟 Features

- ✅ **Market & Limit Orders**: Place both market and limit orders
- ✅ **Buy & Sell Support**: Full support for both buy and sell sides
- ✅ **Clean CLI**: User-friendly command-line interface with argparse
- ✅ **Structured Code**: Separate layers for API client and CLI
- ✅ **Comprehensive Logging**: Detailed logs for all API interactions
- ✅ **Error Handling**: Robust exception handling for API and network errors
- ✅ **Input Validation**: Validates symbols, quantities, and prices
- ✅ **Testnet Only**: Safe testing environment (no real funds)

## 📋 Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account
- API credentials from Binance Futures Testnet

## 🚀 Setup

### 1. Get Binance Futures Testnet Credentials

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com/)
2. Create an account or log in
3. Generate API Key and Secret from the account settings
4. **Important**: These are testnet credentials only - no real funds involved

### 2. Clone the Repository

```bash
git clone <repository-url>
cd binance-futures-bot
```

### 3. Install Dependencies

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate

# On Windows:
venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### 4. Configure API Credentials

**Option A: Using Environment Variables (Recommended)**

```bash
# Linux/Mac:
export BINANCE_API_KEY='your_testnet_api_key'
export BINANCE_API_SECRET='your_testnet_api_secret'

# Windows:
set BINANCE_API_KEY=your_testnet_api_key
set BINANCE_API_SECRET=your_testnet_api_secret
```

**Option B: Using .env File**

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your credentials
# BINANCE_API_KEY=your_testnet_api_key
# BINANCE_API_SECRET=your_testnet_api_secret
```

Then modify `main.py` to load the .env file:

```python
# Add at the top of main.py
from dotenv import load_dotenv
load_dotenv()  # This loads the .env file
```

## 📖 Usage

### Command Syntax

```bash
python main.py --symbol <SYMBOL> --side <BUY|SELL> --type <MARKET|LIMIT> --quantity <AMOUNT> [--price <PRICE>]
```

### Parameters

| Parameter    | Required    | Description                             | Example          |
| ------------ | ----------- | --------------------------------------- | ---------------- |
| `--symbol`   | Yes         | Trading pair symbol                     | BTCUSDT, ETHUSDT |
| `--side`     | Yes         | Order side                              | BUY, SELL        |
| `--type`     | Yes         | Order type                              | MARKET, LIMIT    |
| `--quantity` | Yes         | Order quantity (base asset)             | 0.01, 0.5        |
| `--price`    | Conditional | Limit price (required for LIMIT orders) | 50000, 3000      |

### Example Commands

#### 1. Market Buy Order

Place a market order to buy 0.01 BTC:

```bash
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Expected Output:**

```
============================================================
🚀 BINANCE FUTURES TRADING BOT - TESTNET
============================================================

============================================================
📋 ORDER REQUEST SUMMARY
============================================================
Symbol:       BTCUSDT
Side:         BUY
Order Type:   MARKET
Quantity:     0.01
Current Price: ~50000.0 (Market Order)
============================================================

╔══════════════════════════════════════════════════════════════
║ ORDER EXECUTED SUCCESSFULLY
╠══════════════════════════════════════════════════════════════
║ Order ID:        12345678
║ Symbol:          BTCUSDT
║ Side:            BUY
║ Type:            MARKET
║ Status:          FILLED
║ Quantity:        0.01
║ Executed Qty:    0.01
║ Avg Price:       50000.0
║ Time:            1634567890000
╚══════════════════════════════════════════════════════════════

✅ Order executed successfully!
```

#### 2. Limit Sell Order

Place a limit order to sell 0.05 ETH at $3,000:

```bash
python main.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 3000
```

#### 3. Market Sell Order

Place a market order to sell 100 ADA:

```bash
python main.py --symbol ADAUSDT --side SELL --type MARKET --quantity 100
```

#### 4. Limit Buy Order

Place a limit order to buy 0.1 BNB at $600:

```bash
python main.py --symbol BNBUSDT --side BUY --type LIMIT --quantity 0.1 --price 600
```

## 📁 Project Structure

```
binance-futures-bot/
├── src/
│   ├── __init__.py          # Package initialization
│   ├── config.py            # Configuration and logging setup
│   ├── client.py            # Binance API client wrapper
│   └── cli.py               # Command-line interface
├── logs/                    # Log files directory (auto-created)
├── main.py                  # Application entry point
├── requirements.txt         # Python dependencies
├── .env.example            # Example environment configuration
├── .gitignore              # Git ignore rules
└── README.md               # This file
```

### Module Descriptions

#### `src/config.py`

- Manages application configuration
- Loads API credentials from environment variables
- Sets up logging to both console and file
- Validates credentials

#### `src/client.py`

- Wraps Binance Futures API operations
- Handles order placement (Market & Limit)
- Provides error handling for API calls
- Validates symbols and formats responses

#### `src/cli.py`

- Implements command-line interface
- Parses and validates user input
- Displays order summaries and results
- Manages user interaction flow

#### `main.py`

- Application entry point
- Initializes all components
- Coordinates execution flow

## 📝 Logging

All operations are logged to files in the `logs/` directory with timestamps:

```
logs/trading_bot_20240115_143022.log
```

Log entries include:

- API requests and responses
- Order details
- Validation results
- Error messages with stack traces
- Execution timestamps

### Log Levels

- **DEBUG**: Detailed information for diagnosing issues
- **INFO**: Confirmation that things are working as expected
- **WARNING**: Indication of potential issues
- **ERROR**: Error events that might still allow the application to continue

## ⚠️ Error Handling

The bot handles various error scenarios:

### 1. Invalid Credentials

```
❌ Error: API credentials not configured
Please set environment variables...
```

### 2. Invalid Symbol

```
❌ Error: Symbol 'INVALIDUSDT' is not valid on Binance Futures
Common symbols: BTCUSDT, ETHUSDT, BNBUSDT, ADAUSDT
```

### 3. Missing Price for Limit Order

```
❌ Error: Price is required for LIMIT orders
Use: --price <price_value>
```

### 4. Invalid Quantity

```
❌ Error: Quantity must be greater than 0
```

### 5. API Errors

```
Binance API error: Code -1121 - Invalid symbol
```

### 6. Network Errors

```
Binance request error: Connection timeout
```

## 🔍 Assumptions

1. **Testnet Environment**: This bot is designed exclusively for Binance Futures Testnet
2. **USDT-M Futures**: Only USDT-margined futures are supported
3. **Time in Force**: Limit orders use GTC (Good Till Cancelled)
4. **No Position Management**: The bot only places orders, doesn't manage positions
5. **No Risk Management**: No stop-loss or take-profit functionality
6. **Single Order**: Executes one order per command invocation

## 🛡️ Safety Features

- ✅ Testnet only (no real funds at risk)
- ✅ Input validation before order submission
- ✅ Symbol validation against exchange info
- ✅ Comprehensive error handling
- ✅ Detailed logging for audit trail
- ✅ Clear user feedback

## 🧪 Testing

To test the bot:

1. **Verify Setup**:

   ```bash
   python main.py --help
   ```

2. **Test Market Order**:

   ```bash
   python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
   ```

3. **Test Limit Order**:

   ```bash
   python main.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 5000
   ```

4. **Check Logs**:
   ```bash
   ls -la logs/
   cat logs/trading_bot_*.log
   ```

## 🤝 Common Issues

### Issue: "API credentials not configured"

**Solution**: Make sure you've set the environment variables or created a .env file with your credentials.

### Issue: "Symbol not valid"

**Solution**: Check that you're using correct Binance Futures symbols (e.g., BTCUSDT, not BTC/USDT).

### Issue: "Insufficient balance"

**Solution**: This is a testnet - use the faucet on testnet.binancefuture.com to get test USDT.

### Issue: Import errors

**Solution**: Make sure you're in the project directory and virtual environment is activated.

## 📚 Additional Resources

- [Binance Futures Testnet](https://testnet.binancefuture.com/)
- [Binance Futures API Documentation](https://binance-docs.github.io/apidocs/futures/en/)
- [python-binance Documentation](https://python-binance.readthedocs.io/)

## 📄 License

This project is for educational purposes only. Use at your own risk.

## 🙏 Acknowledgments

- Binance for providing the Futures Testnet environment
- python-binance library maintainers

---

**Note**: This bot is designed for testnet use only. Never use it with real trading credentials or in production environments.
