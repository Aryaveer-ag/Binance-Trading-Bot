"""
Binance Futures Trading Bot Package

A simple, well-structured trading bot for Binance Futures Testnet.
"""

__version__ = '1.0.0'
__author__ = 'Trading Bot Developer'

from src.config import Config
from src.client import BinanceFuturesClient
from src.cli import TradingBotCLI

__all__ = ['Config', 'BinanceFuturesClient', 'TradingBotCLI']
