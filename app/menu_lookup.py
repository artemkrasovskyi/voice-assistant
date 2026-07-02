"""Deterministic menu item name resolution, grounded in `fake_api.py`.

Used to resolve spoken item names (e.g. "Маргарита") to the fake API
item id (e.g. "pz1") before calling `get_item_details`, without any
fuzzy matching beyond exact (case/whitespace-insensitive) name matches
already present in the menu.
"""

from __future__ import annotations

from app.tools import get_menu


def resolve_item_id(name: str) -> str | None:
    """Return the menu item id whose name exactly matches `name`, or None."""
    normalized = name.strip().casefold()
    for item in get_menu():
        if item["name"].strip().casefold() == normalized:
            return item["id"]
    return None
