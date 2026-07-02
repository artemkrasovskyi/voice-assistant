"""Pure pagination helper for chunking long voice-unfriendly lists.

Used by tools that can return more items than fit in one short voice
turn (see `get_menu` in `app/agent_tools.py`), so the agent gets a
small first page plus a flag telling it whether to offer more instead
of listing everything in one turn.
"""

from __future__ import annotations

from typing import Any

PAGE_SIZE = 4


def paginate(items: list[Any], offset: int = 0, limit: int = PAGE_SIZE) -> dict[str, Any]:
    page = items[offset : offset + limit]
    has_more = offset + limit < len(items)
    return {
        "items": page,
        "total_count": len(items),
        "has_more": has_more,
        "next_offset": offset + limit if has_more else None,
    }
