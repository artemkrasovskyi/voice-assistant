"""Standalone check that the mock pizza-ordering tools and their
LiveKit function-calling wrappers (`app/agent_tools.py`) work and stay
grounded in `fake_api.py`.

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials. Run with:

    python scripts/verify_mock_tools.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import fake_api
from app.agent_tools import (
    OrderItemInput,
    create_order as tool_create_order,
    get_item_details as tool_get_item_details,
    get_menu as tool_get_menu,
    get_order_status as tool_get_order_status,
)
from app.tools import create_order, get_menu, get_order_status


def check_grounded_reexports() -> None:
    """`app.tools` must re-export `fake_api.py` functions unchanged."""
    assert get_menu is fake_api.get_menu
    assert get_order_status is fake_api.get_order_status
    assert create_order is fake_api.create_order
    print("[grounding] app.tools re-exports fake_api functions unchanged")


async def check_tool_wrappers() -> None:
    category_page = await tool_get_menu(category="pizza")
    category_menu = category_page["items"]
    assert category_menu == get_menu("pizza")[: len(category_menu)], "category menu wrapper diverged from fake_api"
    assert category_menu, "expected at least one pizza in the menu"
    print(f"[menu] {len(category_menu)} pizza item(s) on page 1, e.g. {category_menu[0]['name']} — {category_menu[0]['price']}")

    full_page = await tool_get_menu()
    assert full_page["total_count"] == len(get_menu()), "full menu wrapper diverged from fake_api"

    details = await tool_get_item_details(item_id="pz1")
    assert details["success"], details
    print(f"[item details] pz1: {details['name']}, {details['description']}")

    missing_details = await tool_get_item_details(item_id="does-not-exist")
    assert missing_details["success"] is False, missing_details
    print(f"[item details] unknown item fails as expected: {missing_details['error']}")

    status = await tool_get_order_status(order_id="ORD-101")
    assert status == get_order_status("ORD-101"), "order status wrapper diverged from fake_api"
    assert status["success"], status
    print(f"[order status] ORD-101: {status['status']}, total {status['total']}")

    missing_status = await tool_get_order_status(order_id="ORD-999")
    assert missing_status["success"] is False, missing_status
    print(f"[order status] unknown order fails as expected: {missing_status['error']}")

    order = await tool_create_order(
        items=[OrderItemInput(id="pz1", quantity=1)],
        customer_name="Тестовий Клієнт",
        phone="+380000000000",
        address="вул. Тестова, 1",
    )
    assert order["success"], order
    print(f"[create order] {order['order_id']}: {order['items']}, total {order['total']}")

    unavailable_order = await tool_create_order(
        items=[OrderItemInput(id="pz4", quantity=1)],
        customer_name="Тестовий Клієнт",
        phone="+380000000000",
        address="вул. Тестова, 1",
    )
    assert unavailable_order["success"] is False, unavailable_order
    print(f"[create order] unavailable item fails as expected: {unavailable_order['error']}")


def main() -> None:
    check_grounded_reexports()
    asyncio.run(check_tool_wrappers())
    print("Mock tool verification passed.")


if __name__ == "__main__":
    main()
