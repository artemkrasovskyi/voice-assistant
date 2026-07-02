"""LiveKit function-calling tools backed by the `fake_api.py` mock backend.

Each tool is a thin wrapper around `app.tools` (which re-exports the
`fake_api.py` functions). Wrappers only adapt naming, docstrings, and
parameter schemas for the OpenAI Realtime function-calling interface —
menu, price, availability, order, and status data always come from
`fake_api.py` unchanged.

`create_order` here takes explicit items/customer args and is kept for
direct testing (see `scripts/verify_mock_tools.py`); the live agent
(see `app/agent.py`) instead registers the cart-bound `create_order`
tool from `app/cart_tools.py`, which enforces the Phase 4 cart/
confirmation guards before calling `fake_api.create_order`.
"""

from __future__ import annotations

from typing import Any

from livekit.agents import function_tool
from pydantic import BaseModel

from app import tools as fake_api_tools
from app.menu_lookup import resolve_item_id
from app.order_lookup import normalize_order_id
from app.pagination import paginate
from app.tool_safety import safe_call


class OrderItemInput(BaseModel):
    id: str
    quantity: int


@function_tool
async def get_menu(category: str | None = None, offset: int = 0) -> dict[str, Any]:
    """Return a page of the restaurant menu, optionally filtered by category.

    Returns at most 4 items per call to keep voice answers short. If
    `has_more` is true, only call again with `offset=next_offset` when
    the user explicitly asks to hear more.

    Args:
        category: Optional menu category (e.g. pizza, drinks, desserts).
            Omit to return the full menu.
        offset: Pagination offset; 0 for the first page.
    """
    return safe_call(
        lambda: paginate(fake_api_tools.get_menu(category), offset=offset),
        "Не вдалося перевірити меню зараз",
    )


@function_tool
async def find_menu_item_id(name: str) -> dict[str, Any]:
    """Resolve a spoken menu item name to its menu item id.

    Call this before the item details tool whenever you only have an
    item name (e.g. from the user), not an id from a prior menu result.

    Args:
        name: The menu item name as spoken by the user (e.g. "Маргарита").
    """
    item_id = resolve_item_id(name)
    if item_id is None:
        return {"success": False, "error": "Позицію не знайдено"}
    return {"success": True, "item_id": item_id}


@function_tool
async def get_item_details(item_id: str) -> dict[str, Any]:
    """Return full details (description, size, price, availability) for a menu item.

    Args:
        item_id: The menu item id, as returned by the menu tool.
    """
    return safe_call(
        lambda: fake_api_tools.get_item_details(item_id),
        "Не вдалося перевірити цю позицію зараз",
    )


@function_tool
async def create_order(
    items: list[OrderItemInput],
    customer_name: str,
    phone: str,
    address: str,
) -> dict[str, Any]:
    """Create an order. Only call this after the customer has confirmed the summarized order.

    Args:
        items: Ordered menu items, each with a menu item id and quantity.
        customer_name: The customer's name.
        phone: The customer's phone number.
        address: The delivery address.
    """
    return safe_call(
        lambda: fake_api_tools.create_order(
            items=[item.model_dump() for item in items],
            customer_name=customer_name,
            phone=phone,
            address=address,
        ),
        "Не вдалося оформити замовлення зараз",
    )


@function_tool
async def find_order_id(text: str) -> dict[str, Any]:
    """Recognize and normalize a spoken or typed order number to `ORD-###` form.

    Call this before the order status tool whenever the order number is
    not already in exact `ORD-###` form (e.g. lowercase, spaced, or
    embedded in a sentence). Does not guess incomplete or ambiguous
    numbers — if it fails, ask the user to repeat the order number.

    Args:
        text: The user's utterance or order number as given (e.g. "ord 101").
    """
    order_id = normalize_order_id(text)
    if order_id is None:
        return {"success": False, "error": "Не вдалося розпізнати номер замовлення"}
    return {"success": True, "order_id": order_id}


@function_tool
async def get_order_status(order_id: str) -> dict[str, Any]:
    """Return the status, items, and total for an existing order.

    Args:
        order_id: The order id to look up, in `ORD-###` form as returned
            by the order id recognition tool.
    """
    return safe_call(
        lambda: fake_api_tools.get_order_status(order_id),
        "Не вдалося перевірити статус зараз",
    )


# Registered directly on the agent; cart operations and cart-bound
# order creation are added per-session by `app/agent.py` via
# `app.cart_tools.build_cart_tools`.
STATIC_AGENT_TOOLS = [
    get_menu,
    find_menu_item_id,
    get_item_details,
    find_order_id,
    get_order_status,
]
