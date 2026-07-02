## Why

Phase 1 starts a minimal LiveKit voice agent, but the restaurant assistant still cannot use the project menu, order, or status data. Phase 2 adds tool integration so the agent can answer from `fake_api.py` instead of inventing menu items, prices, availability, totals, or statuses.

## What Changes

- Register function-calling tools backed by `fake_api.py`.
- Wrap `get_menu`, `get_item_details`, `get_order_status`, and `create_order` for use by the LiveKit agent session.
- Define clear tool parameter schemas for the OpenAI Realtime function-calling interface.
- Update the agent instructions so Ukrainian voice responses stay short, natural, and grounded in tool results.
- Require order creation to happen only after collecting required customer/order fields, summarizing the order, and receiving confirmation.
- Add verification that menu and price responses come from fake API results.

## Capabilities

### New Capabilities

- `pizza-tool-integration`: Function-calling tools that expose the pizza fake API to the voice agent and constrain the agent to grounded menu, item, order, and status responses.

### Modified Capabilities

- None.

## Impact

- Affected code: LiveKit agent worker/session code, tool registration helpers, and documentation for environment-driven local startup.
- Affected APIs: `fake_api.py` remains the source of truth and is consumed through wrappers without changing its public function behavior.
- Affected dependencies: no new framework is expected beyond the existing LiveKit Agents and OpenAI Realtime integration unless implementation discovers a missing LiveKit plugin already required by Phase 1.
