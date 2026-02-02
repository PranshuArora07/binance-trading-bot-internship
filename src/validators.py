class ValidationError(Exception):
    pass

def validate_symbol(symbol: str):
    if not symbol or not isinstance(symbol, str):
        raise ValidationError("Symbol must be a non-empty string")

    symbol = symbol.upper()

    if not symbol.endswith("USDT"):
        raise ValidationError("Symbol must end with 'USDT' (e.g., BTCUSDT)")

    return symbol


def validate_side(side: str):
    if side is None:
        raise ValidationError("Side is required")

    side = side.upper()

    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be BUY or SELL")

    return side


def validate_order_type(order_type: str):
    if order_type is None:
        raise ValidationError("Order type is required")

    order_type = order_type.upper()

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError("Order type must be MARKET or LIMIT")

    return order_type


def validate_quantity(quantity):
    try:
        qty = float(quantity)
    except (TypeError, ValueError):
        raise ValidationError("Quantity must be a number")

    if qty <= 0:
        raise ValidationError("Quantity must be greater than 0")

    return qty


def validate_price(price):
    try:
        pr = float(price)
    except (TypeError, ValueError):
        raise ValidationError("Price must be a number")

    if pr <= 0:
        raise ValidationError("Price must be greater than 0")

    return pr

def validate_inputs(symbol, side, order_type, quantity, price=None):
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)

    if order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders")
        price = validate_price(price)

    return symbol, side, order_type, quantity, price
