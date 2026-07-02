## Context

Phase 4 defines a session cart with available items and quantities. Phase 5 completes the order journey by collecting customer data, confirming a final checkout snapshot, calling `create_order`, and reporting the fake API result. The fake API requires `items`, `customer_name`, `phone`, and `address`, and returns `order_id`, `total`, and `estimated_minutes` on success.

The agent must continue speaking short Ukrainian voice responses without Markdown and must keep all order result values grounded in the `create_order` tool response.

## Goals / Non-Goals

**Goals:**

- Collect customer name, phone, and delivery address before checkout.
- Preserve collected checkout data in the active conversation state.
- Summarize cart contents, quantities, total, name, phone, and address before creation.
- Require explicit user confirmation of that summary.
- Call `create_order` exactly after confirmation with current cart ids/quantities and customer data.
- Return the created order id, total, and estimated time from the tool result.

**Non-Goals:**

- No payment processing.
- No phone/address normalization beyond preserving what the user provides.
- No delivery fee, tips, promo codes, or scheduling.
- No persistence beyond the existing fake API in-memory order store.

## Decisions

1. Treat checkout confirmation as a snapshot.

   Rationale: The user confirms a specific cart and customer data. If cart contents, name, phone, or address change after the summary, the confirmation is stale and the agent must summarize again.

   Alternative considered: allow confirmation to carry over after edits. That risks creating an order the user did not confirm.

2. Store customer data separately from cart lines.

   Rationale: Cart operations and checkout fields have different lifecycles. Keeping `customer_name`, `phone`, and `address` separate makes missing-field prompts and summary invalidation straightforward.

   Alternative considered: pass data directly from the model prompt to `create_order`. That is harder to verify and increases the chance of missing or stale fields.

3. Use fake API result as the only source for final order output.

   Rationale: `create_order` calculates total and generates order id. The agent must not calculate or invent the final response values after submission.

   Alternative considered: respond with local cart total before the tool returns. That can drift from fake API behavior.

4. Clear or lock submitted checkout state after successful order creation.

   Rationale: A confirmed successful order should not be submitted again on accidental follow-up confirmation. The implementation can either clear the cart or mark the checkout as submitted, as long as duplicate calls are prevented.

   Alternative considered: leave state unchanged. That makes double-submit errors likely in voice conversations.

## Risks / Trade-offs

- User confirms vaguely -> Mitigation: accept only clear affirmative confirmation after the summary; otherwise ask a short clarification.
- User changes data after summary -> Mitigation: invalidate confirmation and require a new summary.
- Tool failure after confirmation -> Mitigation: report the returned error and keep cart/customer data available for correction or retry.
- Duplicate order creation -> Mitigation: mark the confirmed snapshot as submitted after successful `create_order`.
