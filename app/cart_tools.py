"""LiveKit function-calling tools bound to a single session's `Cart`.

`build_cart_tools` returns fresh tool closures over one `Cart` instance
so each voice conversation gets isolated cart state (see
`app/agent.py`, which creates one `Cart` per session). Availability is
always re-checked against `fake_api.py` before adding an item, and
`create_order` only calls the fake API once the cart and required
customer fields are present and unchanged since the last summary.
"""

from __future__ import annotations

from typing import Any

from livekit.agents import function_tool

from app import tools as fake_api_tools
from app.cart import Cart
from app.tool_safety import safe_call


def build_cart_tools(cart: Cart) -> list[Any]:
    @function_tool
    async def add_to_cart(item_id: str, quantity: int = 1) -> dict[str, Any]:
        """Add an available menu item to the cart, or increase its quantity if already present.

        Args:
            item_id: The menu item id, resolved via the menu or item-name lookup tools.
            quantity: How many to add. Must be a positive integer.
        """
        if quantity < 1:
            return {"success": False, "error": "Кількість має бути додатним числом"}
        details = safe_call(
            lambda: fake_api_tools.get_item_details(item_id),
            "Не вдалося перевірити цю позицію зараз",
        )
        if not details["success"]:
            return details
        if not details["available"]:
            return {"success": False, "error": f"«{details['name']}» зараз недоступна"}
        cart.add(item_id, details["name"], details["price"], quantity)
        return {"success": True, **cart.summary()}

    @function_tool
    async def set_cart_item_quantity(item_id: str, quantity: int) -> dict[str, Any]:
        """Change the quantity of an item already in the cart.

        Args:
            item_id: The menu item id of the cart line to update.
            quantity: The new quantity. Must be a positive integer; use the
                remove tool to take an item out entirely.
        """
        if quantity < 1:
            return {"success": False, "error": "Кількість має бути додатним числом"}
        if not cart.set_quantity(item_id, quantity):
            return {"success": False, "error": "Цієї позиції немає в кошику"}
        return {"success": True, **cart.summary()}

    @function_tool
    async def remove_from_cart(item_id: str) -> dict[str, Any]:
        """Remove an item from the cart entirely.

        Args:
            item_id: The menu item id of the cart line to remove.
        """
        if not cart.remove(item_id):
            return {"success": False, "error": "Цієї позиції немає в кошику"}
        return {"success": True, **cart.summary()}

    @function_tool
    async def get_cart_summary() -> dict[str, Any]:
        """Return the current cart contents, total, and customer info.

        Call this to build the order summary before asking the user for
        confirmation. `create_order` only succeeds if nothing changes
        between calling this and calling it.
        """
        cart.mark_summarized()
        return {
            **cart.summary(),
            "customer_name": cart.customer_name,
            "phone": cart.phone,
            "address": cart.address,
            "missing": cart.missing_requirements(),
        }

    @function_tool
    async def set_customer_info(
        name: str | None = None, phone: str | None = None, address: str | None = None
    ) -> dict[str, Any]:
        """Record the customer's name, phone, and/or delivery address as they are provided.

        Blank or whitespace-only values are rejected (not stored) and
        listed in `rejected_blank` — ask the user for that field again.

        Args:
            name: Customer's name, if just provided.
            phone: Customer's phone number, if just provided.
            address: Delivery address, if just provided.
        """
        rejected = cart.set_customer_info(name=name, phone=phone, address=address)
        return {"success": True, "missing": cart.missing_requirements(), "rejected_blank": rejected}

    @function_tool
    async def create_order() -> dict[str, Any]:
        """Create the order from the current cart and customer info.

        Only call this after calling the cart summary tool with no cart
        or customer changes since, and after the user has verbally
        confirmed the summarized order.
        """
        missing = cart.missing_requirements()
        if missing:
            return {"success": False, "error": "not_ready", "missing": missing}
        if not cart.is_summary_fresh():
            return {
                "success": False,
                "error": "Кошик змінився — спершу підсумуй актуальне замовлення ще раз",
            }
        result = safe_call(
            lambda: fake_api_tools.create_order(
                items=cart.to_order_items(),
                customer_name=cart.customer_name,
                phone=cart.phone,
                address=cart.address,
            ),
            "Не вдалося оформити замовлення зараз",
        )
        if result["success"]:
            cart.clear()
        return result

    return [
        add_to_cart,
        set_cart_item_quantity,
        remove_from_cart,
        get_cart_summary,
        set_customer_info,
        create_order,
    ]
