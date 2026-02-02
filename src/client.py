# import os
# from dotenv import load_dotenv
# from binance.client import Client

# load_dotenv()

# API_KEY = os.getenv("BINANCE_API_KEY")
# API_SECRET = os.getenv("BINANCE_SECRET_KEY")

# BASE_URL = "https://testnet.binancefuture.com"

# client = Client(API_KEY, API_SECRET)
# client.FUTURES_URL = BASE_URL


# def get_futures_client():
#     """Return authenticated Binance Futures testnet client"""
#     return client


# def test_connection():
#     """Test API connectivity"""
#     try:
#         info = client.futures_account()
#         print("✅ Connected to Binance Futures Testnet")
#         return info
#     except Exception as e:
#         print("❌ Connection failed:", str(e))
#         return None


from binance.client import Client
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_SECRET_KEY")

client = Client(API_KEY, API_SECRET, testnet=True)

# Explicit futures testnet URL
client.FUTURES_URL = "https://testnet.binancefuture.com"

def get_futures_client():
    """Return authenticated Binance Futures testnet client"""
    return client


def test_connection():
    """Test API connectivity"""
    try:
        info = client.futures_account()
        print("✅ Connected to Binance Futures Testnet")
        return info
    except Exception as e:
        print("❌ Connection failed:", str(e))
        return None
