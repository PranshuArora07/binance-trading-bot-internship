from src.logging_config import setup_logging
from src.market_orders import place_market_order

setup_logging()

response = place_market_order("BTCUSDT", "BUY", 0.01)
print(response)
