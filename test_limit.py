from src.logging_config import setup_logging
from src.limit_orders import place_limit_order

# Initialize logging
setup_logging()

print("🔄 Testing LIMIT order placement...")

response = place_limit_order(
    symbol="BTCUSDT",
    side="SELL",
    quantity=0.01,
    price=80000  # SELL limit must be ABOVE market price
)

print("✅ Limit Order Response:")
print(response)
