def validate_symbol(symbol: str) -> str:
    if not symbol or not symbol.isalnum():
        raise ValueError("Symbol must be alphanumeric (e.g., BTCUSDT).")
    return symbol.upper()

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    valid_types = ["MARKET", "LIMIT", "STOP", "STOP_MARKET", "TAKE_PROFIT", "TAKE_PROFIT_MARKET"]
    if order_type not in valid_types:
        raise ValueError(f"Order type must be one of {valid_types}.")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return quantity

def validate_price(price: float, order_type: str) -> float:
    if order_type in ["LIMIT", "STOP", "TAKE_PROFIT"] and (price is None or price <= 0):
        raise ValueError(f"Price is required and must be greater than 0 for {order_type} orders.")
    return price

def validate_stop_price(stop_price: float, order_type: str) -> float:
    if order_type in ["STOP", "STOP_MARKET", "TAKE_PROFIT", "TAKE_PROFIT_MARKET"] and (stop_price is None or stop_price <= 0):
        raise ValueError(f"Stop Price is required and must be greater than 0 for {order_type} orders.")
    return stop_price
