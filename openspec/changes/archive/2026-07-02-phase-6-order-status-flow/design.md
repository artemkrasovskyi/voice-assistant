## Context

Phase 2 exposes `get_order_status(order_id)` as a function-calling tool backed by `fake_api.py`. Phase 6 makes that tool usable in conversation: the agent must identify an order number, call the tool, and answer from the returned data only.

The fake API currently contains `ORD-101` with status label `Готується` and `ORD-102` with status label `Їде до вас`. Unknown ids return `{"success": False, "error": "Замовлення не знайдено"}`.

## Goals / Non-Goals

**Goals:**

- Recognize order ids in the `ORD-###` format from user input.
- Normalize simple variants such as lowercase letters or spaces around the hyphen when safe.
- Ask for the order id when a status request does not include one.
- Call `get_order_status(order_id)` for every status answer.
- Answer `ORD-101`, `ORD-102`, and not-found cases from tool results only.
- Keep Ukrainian voice responses short and without Markdown.

**Non-Goals:**

- No order lookup by phone, customer name, or address.
- No prediction of delivery time beyond values returned by the status tool.
- No new order statuses or changes to `fake_api.py`.
- No persistence beyond the existing fake API in-memory orders.

## Decisions

1. Use deterministic order-id extraction before tool call.

   Rationale: Order status lookup requires an id, and the accepted fake API ids use `ORD-###`. A small parser or prompt-constrained helper should identify that pattern and avoid calling the tool with unrelated text.

   Alternative considered: pass the user's whole utterance to the tool. That would fail lookups and make the behavior harder to verify.

2. Normalize only safe id variants.

   Rationale: Users may say or type `ord-101`, `ORD 101`, or `орд-101`. The implementation can normalize clear variants to `ORD-101`, but must not guess incomplete or ambiguous numbers.

   Alternative considered: accept arbitrary numbers as order ids. This can accidentally call the tool for non-order numbers.

3. Treat tool output as the only status source.

   Rationale: The model must not invent statuses. The response should use `status`, `items`, and `total` from `get_order_status` only.

   Alternative considered: hardcode known statuses in the prompt. That would duplicate fake API data and drift over time.

## Risks / Trade-offs

- Ambiguous speech transcription -> Mitigation: ask the user to repeat the order number instead of guessing.
- Unknown id resembles a valid order id -> Mitigation: call the tool and report the returned not-found error.
- User asks for status without id -> Mitigation: ask a short Ukrainian clarifying question.
- Fake API data changes -> Mitigation: tests should assert against tool output, not duplicated constants, except for current explicit Phase 6 fixture checks for `ORD-101` and `ORD-102`.
