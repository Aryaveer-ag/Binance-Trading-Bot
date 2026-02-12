"""
Binance Futures API Client Module

This module provides a clean wrapper around the Binance Futures API,
handling order placement, validation, and error management.
"""

import logging
from typing import Dict, Optional
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException


class BinanceFuturesClient:
    """
    Wrapper class for Binance Futures API operations.
    
    This class handles all interactions with the Binance Futures Testnet API,
    including order placement, validation, and error handling.
    
    Attributes:
        client (Client): Binance API client instance
        logger (logging.Logger): Logger for tracking API operations
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet_url: str, logger: logging.Logger):
        """
        Initialize the Binance Futures client.
        
        Args:
            api_key (str): Binance API key
            api_secret (str): Binance API secret
            testnet_url (str): Binance Futures testnet base URL
            logger (logging.Logger): Logger instance
        """
        self.logger = logger
        
        try:
            # Initialize Binance client with testnet configuration
            self.client = Client(api_key, api_secret, testnet=True)
            self.client.API_URL = testnet_url
            
            self.logger.info("Binance Futures client initialized successfully")
            self.logger.debug(f"Using testnet URL: {testnet_url}")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Binance client: {str(e)}")
            raise
    
    def validate_symbol(self, symbol: str) -> bool:
        """
        Validate if a trading symbol exists on Binance Futures.
        
        Args:
            symbol (str): Trading pair symbol (e.g., 'BTCUSDT')
        
        Returns:
            bool: True if symbol is valid, False otherwise
        """
        try:
            # Fetch exchange information to validate symbol
            exchange_info = self.client.futures_exchange_info()
            valid_symbols = [s['symbol'] for s in exchange_info['symbols']]
            
            is_valid = symbol.upper() in valid_symbols
            
            if is_valid:
                self.logger.debug(f"Symbol {symbol} is valid")
            else:
                self.logger.warning(f"Symbol {symbol} is not valid")
                
            return is_valid
            
        except Exception as e:
            self.logger.error(f"Error validating symbol: {str(e)}")
            return False
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Optional[Dict]:
        """
        Place a market order on Binance Futures.
        
        Market orders are executed immediately at the current market price.
        
        Args:
            symbol (str): Trading pair symbol (e.g., 'BTCUSDT')
            side (str): Order side ('BUY' or 'SELL')
            quantity (float): Order quantity
        
        Returns:
            Optional[Dict]: Order response from Binance API, or None if failed
        """
        self.logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
        
        try:
            # Log order details before submission
            self.logger.debug(f"Order parameters - Symbol: {symbol}, Side: {side}, "
                            f"Quantity: {quantity}, Type: MARKET")
            
            # Place market order via Binance API
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
            
            self.logger.info(f"Market order placed successfully. Order ID: {order.get('orderId')}")
            self.logger.debug(f"Full order response: {order}")
            
            return order
            
        except BinanceAPIException as e:
            # Handle Binance API specific errors
            self.logger.error(f"Binance API error: Code {e.code} - {e.message}")
            return None
            
        except BinanceRequestException as e:
            # Handle network/request errors
            self.logger.error(f"Binance request error: {str(e)}")
            return None
            
        except Exception as e:
            # Handle any other unexpected errors
            self.logger.error(f"Unexpected error placing market order: {str(e)}")
            return None
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> Optional[Dict]:
        """
        Place a limit order on Binance Futures.
        
        Limit orders are executed only when the market reaches the specified price.
        
        Args:
            symbol (str): Trading pair symbol (e.g., 'BTCUSDT')
            side (str): Order side ('BUY' or 'SELL')
            quantity (float): Order quantity
            price (float): Limit price for the order
        
        Returns:
            Optional[Dict]: Order response from Binance API, or None if failed
        """
        self.logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
        
        try:
            # Log order details before submission
            self.logger.debug(f"Order parameters - Symbol: {symbol}, Side: {side}, "
                            f"Quantity: {quantity}, Price: {price}, Type: LIMIT")
            
            # Place limit order via Binance API
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='LIMIT',
                timeInForce='GTC',  # Good Till Cancelled
                quantity=quantity,
                price=price
            )
            
            self.logger.info(f"Limit order placed successfully. Order ID: {order.get('orderId')}")
            self.logger.debug(f"Full order response: {order}")
            
            return order
            
        except BinanceAPIException as e:
            # Handle Binance API specific errors
            self.logger.error(f"Binance API error: Code {e.code} - {e.message}")
            return None
            
        except BinanceRequestException as e:
            # Handle network/request errors
            self.logger.error(f"Binance request error: {str(e)}")
            return None
            
        except Exception as e:
            # Handle any other unexpected errors
            self.logger.error(f"Unexpected error placing limit order: {str(e)}")
            return None
    
    def get_current_price(self, symbol: str) -> Optional[float]:
        """
        Get the current market price for a symbol.
        
        Args:
            symbol (str): Trading pair symbol (e.g., 'BTCUSDT')
        
        Returns:
            Optional[float]: Current price, or None if failed
        """
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol.upper())
            price = float(ticker['price'])
            self.logger.debug(f"Current price for {symbol}: {price}")
            return price
            
        except Exception as e:
            self.logger.error(f"Error fetching current price: {str(e)}")
            return None
    
    def format_order_response(self, order: Dict) -> str:
        """
        Format order response into a human-readable string.
        
        Args:
            order (Dict): Order response from Binance API
        
        Returns:
            str: Formatted order details
        """
        if not order:
            return "No order data available"
        
        # Extract key order information
        order_info = f"""
╔══════════════════════════════════════════════════════════════
║ ORDER EXECUTED SUCCESSFULLY
╠══════════════════════════════════════════════════════════════
║ Order ID:        {order.get('orderId', 'N/A')}
║ Symbol:          {order.get('symbol', 'N/A')}
║ Side:            {order.get('side', 'N/A')}
║ Type:            {order.get('type', 'N/A')}
║ Status:          {order.get('status', 'N/A')}
║ Quantity:        {order.get('origQty', 'N/A')}
║ Executed Qty:    {order.get('executedQty', 'N/A')}
║ Avg Price:       {order.get('avgPrice', 'N/A')}
║ Time:            {order.get('updateTime', 'N/A')}
╚══════════════════════════════════════════════════════════════
"""
        return order_info
