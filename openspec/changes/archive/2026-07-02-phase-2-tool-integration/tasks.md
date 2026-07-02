## 1. Tool Wrappers

- [x] 1.1 Add LiveKit-compatible wrappers for `get_menu`, `get_item_details`, `get_order_status`, and `create_order` while keeping `fake_api.py` as the source of truth.
- [x] 1.2 Ensure wrapper return values preserve fake API menu items, prices, availability, details, totals, order ids, statuses, and errors without invented fields.
- [x] 1.3 Define function-calling parameter metadata for all four tools, including optional `category`, required `item_id`, required `order_id`, and required create-order fields.

## 2. Agent Integration

- [x] 2.1 Register the fake API tools with the LiveKit `Agent`/`AgentSession` runtime used by `app.agent`.
- [x] 2.2 Update the Ukrainian system prompt so the agent uses tool results for menu, item detail, order creation, and order status answers.
- [x] 2.3 Add prompt rules requiring short voice-friendly Ukrainian responses without Markdown.
- [x] 2.4 Add prompt rules requiring item/quantity, customer name, phone, and delivery address collection before order creation.
- [x] 2.5 Add prompt rules requiring the agent to summarize the order and receive confirmation before calling `create_order`.

## 3. Verification

- [x] 3.1 Add or update a local verification script that checks all four wrappers without LiveKit/OpenAI credentials.
- [x] 3.2 Verify category menu lookup, item details, existing order status, successful order creation, unavailable item failure, and unknown order failure.
- [x] 3.3 Add a grounding check that fails if wrapper output diverges from values returned by `fake_api.py`.
- [x] 3.4 Document manual LiveKit voice checks for menu lookup, item details, order status, and confirmed order creation.

## 4. Validation

- [x] 4.1 Run the local wrapper verification script.
- [x] 4.2 Run `openspec validate --all --strict --no-interactive`.
