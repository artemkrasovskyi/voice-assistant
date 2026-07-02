"""Stable import path for the mock pizza-ordering tools.

Re-exports the functions from the root-level `fake_api.py` so future
agent/tool-calling code can depend on `app.tools` instead of reaching
into the repository root directly.
"""

from __future__ import annotations

from fake_api import (
    create_order,
    get_item_details,
    get_menu,
    get_order_status,
)

__all__ = [
    "get_menu",
    "get_item_details",
    "create_order",
    "get_order_status",
]
