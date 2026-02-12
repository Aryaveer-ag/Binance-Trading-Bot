# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-02-12

### Added
- Initial release of Binance Futures Trading Bot
- Market order placement functionality
- Limit order placement functionality
- Support for both BUY and SELL sides
- CLI interface with argparse
- Comprehensive logging system
- Error handling for API and network errors
- Input validation for symbols, quantities, and prices
- Symbol validation against Binance Futures exchange info
- Current price fetching for market orders
- Formatted order response display
- Configuration management with environment variables
- Project documentation (README.md, QUICKSTART.md)
- Example log files for market and limit orders
- Setup verification script (verify_setup.py)
- Testnet-only implementation for safe testing

### Features
- Clean, modular code structure with separate layers
- API client wrapper (src/client.py)
- CLI interface (src/cli.py)
- Configuration management (src/config.py)
- Detailed logging to timestamped files
- Console output with emojis and clear formatting
- Support for common trading pairs (BTCUSDT, ETHUSDT, etc.)

### Security
- Testnet-only implementation
- API credentials via environment variables
- .gitignore to prevent credential commits
- Input validation to prevent invalid orders

### Documentation
- Comprehensive README with setup instructions
- Quick start guide
- Example commands for all order types
- Troubleshooting section
- Assumptions and safety features documented
- MIT License included
