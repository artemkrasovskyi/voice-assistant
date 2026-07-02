## Context

Earlier phases establish the LiveKit agent, fake API tools, and stable menu/item detail flows. Phase 4 adds a cart that exists during a single voice conversation before `create_order` is called. The fake API does not expose a cart API, so this state belongs to the agent/session layer.

The cart must use fake API item ids, names, prices, and availability. `fake_api.create_order` already rejects unavailable items, but the agent should prevent unavailable items from entering the cart earlier so the conversation stays natural and predictable.

## Goals / Non-Goals

**Goals:**

- Keep selected items in session-level cart state.
- Support item quantities and multiple different items.
- Let the user change quantity or remove a cart item.
- Validate item availability before adding to cart.
- Block order creation unless the cart has at least one available item and required customer fields are present.
- Summarize the current cart with grounded names, quantities, prices, and total.

**Non-Goals:**

- No persistence across worker restarts or separate conversations.
- No changes to `fake_api.py` menu, order storage, totals, or availability behavior.
- No payment, delivery fee, promo, or inventory reservation logic.
- No final order submission beyond the existing Phase 2 `create_order` flow.

## Decisions

1. Store cart state per agent/session, not globally.

   Rationale: A cart is conversation-specific. Global state could leak items between rooms or users. A per-session structure keeps the cart scoped to the active order conversation.

   Alternative considered: store cart in `fake_api.py`. That would add backend behavior not needed for this sandbox phase.

2. Use item ids as cart keys and store display data from fake API results.

   Rationale: `create_order` expects item ids, while voice responses need names and prices. Storing id, name, unit price, availability, and quantity avoids re-resolving every summary while keeping values grounded in fake API data.

   Alternative considered: store only item names. This would make order creation and duplicate handling unreliable.

3. Treat repeated adds as quantity updates.

   Rationale: If a user adds "ще одну Маргариту", the expected cart behavior is to increase the existing `pz1` quantity instead of creating duplicate lines.

   Alternative considered: keep duplicate lines. This complicates change/remove commands and makes summaries harder to understand by voice.

4. Validate before `create_order`.

   Rationale: Phase 2 already requires required fields and confirmation before order creation. Phase 4 adds a cart preflight: cart is non-empty, all quantities are positive integers, all items are available, and name/phone/address are known.

   Alternative considered: call `create_order` and surface API errors. That is useful as a final guard but too late for a stable voice flow.

## Risks / Trade-offs

- Ambiguous remove/change request -> Mitigation: ask which item the user wants to change instead of guessing.
- Quantity transcription errors -> Mitigation: support positive integers only and ask clarification for zero, negative, or unclear quantities.
- Availability changes between add and create -> Mitigation: revalidate cart items before calling `create_order`; fake API remains the final guard.
- Session state API varies by LiveKit version -> Mitigation: implement the cart in local Python helper objects and attach it to the active agent/session context using the installed version's supported pattern.
