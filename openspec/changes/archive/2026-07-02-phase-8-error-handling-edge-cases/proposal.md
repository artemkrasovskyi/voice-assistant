## Why

The core flows need to remain stable when users provide invalid input or tools fail. Phase 8 defines graceful handling for common errors so the agent asks for a correction, preserves useful state, and never invents menu, order, or status data.

## What Changes

- Handle unknown menu categories with a short Ukrainian recovery prompt.
- Handle unknown dishes or unresolved item names without inventing details.
- Reject unavailable items before they enter the cart.
- Treat empty phone or address as missing checkout data.
- Handle invalid or malformed order ids without guessing a status.
- Catch tool exceptions and respond with a short recovery message.
- Support menu requests after an order has already started without losing the cart or checkout state.

## Capabilities

### New Capabilities

- `error-handling-edge-cases`: Cross-flow error handling for unknown categories, unknown dishes, unavailable items, empty checkout fields, invalid order ids, tool failures, and menu requests during an active order.

### Modified Capabilities

- None.

## Impact

- Affected code: agent routing, validation helpers, tool-call wrappers, error response formatting, cart/checkout state preservation, and verification scripts.
- Affected APIs: no changes to `fake_api.py`; fake API errors and exceptions are handled at the agent layer.
- Dependencies: assumes previous menu, cart, checkout, status, and conversation-polishing flows are implemented or being implemented.
