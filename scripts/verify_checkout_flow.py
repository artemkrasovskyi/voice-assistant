"""Deterministic checks for the Phase 5 checkout flow.

Exercises the cart-bound tools from `app/cart_tools.py` end to end for
the final checkout handoff: collecting customer data, requiring a
fresh confirmed summary before `create_order`, passing exactly the
current cart items and customer data to it, reporting the grounded
success result, and preventing a duplicate order on repeated
confirmation after success.

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials. Run with:

    python scripts/verify_checkout_flow.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.cart import Cart
from app.cart_tools import build_cart_tools


def make_tools() -> tuple[Cart, dict]:
    cart = Cart()
    tools = {t.info.name: t for t in build_cart_tools(cart)}
    return cart, tools


async def check_empty_cart_blocks_checkout() -> None:
    _, tools = make_tools()
    result = await tools["create_order"]()
    assert result["success"] is False
    assert "cart" in result["missing"]
    print("[checkout] empty cart blocks checkout, asks what to add")


async def check_missing_customer_fields_block_checkout() -> None:
    _, tools = make_tools()
    await tools["add_to_cart"](item_id="pz1")

    result = await tools["create_order"]()
    assert result["missing"] == ["customer_name", "phone", "address"]
    print("[checkout] missing name/phone/address reported together")

    await tools["set_customer_info"](name="Оксана")
    result = await tools["create_order"]()
    assert result["missing"] == ["phone", "address"]

    await tools["set_customer_info"](phone="+380501112233")
    result = await tools["create_order"]()
    assert result["missing"] == ["address"]
    print("[checkout] each stored field reduces what's missing")


async def check_confirmation_required_and_invalidated_by_changes() -> None:
    _, tools = make_tools()
    await tools["add_to_cart"](item_id="pz1")
    await tools["set_customer_info"](name="Оксана", phone="+380501112233", address="вул. Шевченка, 3")

    unconfirmed = await tools["create_order"]()
    assert unconfirmed["success"] is False and "missing" not in unconfirmed
    print(f"[checkout] no create_order before a fresh summary: {unconfirmed['error']}")

    summary = await tools["get_cart_summary"]()
    assert summary["missing"] == []

    # cart change after summary must invalidate the pending confirmation
    await tools["add_to_cart"](item_id="dr1")
    stale_after_cart_change = await tools["create_order"]()
    assert stale_after_cart_change["success"] is False and "missing" not in stale_after_cart_change
    print("[checkout] cart change after summary invalidates confirmation")

    await tools["get_cart_summary"]()
    # customer data change after summary must also invalidate it
    await tools["set_customer_info"](address="вул. Шевченка, 5")
    stale_after_customer_change = await tools["create_order"]()
    assert stale_after_customer_change["success"] is False and "missing" not in stale_after_customer_change
    print("[checkout] customer data change after summary invalidates confirmation")


async def check_successful_checkout_and_no_duplicate() -> None:
    cart, tools = make_tools()
    await tools["add_to_cart"](item_id="pz1", quantity=2)
    await tools["add_to_cart"](item_id="dr1")
    await tools["set_customer_info"](
        name="Оксана", phone="+380501112233", address="вул. Шевченка, 3"
    )

    summary = await tools["get_cart_summary"]()
    expected_items = {(i["id"], i["quantity"]) for i in summary["items"]}
    assert expected_items == {("pz1", 2), ("dr1", 1)}

    order = await tools["create_order"]()
    assert order["success"], order
    assert set(order) >= {"order_id", "total", "items", "estimated_minutes"}
    assert order["total"] == summary["total"]
    print(f"[checkout] confirmed order created: {order['order_id']}, total {order['total']}, eta {order['estimated_minutes']}")

    assert cart.is_empty(), "cart must be cleared after a successful order"

    # Repeating "confirm" after success must not create a second order:
    # the cart (and thus the checkout snapshot) is gone, so create_order
    # can only report what's missing, never submit again.
    duplicate_attempt = await tools["create_order"]()
    assert duplicate_attempt["success"] is False
    assert "cart" in duplicate_attempt["missing"]
    print("[checkout] repeated confirmation after success does not create a duplicate order")


async def run_all_checks() -> None:
    await check_empty_cart_blocks_checkout()
    await check_missing_customer_fields_block_checkout()
    await check_confirmation_required_and_invalidated_by_changes()
    await check_successful_checkout_and_no_duplicate()


def main() -> None:
    asyncio.run(run_all_checks())
    print("Checkout flow verification passed.")


if __name__ == "__main__":
    main()
