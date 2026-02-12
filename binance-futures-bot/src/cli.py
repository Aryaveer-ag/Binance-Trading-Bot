"""
Command Line Interface Module

This module handles all CLI interactions, including argument parsing,
input validation, and user feedback.
"""

import argparse
import sys
import logging
from typing import Optional
from src.client import BinanceFuturesClient


class TradingBotCLI:
    """
    Command-line interface for the Binance Futures trading bot.
    
    This class manages user input through command-line arguments,
    validates the input, and executes trading operations.
    
    Attributes:
        client (BinanceFuturesClient): Binance API client instance
        logger (logging.Logger): Logger for tracking CLI operations
    """
    
    def __init__(self, client: BinanceFuturesClient, logger: logging.Logger):
        """
        Initialize the CLI interface.
        
        Args:
            client (BinanceFuturesClient): Initialized Binance client
            logger (logging.Logger): Logger instance
        """
        self.client = client
        self.logger = logger
    
    def create_parser(self) -> argparse.ArgumentParser:
        """
        Create and configure the argument parser for CLI.
        
        Returns:
            argparse.ArgumentParser: Configured argument parser
        """
        parser = argparse.ArgumentParser(
            description='Binance Futures Trading Bot - Place orders on testnet',
            formatter_class=argparse.RawDescriptionHelpFormatter,
            epilog="""
Examples:
  # Place a market buy order for 0.01 BTC
  python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
  
  # Place a limit sell order for 0.01 BTC at $50,000
  python main.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 50000
  
  # Place a market sell order for 100 USDT worth of ETH
  python main.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.05
            """
        )
        
        # Required arguments
        parser.add_argument(
            '--symbol',
            type=str,
            required=True,
            help='Trading pair symbol (e.g., BTCUSDT, ETHUSDT)'
        )
        
        parser.add_argument(
            '--side',
            type=str,
            required=True,
            choices=['BUY', 'SELL', 'buy', 'sell'],
            help='Order side: BUY or SELL'
        )
        
        parser.add_argument(
            '--type',
            type=str,
            required=True,
            choices=['MARKET', 'LIMIT', 'market', 'limit'],
            help='Order type: MARKET or LIMIT'
        )
        
        parser.add_argument(
            '--quantity',
            type=float,
            required=True,
            help='Order quantity (amount of base asset)'
        )
        
        # Optional argument (required for LIMIT orders)
        parser.add_argument(
            '--price',
            type=float,
            required=False,
            help='Limit price (required for LIMIT orders)'
        )
        
        return parser
    
    def validate_arguments(self, args: argparse.Namespace) -> bool:
        """
        Validate parsed command-line arguments.
        
        Args:
            args (argparse.Namespace): Parsed arguments
        
        Returns:
            bool: True if arguments are valid, False otherwise
        """
        # Normalize inputs to uppercase
        args.symbol = args.symbol.upper()
        args.side = args.side.upper()
        args.type = args.type.upper()
        
        # Validate quantity is positive
        if args.quantity <= 0:
            self.logger.error("Quantity must be greater than 0")
            print("❌ Error: Quantity must be greater than 0")
            return False
        
        # Validate that price is provided for LIMIT orders
        if args.type == 'LIMIT':
            if args.price is None:
                self.logger.error("Price is required for LIMIT orders")
                print("❌ Error: Price is required for LIMIT orders")
                print("   Use: --price <price_value>")
                return False
            
            if args.price <= 0:
                self.logger.error("Price must be greater than 0")
                print("❌ Error: Price must be greater than 0")
                return False
        
        # Validate symbol exists on Binance Futures
        if not self.client.validate_symbol(args.symbol):
            self.logger.error(f"Invalid symbol: {args.symbol}")
            print(f"❌ Error: Symbol '{args.symbol}' is not valid on Binance Futures")
            print("   Common symbols: BTCUSDT, ETHUSDT, BNBUSDT, ADAUSDT")
            return False
        
        self.logger.info("All arguments validated successfully")
        return True
    
    def print_order_summary(self, args: argparse.Namespace):
        """
        Print a summary of the order before execution.
        
        Args:
            args (argparse.Namespace): Order parameters
        """
        print("\n" + "="*60)
        print("📋 ORDER REQUEST SUMMARY")
        print("="*60)
        print(f"Symbol:       {args.symbol}")
        print(f"Side:         {args.side}")
        print(f"Order Type:   {args.type}")
        print(f"Quantity:     {args.quantity}")
        
        if args.type == 'LIMIT':
            print(f"Limit Price:  {args.price}")
        else:
            # For market orders, show current price as reference
            current_price = self.client.get_current_price(args.symbol)
            if current_price:
                print(f"Current Price: ~{current_price} (Market Order)")
        
        print("="*60 + "\n")
        
        self.logger.info(f"Order summary displayed - {args.type} {args.side} "
                        f"{args.quantity} {args.symbol}" + 
                        (f" @ {args.price}" if args.type == 'LIMIT' else ""))
    
    def execute_order(self, args: argparse.Namespace) -> bool:
        """
        Execute the trading order based on provided arguments.
        
        Args:
            args (argparse.Namespace): Order parameters
        
        Returns:
            bool: True if order succeeded, False otherwise
        """
        try:
            # Execute market order
            if args.type == 'MARKET':
                order_response = self.client.place_market_order(
                    symbol=args.symbol,
                    side=args.side,
                    quantity=args.quantity
                )
            
            # Execute limit order
            elif args.type == 'LIMIT':
                order_response = self.client.place_limit_order(
                    symbol=args.symbol,
                    side=args.side,
                    quantity=args.quantity,
                    price=args.price
                )
            
            else:
                self.logger.error(f"Unknown order type: {args.type}")
                return False
            
            # Check if order was successful
            if order_response:
                # Print formatted order response
                print(self.client.format_order_response(order_response))
                print("✅ Order executed successfully!\n")
                return True
            else:
                print("\n❌ Order failed. Check logs for details.\n")
                return False
                
        except Exception as e:
            self.logger.error(f"Error executing order: {str(e)}")
            print(f"\n❌ Error: {str(e)}\n")
            return False
    
    def run(self, args: Optional[list] = None) -> int:
        """
        Main entry point for CLI execution.
        
        Args:
            args (Optional[list]): Command-line arguments (defaults to sys.argv)
        
        Returns:
            int: Exit code (0 for success, 1 for failure)
        """
        # Create argument parser
        parser = self.create_parser()
        
        # Parse arguments
        try:
            parsed_args = parser.parse_args(args)
        except SystemExit as e:
            return e.code if e.code else 1
        
        self.logger.info("="*60)
        self.logger.info("Trading Bot CLI Started")
        self.logger.info("="*60)
        
        # Validate arguments
        if not self.validate_arguments(parsed_args):
            return 1
        
        # Print order summary
        self.print_order_summary(parsed_args)
        
        # Execute order
        success = self.execute_order(parsed_args)
        
        self.logger.info("="*60)
        self.logger.info(f"Trading Bot CLI Ended - {'SUCCESS' if success else 'FAILED'}")
        self.logger.info("="*60)
        
        return 0 if success else 1
