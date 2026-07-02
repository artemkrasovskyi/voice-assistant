## 1. Prerequisites

- [x] 1.1 Confirm Phase 2 fake API tool integration is implemented before applying cart behavior.
- [x] 1.2 Confirm Phase 3 item-name resolution is available for resolving spoken item names to fake API item ids.

## 2. Cart State

- [x] 2.1 Add a per-conversation cart state object that starts empty for each new agent session.
- [x] 2.2 Store cart items by fake API item id with returned name, unit price, availability, and quantity.
- [x] 2.3 Add helper logic to calculate line prices and cart total from cart state.

## 3. Cart Operations

- [x] 3.1 Implement adding an available item with default quantity `1`.
- [x] 3.2 Implement adding an item with an explicit positive integer quantity.
- [x] 3.3 Implement repeated adds as quantity increases for the existing cart item.
- [x] 3.4 Implement support for multiple different cart items.
- [x] 3.5 Implement changing quantity for an existing cart item.
- [x] 3.6 Implement removing an existing cart item without affecting other cart items.
- [x] 3.7 Add clarification handling for missing, invalid, or ambiguous item and quantity requests.

## 4. Guards

- [x] 4.1 Check fake API availability before adding an item and reject unavailable items without updating the cart.
- [x] 4.2 Block order creation when the cart is empty.
- [x] 4.3 Block order creation when customer name is missing.
- [x] 4.4 Block order creation when phone is missing.
- [x] 4.5 Block order creation when delivery address is missing.
- [x] 4.6 Revalidate cart and require a fresh summary and confirmation before calling `create_order`.

## 5. Voice Responses

- [x] 5.1 Add concise Ukrainian confirmations for add, change, and remove actions.
- [x] 5.2 Add concise Ukrainian cart summaries with returned item names, quantities, line prices, and total.
- [x] 5.3 Ensure cart responses contain no Markdown, JSON, or invented menu values.

## 6. Verification

- [x] 6.1 Add deterministic local checks for empty cart, add item, explicit quantity, repeated add, multiple items, change quantity, remove item, and cart total.
- [x] 6.2 Add deterministic local checks that "Гавайська" is rejected as unavailable and is not stored in the cart.
- [x] 6.3 Add deterministic local checks that `create_order` is not called without cart items, customer name, phone, delivery address, and confirmation.
- [x] 6.4 Document manual voice checks for adding, changing, removing, unavailable item rejection, and missing required data.

## 7. Validation

- [x] 7.1 Run the local Phase 4 verification checks.
- [x] 7.2 Run `openspec validate --all --strict --no-interactive`.
