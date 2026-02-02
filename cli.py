import argparse
import sys

from src.logging_config import setup_logging
from src.validators import validate_inputs, ValidationError
from src.market_orders import place_market_order
from src.limit_orders import place_limit_order

setup_logging()

def parse_args():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
    parser.add_argument("side", help="BUY or SELL")
    parser.add_argument("order_type", help="MARKET or LIMIT")
    parser.add_argument("quantity", help="Order quantity")

    parser.add_argument(
        "price",
        nargs="?",
        help="Price (required for LIMIT orders)"
    )

    return parser.parse_args()

def main():
    args = parse_args()

    try:
        symbol, side, order_type, quantity, price = validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price
        )

        print("\n📌 Order Request Summary")
        print(f"Symbol     : {symbol}")
        print(f"Side       : {side}")
        print(f"Order Type : {order_type}")
        print(f"Quantity   : {quantity}")
        if order_type == "LIMIT":
            print(f"Price      : {price}")

        print("\n⏳ Placing order...\n")

        if order_type == "MARKET":
            result = place_market_order(symbol, side, quantity)

        elif order_type == "LIMIT":
            result = place_limit_order(symbol, side, quantity, price)

        else:
            raise ValidationError("Unsupported order type")

        if "error" in result:
            print("❌ Order Failed")
            print(result["error"])
            sys.exit(1)

        print("✅ Order Placed Successfully")
        print(f"Order ID     : {result.get('orderId')}")
        print(f"Status       : {result.get('status')}")
        print(f"Executed Qty : {result.get('executedQty')}")

        if order_type == "MARKET":
            print(f"Avg Price    : {result.get('avgPrice')}")

        if order_type == "LIMIT":
            print(f"Limit Price  : {result.get('price')}")

    except ValidationError as ve:
        print("❌ Input Validation Error")
        print(str(ve))
        sys.exit(1)

    except Exception as e:
        print("❌ Unexpected Error")
        print(str(e))
        sys.exit(1)

if __name__ == "__main__":
    main()

