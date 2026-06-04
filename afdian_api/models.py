from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(slots=True)
class AfdConfig:
    id: int | None = None
    plan_id: str | None = None
    remark_name: str | None = None
    remark_placeholder: str | None = None
    remark_required: int | None = None
    create_time: int | None = None
    update_time: int | None = None
    user_id: str | None = None
    status: int | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdConfig | None":
        if not data:
            return None
        return cls(
            id=data.get("id"),
            plan_id=data.get("plan_id"),
            remark_name=data.get("remark_name"),
            remark_placeholder=data.get("remark_placeholder"),
            remark_required=data.get("remark_required"),
            create_time=data.get("create_time"),
            update_time=data.get("update_time"),
            user_id=data.get("user_id"),
            status=data.get("status"),
        )


@dataclass(slots=True)
class AfdTiming:
    timing_on: int | None = None
    timing_off: int | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdTiming | None":
        if not data:
            return None
        return cls(
            timing_on=data.get("timing_on"),
            timing_off=data.get("timing_off"),
        )


@dataclass(slots=True)
class AfdUser:
    user_id: str | None = None
    name: str | None = None
    avatar: str | None = None
    user_private_id: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdUser | None":
        if not data:
            return None
        return cls(
            user_id=data.get("user_id"),
            name=data.get("name"),
            avatar=data.get("avatar"),
            user_private_id=data.get("user_private_id"),
        )


@dataclass(slots=True)
class AfdPlan:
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
    timing: AfdTiming | None = None
    pay_month: int | None = None
    show_price: str | None = None
    show_price_after_adjust: str | None = None
    has_coupon: int | None = None
    coupon: list[Any] = field(default_factory=list)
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
    config: AfdConfig | None = None
    has_plan_config: int | None = None
    expire_time: int | None = None
    sku_processed: list[Any] = field(default_factory=list)
    rank_type: int | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdPlan | None":
        if not data:
            return None
        return cls(
            can_ali_agreement=data.get("can_ali_agreement"),
            plan_id=data.get("plan_id"),
            rank=data.get("rank"),
            user_id=data.get("user_id"),
            status=data.get("status"),
            name=data.get("name"),
            pic=data.get("pic"),
            desc=data.get("desc"),
            price=data.get("price"),
            update_time=data.get("update_time"),
            timing=AfdTiming.from_dict(data.get("timing")),
            pay_month=data.get("pay_month"),
            show_price=data.get("show_price"),
            show_price_after_adjust=data.get("show_price_after_adjust"),
            has_coupon=data.get("has_coupon"),
            coupon=list(data.get("coupon") or []),
            favorable_price=data.get("favorable_price"),
            independent=data.get("independent"),
            permanent=data.get("permanent"),
            can_buy_hide=data.get("can_buy_hide"),
            need_address=data.get("need_address"),
            product_type=data.get("product_type"),
            sale_limit_count=data.get("sale_limit_count"),
            need_invite_code=data.get("need_invite_code"),
            bundle_stock=data.get("bundle_stock"),
            bundle_sku_select_count=data.get("bundle_sku_select_count"),
            config=AfdConfig.from_dict(data.get("config")),
            has_plan_config=data.get("has_plan_config"),
            expire_time=data.get("expire_time"),
            sku_processed=list(data.get("sku_processed") or []),
            rank_type=data.get("rankType"),
        )


@dataclass(slots=True)
class AfdOrder:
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
    sku_detail: list[str] = field(default_factory=list)
    create_time: int | None = None
    plan_title: str | None = None
    user_private_id: str | None = None
    address_person: str | None = None
    address_phone: str | None = None
    address_address: str | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdOrder | None":
        if not data:
            return None
        return cls(
            out_trade_no=data.get("out_trade_no"),
            user_id=data.get("user_id"),
            plan_id=data.get("plan_id"),
            month=data.get("month"),
            total_amount=data.get("total_amount"),
            show_amount=data.get("show_amount"),
            status=data.get("status"),
            remark=data.get("remark"),
            redeem_id=data.get("redeem_id"),
            product_type=data.get("product_type"),
            discount=data.get("discount"),
            sku_detail=list(data.get("sku_detail") or []),
            create_time=data.get("create_time"),
            plan_title=data.get("plan_title"),
            user_private_id=data.get("user_private_id"),
            address_person=data.get("address_person"),
            address_phone=data.get("address_phone"),
            address_address=data.get("address_address"),
        )


@dataclass(slots=True)
class AfdOrders:
    list: list[AfdOrder] = field(default_factory=list)
    total_count: int | None = None
    total_page: int | None = None
    request: Any = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdOrders":
        data = data or {}
        return cls(
            list=[item for item in (AfdOrder.from_dict(entry) for entry in data.get("list", [])) if item is not None],
            total_count=data.get("total_count"),
            total_page=data.get("total_page"),
            request=data.get("request"),
        )


@dataclass(slots=True)
class AfdSponsor:
    sponsor_plans: list[AfdPlan] = field(default_factory=list)
    current_plan: AfdPlan | None = None
    all_sum_amount: str | None = None
    first_pay_time: int | None = None
    last_pay_time: int | None = None
    user: AfdUser | None = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdSponsor | None":
        if not data:
            return None
        return cls(
            sponsor_plans=[item for item in (AfdPlan.from_dict(entry) for entry in data.get("sponsor_plans", [])) if item is not None],
            current_plan=AfdPlan.from_dict(data.get("current_plan")),
            all_sum_amount=data.get("all_sum_amount"),
            first_pay_time=data.get("first_pay_time"),
            last_pay_time=data.get("last_pay_time"),
            user=AfdUser.from_dict(data.get("user")),
        )


@dataclass(slots=True)
class AfdSponsors:
    list: list[AfdSponsor] = field(default_factory=list)
    total_count: int | None = None
    total_page: int | None = None
    request: Any = None

    @classmethod
    def from_dict(cls, data: dict[str, Any] | None) -> "AfdSponsors":
        data = data or {}
        return cls(
            list=[item for item in (AfdSponsor.from_dict(entry) for entry in data.get("list", [])) if item is not None],
            total_count=data.get("total_count"),
            total_page=data.get("total_page"),
            request=data.get("request"),
        )
