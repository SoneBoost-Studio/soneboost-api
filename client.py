import uuid
from typing import Any, Dict, Iterable, List, Optional, Union

import requests


class SoneBoostAPIError(Exception):
    """Raised when the SoneBoost API returns an error response."""


class SoneBoostClient:
    """Official Python client for the SoneBoost REST API v2."""

    DEFAULT_BASE_URL = "https://soneboost.com/api/v2"

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: int = 30,
    ) -> None:
        if not api_key or not api_key.strip():
            raise ValueError("api_key is required.")
        self.api_key = api_key.strip()
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update(
            {"User-Agent": "soneboost-api-python/0.1.0"}
        )

    def _post(
        self,
        action: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> Any:
        payload: Dict[str, Any] = {"key": self.api_key, "action": action}
        if params:
            payload.update({k: v for k, v in params.items() if v is not None})

        response = self.session.post(
            self.base_url,
            data=payload,
            headers=headers,
            timeout=self.timeout,
        )
        response.raise_for_status()
        data = response.json()

        if isinstance(data, dict) and "error" in data:
            raise SoneBoostAPIError(str(data["error"]))
        return data

    def services(self) -> List[Dict[str, Any]]:
        """Retrieve the eligible service catalog."""
        return self._post("services")

    def balance(self) -> Dict[str, Any]:
        """Query the active wallet balance."""
        return self._post("balance")

    def add(
        self,
        service: Union[int, str],
        link: str,
        quantity: Optional[int] = None,
        runs: Optional[int] = None,
        interval: Optional[int] = None,
        idempotency_key: Optional[str] = None,
        **extra_params: Any,
    ) -> Dict[str, Any]:
        """Submit a new order with Idempotency-Key replay protection."""
        key = idempotency_key or str(uuid.uuid4())
        if not (8 <= len(key) <= 128):
            raise ValueError("idempotency_key must be between 8 and 128 characters.")

        params: Dict[str, Any] = {
            "service": service,
            "link": link,
            "quantity": quantity,
            "runs": runs,
            "interval": interval,
            **extra_params,
        }
        return self._post("add", params=params, headers={"Idempotency-Key": key})

    def status(
        self, orders: Union[int, str, Iterable[Union[int, str]]]
    ) -> Dict[str, Any]:
        """Query a single order ID or a batch of up to 100 order IDs."""
        if isinstance(orders, (int, str)):
            return self._post("status", params={"order": orders})
        order_list = [str(o) for o in orders]
        if len(order_list) > 100:
            raise ValueError("Maximum 100 order IDs per status request.")
        return self._post("status", params={"orders": ",".join(order_list)})

    def refill(
        self, orders: Union[int, str, Iterable[Union[int, str]]]
    ) -> Any:
        """Request automated refills for up to 3 order IDs."""
        if isinstance(orders, (int, str)):
            return self._post("refill", params={"order": orders})
        order_list = [str(o) for o in orders]
        if len(order_list) > 3:
            raise ValueError("Maximum 3 order IDs per refill request.")
        return self._post("refill", params={"orders": ",".join(order_list)})

    def cancel(
        self, orders: Union[int, str, Iterable[Union[int, str]]]
    ) -> Any:
        """Request automated cancellations for up to 3 order IDs."""
        if isinstance(orders, (int, str)):
            order_list = [str(orders)]
        else:
            order_list = [str(o) for o in orders]
        if len(order_list) > 3:
            raise ValueError("Maximum 3 order IDs per cancel request.")
        return self._post("cancel", params={"orders": ",".join(order_list)})
