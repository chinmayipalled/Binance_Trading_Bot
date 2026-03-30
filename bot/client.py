import requests
import time
import hmac
import hashlib
from urllib.parse import urlencode
from typing import Dict, Any, Optional

from bot.logging_config import logger

class BinanceFuturesClient:
    """
    A simplified client for Binance Futures Testnet (USDT-M)
    """
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _generate_signature(self, query_string: str) -> str:
        """
        Generate HMAC SHA256 signature for Binance API.
        """
        return hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _dispatch(self, method: str, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Dispatch a signed request to the Binance testnet API.
        """
        if params is None:
            params = {}

        # Default params
        params['timestamp'] = int(time.time() * 1000)
        
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}

        # Sign request
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        params['signature'] = signature

        url = f"{self.BASE_URL}{endpoint}"
        logger.info(f"Dispatching API request: {method} {url} without payload signatures to prevent leaking.")
        logger.debug(f"Params: {params}")

        try:
            response = self.session.request(method, url, params=params)
            response.raise_for_status()
            data = response.json()
            logger.info(f"API Response: {data}")
            return data
        except requests.exceptions.HTTPError as e:
            error_data = e.response.json() if e.response else {}
            logger.error(f"API HTTPError: {e} - Response: {error_data}")
            raise RuntimeError(f"API Error: {error_data.get('msg', str(e))}")
        except requests.exceptions.RequestException as e:
            logger.error(f"Network Error: {e}")
            raise RuntimeError(f"Network Error: {e}")

    def place_order(
        self,
        symbol: str,
        side: str,
        type: str,
        quantity: float,
        price: Optional[float] = None,
        stopPrice: Optional[float] = None,
        timeInForce: str = "GTC"
    ) -> Dict[str, Any]:
        """
        Place an order on the futures testnet.
        """
        params = {
            "symbol": symbol,
            "side": side,
            "type": type,
            "quantity": quantity,
        }
        
        if type in ["LIMIT", "STOP", "TAKE_PROFIT"]:
            params["price"] = price
            params["timeInForce"] = timeInForce
            
        if type in ["STOP", "STOP_MARKET", "TAKE_PROFIT", "TAKE_PROFIT_MARKET"]:
            params["stopPrice"] = stopPrice

        # Add generic close position check if we just want a simple stop market check
        # But for this task, the basic parameters are enough

        return self._dispatch("POST", "/fapi/v1/order", params=params)

