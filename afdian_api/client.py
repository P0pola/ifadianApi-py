from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from typing import Any

import requests

from .exceptions import AfdApiHttpError, AfdApiResponseError
from .models import AfdOrder, AfdOrders, AfdSponsors

ORDER_URL = "https://ifdian.net/api/open/query-order"
SPONSOR_URL = "https://ifdian.net/api/open/query-sponsor"


@dataclass(slots=True)
class _ApiResponse:
    ec: int
    em: str
    data: dict[str, Any]


class AfdApi:
    def __init__(self, user_id: str, token: str, session: requests.Session | None = None, timeout: float = 10.0):
        self.user_id = user_id
        self.token = token
        self.session = session or requests.Session()
        self.timeout = timeout

    @classmethod
    def build(cls, user_id: str, token: str) -> "AfdApi":
        return cls(user_id, token)

    def query_order(self, trade_id: str) -> AfdOrder | None:
        payload = self._make_payload({"page": 1, "out_trade_no": trade_id})
        response = self._post(ORDER_URL, payload)
        orders = AfdOrders.from_dict(response.data)
        if len(orders.list) == 1:
            return orders.list[0]
        return None

    def query_orders(self, page: int) -> AfdOrders:
        payload = self._make_payload({"page": page})
        response = self._post(ORDER_URL, payload)
        return AfdOrders.from_dict(response.data)

    def query_sponsors(self, page: int) -> AfdSponsors:
        payload = self._make_payload({"page": page})
        response = self._post(SPONSOR_URL, payload)
        return AfdSponsors.from_dict(response.data)

    def _make_payload(self, params: dict[str, Any]) -> dict[str, Any]:
        params_json = json.dumps(params, ensure_ascii=False, separators=(",", ":"))
        ts = int(time.time())
        raw = f"{self.token}params{params_json}ts{ts}user_id{self.user_id}"
        sign = hashlib.md5(raw.encode("utf-8")).hexdigest()
        return {
            "user_id": self.user_id,
            "params": params_json,
            "ts": ts,
            "sign": sign,
        }

    def _post(self, url: str, payload: dict[str, Any]) -> _ApiResponse:
        response = self.session.post(url, json=payload, timeout=self.timeout)
        if response.status_code != 200:
            raise AfdApiHttpError(f"http {response.status_code}: {response.text}")

        try:
            body = response.json()
        except ValueError as exc:
            raise AfdApiHttpError("invalid JSON response") from exc

        ec = body.get("ec")
        em = body.get("em", "")
        data = body.get("data") or {}
        if ec != 200:
            raise AfdApiResponseError(ec, em)

        return _ApiResponse(ec=ec, em=em, data=data)
