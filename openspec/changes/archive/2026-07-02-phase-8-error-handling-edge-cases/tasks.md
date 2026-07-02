## 1. Input Validation

- [x] 1.1 Add handling for unknown menu categories that returns a short Ukrainian recovery prompt and known category options.
- [x] 1.2 Add handling for unresolved dish names in detail and add-to-cart flows without inventing item data.
- [x] 1.3 Treat blank or whitespace-only phone values as missing checkout data.
- [x] 1.4 Treat blank or whitespace-only address values as missing checkout data.
- [x] 1.5 Reject malformed order ids before calling the order status tool.

## 2. Fake API Failure Handling

- [x] 2.1 Handle item details `success: False` responses by reporting the returned error only.
- [x] 2.2 Handle order status `success: False` responses by reporting the returned error only.
- [x] 2.3 Handle create order `success: False` responses without claiming the order was created.
- [x] 2.4 Ensure unavailable items are rejected before entering the cart and before create-order submission.

## 3. Tool Exception Boundary

- [x] 3.1 Wrap menu, item detail, order status, and create order tool calls with exception handling at the agent/tool boundary.
- [x] 3.2 Return short Ukrainian recovery messages for tool exceptions without exposing stack traces, exception names, JSON, or tool internals.
- [x] 3.3 Preserve cart and checkout state after recoverable tool exceptions.
- [x] 3.4 Log tool exceptions for local developer debugging if a logging pattern already exists.

## 4. Active Order State Preservation

- [x] 4.1 Support repeated menu requests after the cart has items without clearing cart state.
- [x] 4.2 Support repeated menu requests during checkout without clearing collected name, phone, or address.
- [x] 4.3 After answering a menu request during an active order, resume by asking only for the next missing order or checkout information.

## 5. Verification

- [x] 5.1 Add deterministic checks for unknown category handling and state preservation.
- [x] 5.2 Add deterministic checks for unknown dish details and unknown dish add-to-cart handling.
- [x] 5.3 Add deterministic checks that unavailable "Гавайська" is not added and does not reach create-order submission.
- [x] 5.4 Add deterministic checks for empty phone and empty address blocking checkout.
- [x] 5.5 Add deterministic checks for malformed order id and unknown valid order id handling.
- [x] 5.6 Add deterministic checks for simulated menu, status, and create-order tool exceptions.
- [x] 5.7 Add deterministic checks for repeated menu requests after cart start and during checkout.
- [x] 5.8 Document manual voice checks for all Phase 8 edge cases.

## 6. Validation

- [x] 6.1 Run the local Phase 8 verification checks.
- [x] 6.2 Run `openspec validate --all --strict --no-interactive`.
