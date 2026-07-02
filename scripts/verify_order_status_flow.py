"""Deterministic checks for the Phase 6 order-status conversation flow.

Verifies order-id recognition/normalization (`app/order_lookup.py` and
the `find_order_id` tool) and that `get_order_status` answers are
grounded in `fake_api.py` for known and unknown orders.

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials. Run with:

    python scripts/verify_order_status_flow.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.agent_tools import find_order_id as tool_find_order_id
from app.agent_tools import get_order_status as tool_get_order_status
from app.order_lookup import normalize_order_id


def check_normalization() -> None:
    assert normalize_order_id("ORD-101") == "ORD-101"
    assert normalize_order_id("ord-101") == "ORD-101", "must normalize lowercase"
    assert normalize_order_id("ORD 101") == "ORD-101", "must normalize spaced form"
    assert normalize_order_id("Хочу дізнатись статус ORD-101 будь ласка") == "ORD-101"
    print("[order-id] exact/lowercase/spaced variants normalize to ORD-101")

    assert normalize_order_id("ORD-10") is None, "incomplete order number must not be guessed"
    assert normalize_order_id("ORD-10199") is None, "over-long order number must not be guessed"
    assert normalize_order_id("який у мене статус") is None, "no order id present"
    print("[order-id] incomplete/ambiguous/missing numbers do not normalize")


async def check_find_order_id_tool() -> None:
    found = await tool_find_order_id(text="ord 101")
    assert found == {"success": True, "order_id": "ORD-101"}

    not_found = await tool_find_order_id(text="я не пам'ятаю номер")
    assert not_found["success"] is False
    print("[order-id] find_order_id tool matches direct normalization behavior")


async def check_known_orders() -> None:
    status_101 = await tool_get_order_status(order_id="ORD-101")
    assert status_101["success"], status_101
    assert status_101["status"] == "Готується"
    assert status_101["total"] == 327
    print(f"[status] ORD-101: {status_101['status']}, items={status_101['items']}, total={status_101['total']}")

    status_102 = await tool_get_order_status(order_id="ORD-102")
    assert status_102["success"], status_102
    assert status_102["status"] == "Їде до вас"
    assert status_102["total"] == 378
    print(f"[status] ORD-102: {status_102['status']}, items={status_102['items']}, total={status_102['total']}")


async def check_normalized_id_reaches_tool() -> None:
    for spoken in ("ord-101", "ORD 101"):
        order_id = normalize_order_id(spoken)
        result = await tool_get_order_status(order_id=order_id)
        assert result["success"] and result["status"] == "Готується"
    print("[status] normalized ord-101 / ORD 101 both resolve ORD-101's status")


async def check_unknown_order() -> None:
    result = await tool_get_order_status(order_id="ORD-999")
    assert result["success"] is False
    assert "status" not in result and "total" not in result, "must not invent status/total on failure"
    print(f"[status] ORD-999 not found, no invented status: {result['error']}")


async def run_all_checks() -> None:
    check_normalization()
    await check_find_order_id_tool()
    await check_known_orders()
    await check_normalized_id_reaches_tool()
    await check_unknown_order()


def main() -> None:
    asyncio.run(run_all_checks())
    print("Order status flow verification passed.")


if __name__ == "__main__":
    main()
