## Why

After the agent can build a cart, it needs a reliable checkout flow that collects customer details and submits the order exactly once, only after explicit confirmation. Phase 5 defines the final order handoff to `create_order` and the success response grounded in fake API output.

## What Changes

- Collect customer name, phone, and delivery address before checkout.
- Confirm the final cart contents and customer data before order creation.
- Call `create_order` only after the user confirms the summarized order.
- Pass cart item ids and quantities plus customer name, phone, and address to `create_order`.
- Return the `order_id`, `total`, and `estimated_minutes` from the create-order result without changing those values.
- Handle create-order failures with short grounded Ukrainian responses.

## Capabilities

### New Capabilities

- `checkout-flow`: Final checkout behavior for collecting required customer data, confirming order details, invoking `create_order`, and reporting the created order result.

### Modified Capabilities

- None.

## Impact

- Affected code: agent checkout state, prompt/instructions, cart-to-create-order mapping, create-order response handling, and verification scripts.
- Affected APIs: uses the Phase 2 `create_order` tool and Phase 4 cart state; `fake_api.py` remains unchanged.
- Dependencies: Phase 5 assumes Phase 2 tool integration and Phase 4 cart state are implemented.
