"""Deterministic checks for the Phase 3 menu / item-detail flow.

Verifies the data-level building blocks the agent's menu, item detail,
price, and availability answers must be grounded in: full menu, each
category, item-name resolution (`app/menu_lookup.py` and the
`find_menu_item_id` tool), and the fake API's own price/availability
fields for price and availability follow-ups.

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials, since the natural-language conversation itself is handled
by the OpenAI Realtime model per `app/agent.py`'s system prompt. Run
with:

    python scripts/verify_menu_flow.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.agent_tools import find_menu_item_id as tool_find_menu_item_id
from app.agent_tools import get_item_details as tool_get_item_details
from app.agent_tools import get_menu as tool_get_menu
from app.menu_lookup import resolve_item_id


async def check_full_menu() -> None:
    page = await tool_get_menu()
    assert page["total_count"] > 0, "expected a non-empty full menu"
    assert page["items"], "expected a non-empty first page"
    assert all({"id", "name", "price", "available", "category"} <= item.keys() for item in page["items"])
    print(f"[menu] full menu has {page['total_count']} item(s), first page has {len(page['items'])}")


async def check_categories() -> None:
    for category, expected_min in (("pizza", 4), ("drinks", 3), ("desserts", 2)):
        page = await tool_get_menu(category=category)
        assert page["total_count"] >= expected_min, f"expected >= {expected_min} {category} item(s)"
        assert all(item["category"] == category for item in page["items"])
        print(f"[menu:{category}] {page['total_count']} item(s), page has {len(page['items'])}")

    # Ukrainian spoken category aliases, as accepted by fake_api._CATEGORY_ALIASES.
    for alias, category in (("піци", "pizza"), ("напої", "drinks"), ("десерти", "desserts")):
        page = await tool_get_menu(category=alias)
        assert page["items"], f"expected alias '{alias}' to resolve to category '{category}'"
        assert all(item["category"] == category for item in page["items"])
    print("[menu] Ukrainian category aliases (піци/напої/десерти) resolve correctly")

    unknown = await tool_get_menu(category="суші")
    assert unknown["items"] == [] and unknown["total_count"] == 0, "expected an unknown category to return no items"
    print("[menu] unknown category returns no items (triggers clarification)")


async def check_item_name_resolution_and_details() -> None:
    assert resolve_item_id("Маргарита") == "pz1"
    assert resolve_item_id("маргарита") == "pz1", "resolution must be case-insensitive"
    assert resolve_item_id("  Маргарита  ") == "pz1", "resolution must ignore surrounding whitespace"

    found = await tool_find_menu_item_id(name="Маргарита")
    assert found == {"success": True, "item_id": "pz1"}
    details = await tool_get_item_details(item_id=found["item_id"])
    assert details["success"], details
    assert details["description"], "expected a non-empty composition/description"
    print(f"[item] Маргарита -> {found['item_id']}: {details['description']}")

    not_found = await tool_find_menu_item_id(name="Каприз")
    assert not_found == {"success": False, "error": "Позицію не знайдено"}
    assert resolve_item_id("Каприз") is None
    print("[item] unknown item name fails to resolve (triggers clarification)")


async def check_price_and_availability_followups() -> None:
    # "скільки коштує?" / "є в наявності?" follow-ups are answered from the
    # same item-details result the agent already has for the last discussed
    # item — verify that result carries both fields.
    margherita = await tool_get_item_details(item_id="pz1")
    assert margherita["price"] == 189
    assert margherita["available"] is True
    print(f"[followup] Маргарита price={margherita['price']}, available={margherita['available']}")

    hawaiian_id = await tool_find_menu_item_id(name="Гавайська")
    assert hawaiian_id == {"success": True, "item_id": "pz4"}
    hawaiian = await tool_get_item_details(item_id=hawaiian_id["item_id"])
    assert hawaiian["available"] is False, "Гавайська must be unavailable per fake_api.py"
    print(f"[followup] Гавайська available={hawaiian['available']} (unavailable, as expected)")


async def run_all_checks() -> None:
    await check_full_menu()
    await check_categories()
    await check_item_name_resolution_and_details()
    await check_price_and_availability_followups()


def main() -> None:
    asyncio.run(run_all_checks())
    print("Menu flow verification passed.")


if __name__ == "__main__":
    main()
