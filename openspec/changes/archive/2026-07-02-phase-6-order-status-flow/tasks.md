## 1. Prerequisites

- [x] 1.1 Confirm Phase 2 `get_order_status` tool integration is implemented before applying status flow behavior.
- [x] 1.2 Identify the agent prompt or helper code that routes order status requests.

## 2. Order Id Recognition

- [x] 2.1 Implement deterministic extraction for order ids in `ORD-###` format.
- [x] 2.2 Normalize safe variants such as lowercase `ord-101` and spaced `ORD 101` to `ORD-101`.
- [x] 2.3 Ask a short Ukrainian clarification when a status request has no order id.
- [x] 2.4 Ask the user to repeat incomplete or ambiguous order numbers instead of guessing.

## 3. Status Tool Flow

- [x] 3.1 Call `get_order_status(order_id)` whenever a valid order id is recognized.
- [x] 3.2 Ensure the tool receives the normalized order id.
- [x] 3.3 Format successful status answers from returned `status`, `items`, and `total` only.
- [x] 3.4 Format missing-order answers from the returned fake API error only.

## 4. Voice Response Rules

- [x] 4.1 Keep order status answers short, Ukrainian, and natural for voice.
- [x] 4.2 Ensure order status answers contain no Markdown, JSON, or internal tool data.
- [x] 4.3 Ensure the agent does not invent statuses, totals, items, delivery progress, or estimated time.

## 5. Verification

- [x] 5.1 Add deterministic local checks that `ORD-101` returns `Готується`, its returned items, and total `327`.
- [x] 5.2 Add deterministic local checks that `ORD-102` returns `Їде до вас`, its returned items, and total `378`.
- [x] 5.3 Add deterministic local checks that `ord-101` and `ORD 101` call the tool as `ORD-101`.
- [x] 5.4 Add deterministic local checks that missing or ambiguous order ids do not call the tool.
- [x] 5.5 Add deterministic local checks that `ORD-999` reports the returned not-found error and no invented status.
- [x] 5.6 Document manual voice checks for known order, unknown order, missing id, and normalized id variants.

## 6. Validation

- [x] 6.1 Run the local Phase 6 verification checks.
- [x] 6.2 Run `openspec validate --all --strict --no-interactive`.
