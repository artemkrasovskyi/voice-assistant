"""Deterministic order-id recognition for the order status flow.

Recognizes the fake API's `ORD-###` order id format and normalizes safe
spoken/typed variants (lowercase, spaced) to it. Incomplete or
ambiguous numbers (wrong digit count) are not guessed — they return
`None` so the caller can ask the user to repeat the order number.
"""

from __future__ import annotations

import re

_ORDER_ID_PATTERN = re.compile(r"\bORD[\s-]?(\d{3})\b", re.IGNORECASE)


def normalize_order_id(text: str) -> str | None:
    """Extract and normalize an `ORD-###` order id from free text, or None."""
    match = _ORDER_ID_PATTERN.search(text)
    if match is None:
        return None
    return f"ORD-{match.group(1)}"
