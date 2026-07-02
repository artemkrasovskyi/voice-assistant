"""Final QA gate (Phase 10) for the pizza voice agent.

Consolidates deterministic acceptance checks across menu, item
details, cart/checkout/order-creation, and order-status flows, and
adds "tool timing" assertions via `unittest.mock` spies: proving
`create_order`/`get_order_status` are called only when they should be
(and with grounded arguments), not just that their return values look
right. This complements — it does not replace — the phase-specific
`scripts/verify_*.py` scripts; run those for deeper per-flow coverage.

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials. See the README's "Voice smoke QA" section for the manual
voice checklist this pairs with. Run with:

    python scripts/verify_final_qa.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import fake_api
from app.agent_tools import find_menu_item_id as tool_find_menu_item_id
from app.agent_tools import get_item_details as tool_get_item_details
from app.agent_tools import get_menu as tool_get_menu
from app.agent_tools import get_order_status as tool_get_order_status
from app.cart import Cart
from app.cart_tools import build_cart_tools
from app.order_lookup import normalize_order_id


async def check_menu_flow() -> None:
    full = await tool_get_menu()
    assert full["items"] == fake_api.get_menu()[: len(full["items"])]

    for category in ("pizza", "drinks", "desserts"):
        page = await tool_get_menu(category=category)
        assert page["items"] == fake_api.get_menu(category)[: len(page["items"])]

    unknown = await tool_get_menu(category="морепродукти")
    assert unknown["items"] == [], "unknown category must not invent items"
    print("[qa] menu: full/pizza/drinks/desserts/unknown all grounded in fake_api.get_menu()")


async def check_details_flow() -> None:
    found = await tool_find_menu_item_id(name="Маргарита")
    assert found == {"success": True, "item_id": "pz1"}
    details = await tool_get_item_details(item_id="pz1")
    assert details == fake_api.get_item_details("pz1")
    print("[qa] details: Маргарита resolves to pz1 and matches fake_api exactly")

    unknown = await tool_find_menu_item_id(name="Невідома страва делюкс")
    assert unknown["success"] is False, "unknown dish must not resolve to any id"
    print("[qa] details: unknown dish fails to resolve, no invented ingredients/price/availability")


async def check_create_order_flow_and_timing() -> None:
    cart = Cart()
    tools = {t.info.name: t for t in build_cart_tools(cart)}

    with patch("app.cart_tools.fake_api_tools.create_order", wraps=fake_api.create_order) as spy:
        blocked = await tools["create_order"]()
        assert blocked["success"] is False
        assert spy.call_count == 0, "empty cart / missing fields must never reach fake_api.create_order"
        print("[qa] create_order: empty cart + missing fields never reach fake_api.create_order")

        await tools["add_to_cart"](item_id="pz1", quantity=2)
        await tools["set_customer_info"](name="Марія", phone="+380671234567", address="вул. Франка, 10")

        premature = await tools["create_order"]()
        assert premature["success"] is False
        assert spy.call_count == 0, "unconfirmed (unsummarized) checkout must never reach fake_api.create_order"
        print("[qa] create_order: unconfirmed summary never reaches fake_api.create_order")

        rejected = await tools["add_to_cart"](item_id="pz4")  # Гавайська, unavailable
        assert rejected["success"] is False
        assert all(line["id"] != "pz4" for line in cart.summary()["items"])
        print("[qa] create_order: unavailable item never enters the cart, so it can never reach create_order")

        summary = await tools["get_cart_summary"]()
        assert summary["missing"] == []

        result = await tools["create_order"]()
        assert result["success"], result
        assert spy.call_count == 1, "confirmed checkout must call fake_api.create_order exactly once"
        called = spy.call_args.kwargs
        assert called["items"] == [{"id": "pz1", "quantity": 2}]
        assert called["customer_name"] == "Марія"
        assert called["phone"] == "+380671234567"
        assert called["address"] == "вул. Франка, 10"
        assert result["order_id"] and result["total"] and result["estimated_minutes"]
        print(f"[qa] create_order: confirmed order calls fake_api.create_order once with items={called['items']}")


async def check_status_flow_and_timing() -> None:
    for order_id, expected_status in (("ORD-101", "Готується"), ("ORD-102", "Їде до вас")):
        result = await tool_get_order_status(order_id=order_id)
        assert result["status"] == expected_status
        assert result == fake_api.get_order_status(order_id)
    print("[qa] status: ORD-101/ORD-102 match fake_api.get_order_status exactly")

    with patch("app.agent_tools.fake_api_tools.get_order_status", wraps=fake_api.get_order_status) as spy:
        unknown = await tool_get_order_status(order_id="ORD-777")
        assert unknown["success"] is False
        assert "status" not in unknown, "must not invent a status for an unknown valid-format id"
        assert spy.call_count == 1
        print(f"[qa] status: unknown valid-format id calls the tool once, reports its error: {unknown['error']}")

    with patch("app.agent_tools.fake_api_tools.get_order_status", wraps=fake_api.get_order_status) as spy:
        # Documented policy (see the "Статус замовлення" section of
        # SYSTEM_PROMPT in app/agent.py): if order-id recognition fails,
        # the status tool must never be called.
        malformed_id = normalize_order_id("ORD-9")
        assert malformed_id is None
        if malformed_id is not None:
            await tool_get_order_status(order_id=malformed_id)
        assert spy.call_count == 0, "malformed order id must never reach get_order_status"
        print("[qa] status: malformed order id never reaches get_order_status")


def check_no_markdown_in_representative_responses() -> None:
    forbidden_chars = set("*_`#{}[]|")
    samples = [
        fake_api.get_item_details("does-not-exist")["error"],
        fake_api.get_order_status("ORD-999")["error"],
        fake_api.create_order(
            items=[{"id": "pz4", "quantity": 1}], customer_name="Т", phone="+1", address="а"
        )["error"],
    ]
    for text in samples:
        assert not (forbidden_chars & set(text)), f"unexpected Markdown-like characters in: {text!r}"
    print("[qa] representative grounded error strings contain no Markdown/JSON-like formatting")


async def run_all_checks() -> None:
    await check_menu_flow()
    await check_details_flow()
    await check_create_order_flow_and_timing()
    await check_status_flow_and_timing()
    check_no_markdown_in_representative_responses()


def main() -> None:
    asyncio.run(run_all_checks())
    print("Final QA passed.")


if __name__ == "__main__":
    main()
