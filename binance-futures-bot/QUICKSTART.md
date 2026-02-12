# Quick Start Guide

## 🚀 Get Started in 5 Minutes

### 1. Get API Credentials (2 minutes)
1. Go to https://testnet.binancefuture.com/
2. Create account/login
3. Generate API Key & Secret

### 2. Install (1 minute)
```bash
# Clone repository
git clone <repo-url>
cd binance-futures-bot

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure (30 seconds)
```bash
# Set your credentials
export BINANCE_API_KEY='your_api_key'
export BINANCE_API_SECRET='your_api_secret'
```

### 4. Run Your First Trade (30 seconds)
```bash
# Buy 0.001 BTC at market price
python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## 📝 More Examples

**Sell ETH with limit order:**
```bash
python main.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 3000
```

**Buy BNB at market:**
```bash
python main.py --symbol BNBUSDT --side BUY --type MARKET --quantity 1
```

## 🆘 Need Help?

- Full documentation: See README.md
- Check logs: `cat logs/trading_bot_*.log`
- Common issues: See README.md "Common Issues" section

---

**Remember**: This is testnet only - no real money involved! 🎮
