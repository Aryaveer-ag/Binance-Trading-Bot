#!/usr/bin/env python3
"""
Setup Verification Script

This script verifies that your environment is properly configured
before running the trading bot.
"""

import sys
import os


def check_python_version():
    """Check if Python version is 3.8 or higher."""
    print("🔍 Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✅ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"   ❌ Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False


def check_dependencies():
    """Check if required packages are installed."""
    print("\n🔍 Checking required packages...")
    required_packages = {
        'binance': 'python-binance',
        'requests': 'requests',
        'cryptography': 'cryptography',
    }
    
    all_installed = True
    for module, package in required_packages.items():
        try:
            __import__(module)
            print(f"   ✅ {package} is installed")
        except ImportError:
            print(f"   ❌ {package} is NOT installed")
            all_installed = False
    
    return all_installed


def check_credentials():
    """Check if API credentials are set."""
    print("\n🔍 Checking API credentials...")
    
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if api_key and api_secret:
        print(f"   ✅ BINANCE_API_KEY is set ({api_key[:8]}...)")
        print(f"   ✅ BINANCE_API_SECRET is set ({api_secret[:8]}...)")
        return True
    else:
        if not api_key:
            print("   ❌ BINANCE_API_KEY is NOT set")
        if not api_secret:
            print("   ❌ BINANCE_API_SECRET is NOT set")
        return False


def check_project_structure():
    """Check if project structure is correct."""
    print("\n🔍 Checking project structure...")
    
    required_files = [
        'main.py',
        'requirements.txt',
        'src/__init__.py',
        'src/config.py',
        'src/client.py',
        'src/cli.py',
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"   ✅ {file} exists")
        else:
            print(f"   ❌ {file} is MISSING")
            all_exist = False
    
    return all_exist


def test_import():
    """Test if the application can be imported."""
    print("\n🔍 Testing application imports...")
    
    try:
        from src.config import Config
        print("   ✅ Config module imported")
        
        from src.client import BinanceFuturesClient
        print("   ✅ BinanceFuturesClient module imported")
        
        from src.cli import TradingBotCLI
        print("   ✅ TradingBotCLI module imported")
        
        return True
    except ImportError as e:
        print(f"   ❌ Import failed: {str(e)}")
        return False


def main():
    """Run all verification checks."""
    print("="*60)
    print("🚀 BINANCE FUTURES BOT - SETUP VERIFICATION")
    print("="*60)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("API Credentials", check_credentials),
        ("Project Structure", check_project_structure),
        ("Module Imports", test_import),
    ]
    
    results = []
    for name, check_func in checks:
        result = check_func()
        results.append((name, result))
    
    # Summary
    print("\n" + "="*60)
    print("📊 VERIFICATION SUMMARY")
    print("="*60)
    
    all_passed = True
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
        if not result:
            all_passed = False
    
    print("="*60)
    
    if all_passed:
        print("\n🎉 All checks passed! You're ready to run the trading bot.")
        print("\nTry running:")
        print("  python main.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001")
        return 0
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nFor dependencies, run:")
        print("  pip install -r requirements.txt")
        print("\nFor credentials, set environment variables:")
        print("  export BINANCE_API_KEY='your_key'")
        print("  export BINANCE_API_SECRET='your_secret'")
        return 1


if __name__ == '__main__':
    sys.exit(main())
