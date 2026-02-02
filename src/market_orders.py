from src.client import get_futures_client
import logging

def place_market_order(symbol: str, side: str, quantity: float):
    """
    Place a MARKET order on Binance Futures Testnet
    """
    client = get_futures_client()

    try:
        logging.info(f"Placing MARKET {side} order | Symbol={symbol}, Qty={quantity}")

        order = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"Order Success: {order}")

        return {
            "orderId": order.get("orderId"),
            "status": order.get("status"),
            "executedQty": order.get("executedQty"),
            "avgPrice": order.get("avgPrice", "N/A")
        }

    except Exception as e:
        logging.error(f"Market order failed: {str(e)}")
        return {"error": str(e)}
