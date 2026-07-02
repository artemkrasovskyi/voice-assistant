"""Standalone check that the mock pizza-ordering tools work.

Calls menu and order functions directly, without starting a LiveKit
agent, connecting to OpenAI, or requiring any credentials. Run with:

    python scripts/verify_mock_tools.py
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.tools import create_order, get_menu, get_order_status


def main() -> None:
    menu = get_menu("pizza")
    assert menu, "expected at least one pizza in the menu"
    print(f"[menu] {len(menu)} pizza item(s), e.g. {menu[0]['name']} — {menu[0]['price']}")

    status = get_order_status("ORD-101")
    assert status["success"], status
    print(f"[order status] ORD-101: {status['status']}, total {status['total']}")

    order = create_order(
        items=[{"id": "pz1", "quantity": 1}],
        customer_name="Тестовий Клієнт",
        phone="+380000000000",
        address="вул. Тестова, 1",
    )
    assert order["success"], order
    print(f"[create order] {order['order_id']}: {order['items']}, total {order['total']}")

    print("Mock tool verification passed.")


if __name__ == "__main__":
    main()
