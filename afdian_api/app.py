from __future__ import annotations

import json
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from .client import AfdApi
from .config import settings
from .exceptions import AfdApiError, AfdApiHttpError, AfdApiResponseError

app = FastAPI(title="Afdian API", version="1.0.0")


class ClientCredentials(BaseModel):
    user_id: str | None = None
    token: str | None = None


class OrderByTradeRequest(ClientCredentials):
    trade_id: str


class PageRequest(ClientCredentials):
    page: int = Field(default=1, ge=1)


class WebhookResponse(BaseModel):
    ec: int = 200
    em: str = "成功"


class AfdOrderModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    out_trade_no: str | None = None
    user_id: str | None = None
    plan_id: str | None = None
    month: int | None = None
    total_amount: str | None = None
    show_amount: str | None = None
    status: int | None = None
    remark: str | None = None
    redeem_id: str | None = None
    product_type: int | None = None
    discount: str | None = None
    sku_detail: list[str] = Field(default_factory=list)
    create_time: int | None = None
    plan_title: str | None = None
    user_private_id: str | None = None
    address_person: str | None = None
    address_phone: str | None = None
    address_address: str | None = None


class AfdConfigModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int | None = None
    plan_id: str | None = None
    remark_name: str | None = None
    remark_placeholder: str | None = None
    remark_required: int | None = None
    create_time: int | None = None
    update_time: int | None = None
    user_id: str | None = None
    status: int | None = None


class AfdTimingModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    timing_on: int | None = None
    timing_off: int | None = None


class AfdPlanModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    can_ali_agreement: int | None = None
    plan_id: str | None = None
    rank: int | None = None
    user_id: str | None = None
    status: int | None = None
    name: str | None = None
    pic: str | None = None
    desc: str | None = None
    price: str | None = None
    update_time: int | None = None
    timing: AfdTimingModel | None = None
    pay_month: int | None = None
    show_price: str | None = None
    show_price_after_adjust: str | None = None
    has_coupon: int | None = None
    coupon: list[Any] = Field(default_factory=list)
    favorable_price: int | None = None
    independent: int | None = None
    permanent: int | None = None
    can_buy_hide: int | None = None
    need_address: int | None = None
    product_type: int | None = None
    sale_limit_count: int | None = None
    need_invite_code: bool | None = None
    bundle_stock: int | None = None
    bundle_sku_select_count: int | None = None
    config: AfdConfigModel | None = None
    has_plan_config: int | None = None
    expire_time: int | None = None
    sku_processed: list[Any] = Field(default_factory=list)
    rank_type: int | None = None


class AfdUserModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str | None = None
    name: str | None = None
    avatar: str | None = None
    user_private_id: str | None = None


class AfdSponsorModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    sponsor_plans: list[AfdPlanModel] = Field(default_factory=list)
    current_plan: AfdPlanModel | None = None
    all_sum_amount: str | None = None
    first_pay_time: int | None = None
    last_pay_time: int | None = None
    user: AfdUserModel | None = None


class AfdOrdersModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    items: list[AfdOrderModel] = Field(default_factory=list, alias="list")
    total_count: int | None = None
    total_page: int | None = None
    request: Any = None


class AfdSponsorsModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    items: list[AfdSponsorModel] = Field(default_factory=list, alias="list")
    total_count: int | None = None
    total_page: int | None = None
    request: Any = None


class OrderResult(BaseModel):
    data: AfdOrderModel | None = None


class OrdersResult(BaseModel):
    data: AfdOrdersModel


class SponsorsResult(BaseModel):
    data: AfdSponsorsModel


def _resolve_credentials(payload: ClientCredentials) -> tuple[str, str]:
    user_id = payload.user_id or settings.afdian_user_id
    token = payload.token or settings.afdian_token
    if not user_id or not token:
        raise HTTPException(status_code=400, detail="Missing user_id/token and no .env defaults configured")
    return user_id, token


async def handle_webhook(request: Request) -> WebhookResponse:
    raw_body = await request.body()
    raw_text = raw_body.decode("utf-8", errors="replace")
    print("[afdian webhook] raw body:")
    print(raw_text)

    try:
        payload = json.loads(raw_text) if raw_text else {}
    except json.JSONDecodeError:
        payload = {"_raw": raw_text}

    print("[afdian webhook] payload:")
    print(payload)

    order = payload.get("data", {}).get("order") if isinstance(payload, dict) else None
    print("[afdian webhook] order:")
    print(order)
    return WebhookResponse()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/orders/by-trade", response_model=OrderResult)
def query_order(payload: OrderByTradeRequest) -> OrderResult:
    try:
        user_id, token = _resolve_credentials(payload)
        client = AfdApi.build(user_id, token)
        order = client.query_order(payload.trade_id)
        return OrderResult(data=AfdOrderModel.model_validate(order) if order else None)
    except AfdApiResponseError as exc:
        raise HTTPException(status_code=400, detail={"ec": exc.ec, "em": exc.em}) from exc
    except AfdApiHttpError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except AfdApiError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/orders", response_model=OrdersResult)
def query_orders(payload: PageRequest) -> OrdersResult:
    try:
        user_id, token = _resolve_credentials(payload)
        client = AfdApi.build(user_id, token)
        orders = client.query_orders(payload.page)
        return OrdersResult(data=AfdOrdersModel.model_validate(orders))
    except AfdApiResponseError as exc:
        raise HTTPException(status_code=400, detail={"ec": exc.ec, "em": exc.em}) from exc
    except AfdApiHttpError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except AfdApiError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/sponsors", response_model=SponsorsResult)
def query_sponsors(payload: PageRequest) -> SponsorsResult:
    try:
        user_id, token = _resolve_credentials(payload)
        client = AfdApi.build(user_id, token)
        sponsors = client.query_sponsors(payload.page)
        return SponsorsResult(data=AfdSponsorsModel.model_validate(sponsors))
    except AfdApiResponseError as exc:
        raise HTTPException(status_code=400, detail={"ec": exc.ec, "em": exc.em}) from exc
    except AfdApiHttpError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except AfdApiError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


app.add_api_route(settings.webhook_path, handle_webhook, methods=["POST"], response_model=WebhookResponse)
