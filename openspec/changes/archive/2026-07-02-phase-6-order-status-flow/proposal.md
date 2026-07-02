## Why

The agent has access to the order status tool, but users need a stable voice flow for checking an order by number. Phase 6 defines how the agent recognizes order ids, calls `get_order_status`, and answers only from fake API results.

## What Changes

- Recognize order numbers in the `ORD-###` format from user speech or text.
- Ask for an order id when the user requests status without providing one.
- Call `get_order_status(order_id)` for status lookup.
- Correctly handle existing fake API orders `ORD-101` and `ORD-102`.
- Correctly handle missing orders using the tool error response.
- Prevent invented statuses, totals, or item lists in status answers.

## Capabilities

### New Capabilities

- `order-status-flow`: Conversation behavior for recognizing order ids, checking order status through `get_order_status`, and returning grounded Ukrainian status answers.

### Modified Capabilities

- None.

## Impact

- Affected code: agent prompt/instructions, order-id parsing or normalization helpers, order status response formatting, and local/manual verification scripts.
- Affected APIs: uses the Phase 2 `get_order_status` tool; `fake_api.py` remains unchanged.
- Dependencies: Phase 6 assumes Phase 2 tool integration is implemented.
