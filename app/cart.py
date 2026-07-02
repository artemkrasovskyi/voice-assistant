"""Session-scoped shopping cart state for the voice ordering flow.

A `Cart` instance is created per agent session (see `app/agent.py`) and
holds selected menu items, quantities, and customer info gathered
during a single conversation. It does not touch `fake_api.py` directly;
callers (see `app/cart_tools.py`) are responsible for validating item
availability against the fake API before adding to the cart.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class CartLine:
    id: str
    name: str
    price: int
    quantity: int

    @property
    def line_total(self) -> int:
        return self.price * self.quantity


class Cart:
    def __init__(self) -> None:
        self._lines: dict[str, CartLine] = {}
        self.customer_name: str | None = None
        self.phone: str | None = None
        self.address: str | None = None
        self._version = 0
        self._summarized_version: int | None = None

    def _touch(self) -> None:
        self._version += 1
        self._summarized_version = None

    def add(self, item_id: str, name: str, price: int, quantity: int = 1) -> None:
        line = self._lines.get(item_id)
        if line is not None:
            line.quantity += quantity
        else:
            self._lines[item_id] = CartLine(id=item_id, name=name, price=price, quantity=quantity)
        self._touch()

    def set_quantity(self, item_id: str, quantity: int) -> bool:
        line = self._lines.get(item_id)
        if line is None:
            return False
        line.quantity = quantity
        self._touch()
        return True

    def remove(self, item_id: str) -> bool:
        if item_id not in self._lines:
            return False
        del self._lines[item_id]
        self._touch()
        return True

    def is_empty(self) -> bool:
        return not self._lines

    def total(self) -> int:
        return sum(line.line_total for line in self._lines.values())

    def summary(self) -> dict:
        return {
            "items": [
                {"id": line.id, "name": line.name, "quantity": line.quantity, "line_price": line.line_total}
                for line in self._lines.values()
            ],
            "total": self.total(),
        }

    def set_customer_info(
        self, *, name: str | None = None, phone: str | None = None, address: str | None = None
    ) -> list[str]:
        """Store non-blank fields. Returns the names of fields that were
        blank/whitespace-only and thus rejected (left unset/unchanged),
        so callers can ask the user to provide that field again."""
        rejected = []
        for field, value in (("customer_name", name), ("phone", phone), ("address", address)):
            if value is None:
                continue
            stripped = value.strip()
            if stripped:
                setattr(self, field, stripped)
            else:
                rejected.append(field)
        self._touch()
        return rejected

    def missing_requirements(self) -> list[str]:
        missing = []
        if self.is_empty():
            missing.append("cart")
        if not self.customer_name:
            missing.append("customer_name")
        if not self.phone:
            missing.append("phone")
        if not self.address:
            missing.append("address")
        return missing

    def mark_summarized(self) -> None:
        self._summarized_version = self._version

    def is_summary_fresh(self) -> bool:
        return self._summarized_version == self._version

    def to_order_items(self) -> list[dict]:
        return [{"id": line.id, "quantity": line.quantity} for line in self._lines.values()]

    def clear(self) -> None:
        self._lines.clear()
        self.customer_name = None
        self.phone = None
        self.address = None
        self._touch()
