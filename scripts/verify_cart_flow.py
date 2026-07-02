"""Deterministic checks for the Phase 4 session cart and order guards.

Exercises `app/cart.py` and the cart-bound tools in `app/cart_tools.py`
directly: adding/changing/removing items, availability rejection, and
the guards that block `create_order` until the cart and customer info
are complete and freshly summarized.

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials. Run with:

    python scripts/verify_cart_flow.py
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


async def check_empty_cart() -> None:
    cart, _ = make_tools()
    assert cart.is_empty()
    assert cart.summary() == {"items": [], "total": 0}
    print("[cart] starts empty")


async def check_add_and_quantities() -> None:
    cart, tools = make_tools()

    added = await tools["add_to_cart"](item_id="pz1")
    assert added["success"], added
    assert added["items"] == [{"id": "pz1", "name": "Маргарита", "quantity": 1, "line_price": 189}]
    print("[cart] add default quantity 1")

    added_qty = await tools["add_to_cart"](item_id="dr1", quantity=2)
    assert added_qty["success"], added_qty
    dr1_line = next(i for i in added_qty["items"] if i["id"] == "dr1")
    assert dr1_line == {"id": "dr1", "name": "Coca-Cola 0.5л", "quantity": 2, "line_price": 98}
    print("[cart] add explicit quantity 2")

    repeated = await tools["add_to_cart"](item_id="pz1")
    pz1_line = next(i for i in repeated["items"] if i["id"] == "pz1")
    assert pz1_line["quantity"] == 2, "repeated add must increase quantity, not duplicate"
    print("[cart] repeated add increases quantity")

    assert len(repeated["items"]) == 2, "expected two distinct cart lines"
    assert repeated["total"] == 189 * 2 + 49 * 2
    print(f"[cart] multiple items, total={repeated['total']}")

    changed = await tools["set_cart_item_quantity"](item_id="pz1", quantity=5)
    assert changed["success"], changed
    assert next(i for i in changed["items"] if i["id"] == "pz1")["quantity"] == 5
    print("[cart] change existing item quantity")

    invalid_qty = await tools["add_to_cart"](item_id="pz1", quantity=0)
    assert invalid_qty["success"] is False, invalid_qty
    print(f"[cart] invalid quantity rejected: {invalid_qty['error']}")

    missing_change = await tools["set_cart_item_quantity"](item_id="ds1", quantity=1)
    assert missing_change["success"] is False, missing_change
    print(f"[cart] change on missing item rejected: {missing_change['error']}")

    removed = await tools["remove_from_cart"](item_id="pz1")
    assert removed["success"], removed
    assert all(i["id"] != "pz1" for i in removed["items"])
    assert any(i["id"] == "dr1" for i in removed["items"]), "removing one item must not affect others"
    print("[cart] remove one item, others remain")

    missing_remove = await tools["remove_from_cart"](item_id="pz1")
    assert missing_remove["success"] is False, missing_remove
    print(f"[cart] remove missing item rejected: {missing_remove['error']}")


async def check_unavailable_item_rejected() -> None:
    cart, tools = make_tools()
    result = await tools["add_to_cart"](item_id="pz4")  # Гавайська, available=False
    assert result["success"] is False, result
    assert cart.is_empty(), "unavailable item must not be added to the cart"
    print(f"[cart] unavailable item rejected and not stored: {result['error']}")


async def check_order_guards() -> None:
    cart, tools = make_tools()

    empty_cart_attempt = await tools["create_order"]()
    assert empty_cart_attempt["success"] is False
    assert "cart" in empty_cart_attempt["missing"]
    print("[guard] empty cart blocks order creation")

    await tools["add_to_cart"](item_id="pz1")

    missing_name = await tools["create_order"]()
    assert missing_name["success"] is False
    assert "customer_name" in missing_name["missing"]
    print("[guard] missing customer name blocks order creation")

    await tools["set_customer_info"](name="Тестовий Клієнт")
    missing_phone = await tools["create_order"]()
    assert "phone" in missing_phone["missing"]
    print("[guard] missing phone blocks order creation")

    await tools["set_customer_info"](phone="+380000000000")
    missing_address = await tools["create_order"]()
    assert "address" in missing_address["missing"]
    print("[guard] missing address blocks order creation")

    await tools["set_customer_info"](address="вул. Тестова, 1")
    stale_summary_attempt = await tools["create_order"]()
    assert stale_summary_attempt["success"] is False
    assert "missing" not in stale_summary_attempt
    print(f"[guard] create_order without a fresh summary is blocked: {stale_summary_attempt['error']}")

    summary = await tools["get_cart_summary"]()
    assert summary["missing"] == []
    print(f"[guard] summary is ready: {summary['items']}, total={summary['total']}")

    order = await tools["create_order"]()
    assert order["success"], order
    print(f"[guard] confirmed order created: {order['order_id']}, total {order['total']}")
    assert cart.is_empty(), "cart must be cleared after a successful order"
    print("[guard] cart cleared after order creation")

    await tools["add_to_cart"](item_id="pz1")
    await tools["get_cart_summary"]()
    await tools["add_to_cart"](item_id="dr1")  # cart changed after summary
    reset_attempt = await tools["create_order"]()
    assert reset_attempt["success"] is False
    print("[guard] cart change after summary resets confirmation")


async def run_all_checks() -> None:
    await check_empty_cart()
    await check_add_and_quantities()
    await check_unavailable_item_rejected()
    await check_order_guards()


def main() -> None:
    asyncio.run(run_all_checks())
    print("Cart flow verification passed.")


if __name__ == "__main__":
    main()
