"""
Configuration Management Module

This module handles all configuration settings for the Binance Futures bot,
including API credentials and logging setup.
"""

import os
import logging
from pathlib import Path
from datetime import datetime


class Config:
    """
    Configuration class for managing API credentials and application settings.
    
    Attributes:
        API_KEY (str): Binance API key from environment variable
        API_SECRET (str): Binance API secret from environment variable
        BASE_URL (str): Binance Futures Testnet base URL
        LOG_DIR (Path): Directory path for storing log files
    """
    
    # Binance API Credentials (loaded from environment variables)
    API_KEY = os.getenv('BINANCE_API_KEY', '')
    API_SECRET = os.getenv('BINANCE_API_SECRET', '')
    
    # Binance Futures Testnet Base URL
    BASE_URL = 'https://testnet.binancefuture.com'
    
    # Logging Configuration
    PROJECT_ROOT = Path(__file__).parent.parent
    LOG_DIR = PROJECT_ROOT / 'logs'
    
    @classmethod
    def validate_credentials(cls) -> bool:
        """
        Validate that API credentials are properly set.
        
        Returns:
            bool: True if credentials are set, False otherwise
        """
        if not cls.API_KEY or not cls.API_SECRET:
            return False
        return True
    
    @classmethod
    def setup_logging(cls) -> logging.Logger:
        """
        Set up logging configuration for the application.
        
        Creates a logger that writes to both console and a dated log file.
        
        Returns:
            logging.Logger: Configured logger instance
        """
        # Create logs directory if it doesn't exist
        cls.LOG_DIR.mkdir(exist_ok=True)
        
        # Generate log filename with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        log_file = cls.LOG_DIR / f'trading_bot_{timestamp}.log'
        
        # Create logger
        logger = logging.getLogger('BinanceFuturesBot')
        logger.setLevel(logging.DEBUG)
        
        # Remove existing handlers to avoid duplicates
        logger.handlers.clear()
        
        # File handler - detailed logs
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(file_formatter)
        
        # Console handler - important logs only
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        console_formatter = logging.Formatter(
            '%(levelname)s: %(message)s'
        )
        console_handler.setFormatter(console_formatter)
        
        # Add handlers to logger
        logger.addHandler(file_handler)
        logger.addHandler(console_handler)
        
        logger.info(f"Logging initialized. Log file: {log_file}")
        
        return logger
