## Context

The project currently has a Phase 1 LiveKit worker in `app/agent.py` that starts an `AgentSession` with the OpenAI Realtime model `gpt-realtime-mini`. The mock restaurant backend lives in `fake_api.py`, and `app/tools.py` already provides a stable import path for its functions. Phase 2 must connect those functions to the voice agent through function calling while preserving `fake_api.py` as the source of truth.

The agent speaks Ukrainian, answers briefly for voice, and must not invent menu items, prices, availability, totals, or order statuses. `create_order` has a stricter conversational rule than the raw fake API: before calling it, the agent must collect items and quantities, customer name, phone, delivery address, then summarize and ask for confirmation.

## Goals / Non-Goals

**Goals:**

- Expose `get_menu`, `get_item_details`, `get_order_status`, and `create_order` as LiveKit/OpenAI function-calling tools.
- Define explicit tool parameter schemas so the realtime model knows required and optional arguments.
- Keep all returned menu, item, order, total, availability, and status data grounded in `fake_api.py`.
- Update the system prompt for a Ukrainian pizza restaurant assistant with the required order-confirmation behavior.
- Add lightweight local verification for wrappers and grounding behavior that does not require LiveKit or OpenAI credentials.

**Non-Goals:**

- No persistence beyond the existing in-memory `fake_api.py` store.
- No changes to menu contents, prices, availability, order IDs, totals, or status labels in `fake_api.py`.
- No web server, database, frontend, or additional restaurant backend.
- No full end-to-end Realtime/LiveKit automated test unless credentials and a running LiveKit environment are explicitly provided.

## Decisions

1. Use thin async-compatible tool wrappers around `app.tools`.

   Rationale: LiveKit tool callbacks may be registered as functions, while `fake_api.py` remains synchronous and in-memory. Thin wrappers keep the business behavior in one place and only adapt function names, docstrings, parameters, and result shape for the agent.

   Alternative considered: move business logic into the agent module. This would duplicate source-of-truth behavior and increase the chance that menu or total calculations diverge from `fake_api.py`.

2. Keep tool schemas explicit and narrow.

   Rationale: The model should receive only the parameters the fake API supports:
   - `get_menu`: optional `category` string, accepting canonical categories or user-language category labels that `fake_api.py` already normalizes.
   - `get_item_details`: required `item_id` string.
   - `get_order_status`: required `order_id` string.
   - `create_order`: required `items` array of `{id, quantity}`, `customer_name`, `phone`, and `address`.

   Alternative considered: accept free-form item names for `create_order`. This would require fuzzy matching and could cause invented or mismatched items, so Phase 2 should require item IDs from menu/tool results before order creation.

3. Put conversation policy in the agent instructions, not in `fake_api.py`.

   Rationale: `fake_api.py` should stay a simple mock API. The agent prompt should enforce Ukrainian voice style, tool-grounded answers, order data collection, summary, confirmation, and the rule that `create_order` is never called before confirmation.

   Alternative considered: add validation state to `create_order`. The fake API does not know whether the user confirmed; that state belongs to the agent conversation.

4. Verify grounding with direct wrapper checks.

   Rationale: A deterministic script can call wrappers and assert that menu/details/status/order outputs match `fake_api.py` behavior without external credentials. Manual LiveKit verification can then focus on realtime voice flow and tool invocation.

   Alternative considered: rely only on manual voice testing. That would leave basic tool mapping and schemas unprotected.

## Risks / Trade-offs

- Model calls `create_order` too early -> Mitigate with explicit instructions, tool descriptions that mark confirmation as required, and manual verification scenarios.
- User gives item names instead of IDs -> Mitigate by requiring the agent to call menu/details first and use returned IDs internally before order creation.
- Tool schema format differs by installed LiveKit Agents version -> Mitigate by following the version's official function-tool API during implementation and keeping wrapper behavior independent from schema registration syntax.
- In-memory orders reset on process restart -> Accepted for this sandbox phase; no persistence is in scope.
