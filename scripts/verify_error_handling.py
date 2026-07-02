"""Deterministic checks for the Phase 8 error-handling / edge cases.

Covers: unknown category/dish handling preserving cart state, blank
phone/address rejection, malformed order ids, tool exceptions being
caught and turned into short grounded errors without losing state, and
menu/status lookups during an active order not disturbing cart or
checkout data.

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials. Run with:

    python scripts/verify_error_handling.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.agent_tools import find_menu_item_id as tool_find_menu_item_id
from app.agent_tools import get_item_details as tool_get_item_details
from app.agent_tools import get_menu as tool_get_menu
from app.agent_tools import get_order_status as tool_get_order_status
from app.cart import Cart
from app.cart_tools import build_cart_tools
from app.order_lookup import normalize_order_id


def make_tools() -> tuple[Cart, dict]:
    cart = Cart()
    tools = {t.info.name: t for t in build_cart_tools(cart)}
    return cart, tools


async def check_unknown_category_preserves_state() -> None:
    cart, tools = make_tools()
    await tools["add_to_cart"](item_id="pz1")
    await tools["set_customer_info"](name="Ірина", phone="+380631234567", address="вул. Лесі, 2")

    unknown = await tool_get_menu(category="суші")
    assert unknown["items"] == [], "unknown category must not invent items"

    assert cart.customer_name == "Ірина" and cart.phone == "+380631234567"
    assert not cart.is_empty()
    print("[edge] unknown category returns nothing and leaves cart/checkout data untouched")


async def check_unknown_dish_details_and_add() -> None:
    _, tools = make_tools()
    not_found = await tool_find_menu_item_id(name="Кальцоне делюкс")
    assert not_found["success"] is False
    print(f"[edge] unknown dish name fails to resolve: {not_found['error']}")

    bad_details = await tool_get_item_details(item_id="does-not-exist")
    assert bad_details["success"] is False
    print(f"[edge] item details for unknown id fails cleanly: {bad_details['error']}")

    bad_add = await tools["add_to_cart"](item_id="does-not-exist")
    assert bad_add["success"] is False
    print(f"[edge] add-to-cart with unresolved id is rejected: {bad_add['error']}")


async def check_unavailable_item_never_reaches_order() -> None:
    cart, tools = make_tools()
    rejected = await tools["add_to_cart"](item_id="pz4")  # Гавайська, unavailable
    assert rejected["success"] is False
    assert cart.is_empty(), "unavailable item must never enter the cart"
    print(f"[edge] unavailable item rejected before entering cart: {rejected['error']}")


async def check_blank_phone_and_address_rejected() -> None:
    cart, tools = make_tools()
    result = await tools["set_customer_info"](phone="   ", address="")
    assert result["rejected_blank"] == ["phone", "address"]
    assert cart.phone is None and cart.address is None
    assert "phone" in result["missing"] and "address" in result["missing"]
    print("[edge] whitespace-only phone and empty address are rejected, not stored")

    await tools["add_to_cart"](item_id="pz1")
    await tools["set_customer_info"](name="Тест")
    blocked = await tools["create_order"]()
    assert blocked["success"] is False
    assert "phone" in blocked["missing"] and "address" in blocked["missing"]
    print("[edge] blank phone/address keep create_order blocked")


def check_malformed_order_ids() -> None:
    for malformed in ("ORD-1", "ORD-99999", "просто якийсь текст", ""):
        assert normalize_order_id(malformed) is None, f"'{malformed}' must not normalize"
    print("[edge] malformed order ids do not normalize (agent must not call the status tool)")


async def check_unknown_valid_format_order_id() -> None:
    order_id = normalize_order_id("ORD-500")
    assert order_id == "ORD-500"
    result = await tool_get_order_status(order_id=order_id)
    assert result["success"] is False
    assert "status" not in result
    print(f"[edge] well-formed but unknown order id reports the tool error, no invented status: {result['error']}")


async def check_tool_exceptions_are_caught() -> None:
    with patch("app.agent_tools.fake_api_tools.get_menu", side_effect=RuntimeError("boom")):
        result = await tool_get_menu()
        assert result["success"] is False
        assert "boom" not in result["error"] and "RuntimeError" not in result["error"]
        print(f"[edge] menu tool exception is caught and reported cleanly: {result['error']}")

    with patch("app.agent_tools.fake_api_tools.get_order_status", side_effect=RuntimeError("boom")):
        result = await tool_get_order_status(order_id="ORD-101")
        assert result["success"] is False
        assert "boom" not in result["error"]
        print(f"[edge] order status tool exception is caught cleanly: {result['error']}")

    cart, tools = make_tools()
    await tools["add_to_cart"](item_id="pz1")
    await tools["set_customer_info"](name="Тест", phone="+380000000000", address="вул. Тестова, 1")
    await tools["get_cart_summary"]()
    with patch("app.cart_tools.fake_api_tools.create_order", side_effect=RuntimeError("boom")):
        result = await tools["create_order"]()
        assert result["success"] is False
        assert "boom" not in result["error"]
        print(f"[edge] create_order tool exception is caught cleanly: {result['error']}")
    assert not cart.is_empty(), "cart must survive a create_order exception for retry"
    print("[edge] cart/checkout data survive a create_order exception")


async def check_menu_request_during_active_order() -> None:
    cart, tools = make_tools()
    await tools["add_to_cart"](item_id="pz1")
    await tools["set_customer_info"](name="Ірина", phone="+380631234567")

    await tool_get_menu(category="drinks")
    await tool_find_menu_item_id(name="Маргарита")

    assert not cart.is_empty()
    assert cart.customer_name == "Ірина" and cart.phone == "+380631234567"
    assert cart.missing_requirements() == ["address"]
    print("[edge] menu lookups mid-checkout leave cart and collected customer data untouched")


async def run_all_checks() -> None:
    await check_unknown_category_preserves_state()
    await check_unknown_dish_details_and_add()
    await check_unavailable_item_never_reaches_order()
    await check_blank_phone_and_address_rejected()
    check_malformed_order_ids()
    await check_unknown_valid_format_order_id()
    await check_tool_exceptions_are_caught()
    await check_menu_request_during_active_order()


def main() -> None:
    asyncio.run(run_all_checks())
    print("Error handling / edge case verification passed.")


if __name__ == "__main__":
    main()
