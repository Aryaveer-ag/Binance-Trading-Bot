#!/usr/bin/env python3
"""
Binance Futures Trading Bot - Main Entry Point

This is the main entry point for the trading bot application.
It initializes all components and starts the CLI interface.

Usage:
    python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
    python main.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.05 --price 3000
"""

import sys
from src.config import Config
from src.client import BinanceFuturesClient
from src.cli import TradingBotCLI


def main():
    """
    Main function to initialize and run the trading bot.
    
    Returns:
        int: Exit code (0 for success, 1 for failure)
    """
    
    # Banner
    print("\n" + "="*60)
    print("🚀 BINANCE FUTURES TRADING BOT - TESTNET")
    print("="*60 + "\n")
    
    # Step 1: Set up logging
    logger = Config.setup_logging()
    
    # Step 2: Validate API credentials
    if not Config.validate_credentials():
        logger.error("API credentials not found in environment variables")
        print("❌ Error: API credentials not configured")
        print("\nPlease set the following environment variables:")
        print("  - BINANCE_API_KEY")
        print("  - BINANCE_API_SECRET")
        print("\nExample (Linux/Mac):")
        print("  export BINANCE_API_KEY='your_api_key'")
        print("  export BINANCE_API_SECRET='your_api_secret'")
        print("\nExample (Windows):")
        print("  set BINANCE_API_KEY=your_api_key")
        print("  set BINANCE_API_SECRET=your_api_secret")
        print("\nOr create a .env file in the project root (see .env.example)\n")
        return 1
    
    logger.info("API credentials validated")
    
    # Step 3: Initialize Binance client
    try:
        client = BinanceFuturesClient(
            api_key=Config.API_KEY,
            api_secret=Config.API_SECRET,
            testnet_url=Config.BASE_URL,
            logger=logger
        )
    except Exception as e:
        logger.error(f"Failed to initialize Binance client: {str(e)}")
        print(f"❌ Error: Could not connect to Binance API: {str(e)}\n")
        return 1
    
    # Step 4: Initialize and run CLI
    cli = TradingBotCLI(client=client, logger=logger)
    exit_code = cli.run()
    
    return exit_code


if __name__ == '__main__':
    sys.exit(main())
