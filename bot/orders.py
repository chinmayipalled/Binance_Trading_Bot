from typing import Dict, Any, Optional
from rich.console import Console
from bot.client import BinanceFuturesClient
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price
)
from bot.logging_config import logger

console = Console()

def place_order(
    api_key: str,
    api_secret: str,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None
) -> Dict[str, Any]:
    """
    Validates inputs and places an order on Binance Futures Testnet.
    """
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
        stop_price = validate_stop_price(stop_price, order_type)
        
        logger.info(f"Preparing to place {order_type} order for {quantity} {symbol} ({side})")
        if price:
            logger.info(f"Target Price: {price}")
        if stop_price:
            logger.info(f"Stop Price: {stop_price}")

        # Initialize client
        client = BinanceFuturesClient(api_key, api_secret)
        
        # Place order
        response = client.place_order(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity,
            price=price,
            stopPrice=stop_price
        )
        
        logger.info(f"Order successfully placed. Order ID: {response.get('orderId')}")
        return response

    except ValueError as e:
        logger.error(f"Validation Error: {e}")
        raise e
    except RuntimeError as e:
        logger.error(f"API Execution Error: {e}")
        raise e
    except Exception as e:
        logger.error(f"Unexpected Error: {e}")
        raise e
