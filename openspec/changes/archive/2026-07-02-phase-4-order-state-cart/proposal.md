## Why

Before the agent can create reliable orders, it needs an explicit cart state that can survive a multi-turn voice conversation. Phase 4 adds cart behavior so users can add several available items, set quantities, change or remove positions, and only proceed toward order creation when required customer data is present.

## What Changes

- Add session-level cart state for selected menu items.
- Support quantities for each cart item.
- Support multiple different items in one cart.
- Support changing item quantity and removing an item from the cart.
- Prevent unavailable items from being added to the cart.
- Prevent order creation when the cart or required customer fields are missing.
- Keep cart summaries short, Ukrainian, voice-friendly, and grounded in fake API item names and prices.

## Capabilities

### New Capabilities

- `order-state-cart`: Conversation state and behavior for collecting, editing, validating, and summarizing a cart before order creation.

### Modified Capabilities

- None.

## Impact

- Affected code: agent conversation state, cart helper functions, item resolution integration, order preflight checks, and local/manual verification scripts.
- Affected APIs: uses fake API menu/item details and create-order tools from earlier phases; `fake_api.py` remains unchanged.
- Dependencies: Phase 4 assumes Phase 2 tool integration and Phase 3 menu item resolution are implemented.
