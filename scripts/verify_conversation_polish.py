"""Deterministic checks for the Phase 7 conversation-polishing rules.

Covers the pieces of cross-flow polish that can be verified without a
running LLM: menu pagination/chunking (`app/pagination.py` and the
`get_menu` tool), that clarification only asks for genuinely missing
fields (`Cart.missing_requirements`), and that the system prompt
documents the required style/interruption/change-of-mind rules.
Natural-language behavior itself (concise Ukrainian phrasing,
interruption handling, cancellation wording) is the OpenAI Realtime
model's responsibility per `app/agent.py`'s instructions and is
exercised manually (see README).

Does not start a LiveKit agent, connect to OpenAI, or require any
credentials. Run with:

    python scripts/verify_conversation_polish.py
"""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.agent import SYSTEM_PROMPT
from app.agent_tools import get_menu as tool_get_menu
from app.cart import Cart
from app.pagination import paginate


def check_paginate_helper() -> None:
    items = list(range(10))

    first = paginate(items, offset=0, limit=4)
    assert first == {"items": [0, 1, 2, 3], "total_count": 10, "has_more": True, "next_offset": 4}

    second = paginate(items, offset=4, limit=4)
    assert second == {"items": [4, 5, 6, 7], "total_count": 10, "has_more": True, "next_offset": 8}

    last = paginate(items, offset=8, limit=4)
    assert last == {"items": [8, 9], "total_count": 10, "has_more": False, "next_offset": None}

    short = paginate([1, 2], offset=0, limit=4)
    assert short == {"items": [1, 2], "total_count": 2, "has_more": False, "next_offset": None}
    print("[pagination] paginate() chunks, tracks total_count, has_more, next_offset")


async def check_menu_chunking() -> None:
    first_page = await tool_get_menu()
    assert len(first_page["items"]) <= 4, "full menu must not list more than 4 items in one call"
    assert first_page["has_more"] is True, "10-item menu must report more pages available"
    assert first_page["next_offset"] == 4
    print(f"[menu] first page has {len(first_page['items'])} of {first_page['total_count']} items, has_more=True")

    continued = await tool_get_menu(offset=first_page["next_offset"])
    assert len(continued["items"]) <= 4
    print(f"[menu] continuation page (offset={first_page['next_offset']}) has {len(continued['items'])} items")

    small_category = await tool_get_menu(category="desserts")
    assert small_category["has_more"] is False, "category with <= 4 items must fit on one page"
    assert len(small_category["items"]) == small_category["total_count"]
    print("[menu] small category (desserts) fits on a single page")


def check_missing_info_is_minimal() -> None:
    cart = Cart()
    cart.add("pz1", "Маргарита", 189, 1)
    cart.set_customer_info(name="Оксана", phone="+380501112233")

    missing = cart.missing_requirements()
    assert missing == ["address"], f"expected only address missing, got {missing}"
    print("[clarify] only the actually-missing field (address) is reported, not name/phone again")


def check_prompt_documents_polish_rules() -> None:
    required_phrases = [
        "без Markdown",
        "без JSON",
        "не повторюй дані",
        "перебиває",
        "скасовує оформлення",
    ]
    missing = [phrase for phrase in required_phrases if phrase not in SYSTEM_PROMPT]
    assert not missing, f"system prompt is missing expected polish guidance: {missing}"
    print("[prompt] system prompt documents style, no-repeat, interruption, and cancellation rules")


async def run_all_checks() -> None:
    check_paginate_helper()
    await check_menu_chunking()
    check_missing_info_is_minimal()
    check_prompt_documents_polish_rules()


def main() -> None:
    asyncio.run(run_all_checks())
    print("Conversation polish verification passed.")


if __name__ == "__main__":
    main()
