## 1. Prerequisites

- [x] 1.1 Confirm Phase 2 `create_order` tool integration is implemented before applying checkout behavior.
- [x] 1.2 Confirm Phase 4 cart state is implemented and exposes current cart item ids, quantities, names, prices, and total.

## 2. Checkout Data State

- [x] 2.1 Add checkout state fields for customer name, phone, and delivery address in the active conversation.
- [x] 2.2 Implement Ukrainian prompts for missing customer name, phone, and delivery address.
- [x] 2.3 Store user-provided checkout fields without calling `create_order`.
- [x] 2.4 Block checkout when the cart is empty and ask what the user wants to add.

## 3. Confirmation Flow

- [x] 3.1 Build a checkout summary from current cart items, quantities, cart total, customer name, phone, and delivery address.
- [x] 3.2 Ask for explicit confirmation after presenting the checkout summary.
- [x] 3.3 Prevent `create_order` while confirmation is missing, unclear, rejected, or corrected.
- [x] 3.4 Invalidate any pending confirmation when cart contents, customer name, phone, or address changes.

## 4. Create Order Call

- [x] 4.1 Call `create_order` only after the latest checkout summary is clearly confirmed.
- [x] 4.2 Pass `items` as current cart item ids and quantities only.
- [x] 4.3 Pass `customer_name`, `phone`, and `address` exactly from confirmed checkout data.
- [x] 4.4 Prevent duplicate `create_order` calls for the same successfully submitted checkout.

## 5. Result Handling

- [x] 5.1 On success, respond with returned `order_id`, `total`, and `estimated_minutes`.
- [x] 5.2 Ensure final success responses are short Ukrainian voice responses without Markdown.
- [x] 5.3 On `success: False`, report the returned error without claiming the order was created.
- [x] 5.4 Keep cart and checkout data available after create-order failure for correction or retry.

## 6. Verification

- [x] 6.1 Add deterministic local checks for missing name, missing phone, missing address, and empty cart blocking `create_order`.
- [x] 6.2 Add deterministic local checks that summary confirmation is required before `create_order`.
- [x] 6.3 Add deterministic local checks that changed cart or customer data invalidates confirmation.
- [x] 6.4 Add deterministic local checks that successful checkout calls `create_order` with expected arguments and reports returned `order_id`, `total`, and `estimated_minutes`.
- [x] 6.5 Add deterministic local checks that duplicate confirmation after success does not call `create_order` again.
- [x] 6.6 Document manual voice checks for the full checkout flow.

## 7. Validation

- [x] 7.1 Run the local Phase 5 verification checks.
- [x] 7.2 Run `openspec validate --all --strict --no-interactive`.
