"""Exception boundary helper for LiveKit tool bodies.

Used inside `app/agent_tools.py` and `app/cart_tools.py` tool bodies so
an unexpected exception (a bug, not an expected `fake_api.py` failure
dict) becomes a short, grounded Ukrainian recovery message instead of
raising through the LiveKit tool-calling layer, exposing stack traces
or exception names, or losing cart/checkout state.
"""

from __future__ import annotations

import logging
from typing import Any, Callable

logger = logging.getLogger("pizza-agent")


def safe_call(func: Callable[[], dict[str, Any]], error_message: str) -> dict[str, Any]:
    try:
        return func()
    except Exception:
        logger.exception("Tool call failed")
        return {"success": False, "error": error_message}
