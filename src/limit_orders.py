from src.client import get_futures_client
import logging

def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    """
    Place a LIMIT order on Binance Futures Testnet
    """
    client = get_futures_client()

    try:
        logging.info(
            f"Placing LIMIT {side} order | Symbol={symbol}, Qty={quantity}, Price={price}"
        )

        order = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"  # Good-Till-Cancelled
        )

        logging.info(f"Order Success: {order}")

        return {
            "orderId": order.get("orderId"),
            "status": order.get("status"),
            "executedQty": order.get("executedQty"),
            "price": order.get("price")
        }

    except Exception as e:
        logging.error(f"Limit order failed: {str(e)}")
        return {"error": str(e)}
