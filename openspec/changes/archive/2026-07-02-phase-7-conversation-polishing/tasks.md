## 1. Response Style Policy

- [x] 1.1 Update the agent instructions or response helpers to require short Ukrainian user-facing replies across all flows.
- [x] 1.2 Ensure user-facing replies contain no Markdown, JSON, tables, headings, bullets, numbered lists, raw tool names, or internal field names.
- [x] 1.3 Ensure concise replies remain grounded in tool results and current conversation state.

## 2. Enumeration Control

- [x] 2.1 Limit full-menu responses to a small first chunk when more than four items are available.
- [x] 2.2 Offer to continue or show a category after a chunked menu response.
- [x] 2.3 Allow category responses with four or fewer items to be spoken in one concise response.
- [x] 2.4 Chunk long cart summaries and continue only when the user asks for more.

## 3. Clarification Behavior

- [x] 3.1 Ask only for the missing checkout field when name, phone, or address is missing.
- [x] 3.2 Ask only for the missing item context when price or availability context is missing.
- [x] 3.3 Ask only for the order number when order status lookup lacks an order id.
- [x] 3.4 Avoid repeating already collected data unless confirming a final checkout summary.

## 4. Interruptions and Changed Decisions

- [x] 4.1 Handle user interruptions by prioritizing the newest user intent instead of continuing stale output.
- [x] 4.2 Preserve useful collected state when the user temporarily switches topics.
- [x] 4.3 Update cart or checkout state when the user changes their decision.
- [x] 4.4 Invalidate pending checkout confirmation when cart contents, name, phone, or address changes.
- [x] 4.5 Handle checkout cancellation without calling `create_order`.

## 5. Verification

- [x] 5.1 Add deterministic checks that representative menu, cart, checkout, and status replies are Ukrainian, short, and contain no Markdown or raw tool output.
- [x] 5.2 Add deterministic checks for full-menu chunking and continuation behavior.
- [x] 5.3 Add deterministic checks that clarification prompts ask only for missing information.
- [x] 5.4 Add deterministic checks for interruption routing from menu to cart, checkout to menu, and status to checkout.
- [x] 5.5 Add deterministic checks that changed cart or checkout data invalidates pending confirmation.
- [x] 5.6 Document manual voice checks for interruptions, changed decisions, cancellations, and concise replies.

## 6. Validation

- [x] 6.1 Run the local Phase 7 verification checks.
- [x] 6.2 Run `openspec validate --all --strict --no-interactive`.
