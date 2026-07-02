# tz_py — Pizza Restaurant Voice Agent

A voice agent for a pizza restaurant, built on LiveKit Agents with the
OpenAI Realtime API (`gpt-realtime-mini`). The agent's tools (menu lookup,
item details, order creation, order status) are backed by the mock API in
`fake_api.py`.

## Phase 0 scope

Phase 0 establishes the local project baseline: repository structure,
Python environment, declared dependencies, environment variable
documentation, and a standalone check that the mock tools work.

`index.js` and `package.json` are leftover Node placeholders from before
this project became Python-first; they are not part of the Python
runtime and can be ignored (or removed later).

## Phase 1 scope

Phase 1 adds the first runnable voice-agent path: a LiveKit worker that
joins a room and responds by voice via the OpenAI Realtime API
(`gpt-realtime-mini`), using a basic system prompt. **No tools are
registered yet** — menu/order tool calling from `fake_api.py` is added
in a later phase. This phase only verifies voice connectivity, not
business logic.

## Phase 2 scope

Phase 2 wires the mock API into the voice agent as function-calling
tools: menu lookup, item details, order status, and order creation.
The agent's Ukrainian system prompt requires it to answer only from
tool results, collect item/quantity, name, phone, and address before
ordering, and summarize the order for confirmation before calling
`create_order`.

## Phase 3 scope

Phase 3 hardens the menu and item-details conversation flow: reliable
handling of full-menu and category requests ("покажи меню", "покажи
піцу/напої/десерти"), resolving spoken item names to menu item ids
before looking up details, and answering price/availability follow-ups
("скільки коштує?", "є в наявності?") about the last discussed item.
The agent asks a short Ukrainian clarification whenever a category or
item can't be resolved instead of inventing data.

## Phase 4 scope

Phase 4 adds a session-scoped shopping cart between menu browsing and
order creation. Users can add available items (with quantities),
change or remove cart lines, and repeated adds increase quantity
instead of duplicating lines. Unavailable items (e.g. "Гавайська") are
rejected before entering the cart. Order creation is blocked in code —
not just by prompt — until the cart is non-empty, customer name,
phone, and delivery address are all recorded, and the agent has
summarized the *current* cart (any change after summarizing requires a
fresh summary and confirmation before `create_order` can succeed).

## Phase 5 scope

Phase 5 completes the checkout handoff on top of the Phase 4 cart:
collecting customer name/phone/address, summarizing the cart and
customer data, requiring a clear confirmation of that exact summary
before calling `create_order`, and reporting the grounded result. A
rejected or corrected summary does not create an order; the cart is
cleared only after success, so a repeated "yes" afterward can't submit
a second order (the tool reports the cart is empty instead), and a
failure keeps the cart and customer data available to retry.

## Phase 6 scope

Phase 6 hardens the order-status conversation flow: recognizing order
numbers in `ORD-###` form and normalizing safe variants (lowercase
`ord-101`, spaced `ORD 101`, or embedded in a sentence). Incomplete or
ambiguous numbers are not guessed — the agent asks the user to repeat
them instead of calling the status tool. All status answers (including
"not found") come only from `get_order_status` results.

## Phase 7 scope

Phase 7 adds cross-flow conversation polish on top of the earlier
phases: the menu tool now returns at most 4 items per call (with a
`has_more`/`next_offset` flag) so long menus are chunked instead of
read out in full; clarifications ask only for the field that's
actually missing, never repeating already-known data; and the system
prompt adds explicit rules for handling interruptions (respond to the
newest intent, keep collected state), changed decisions (update
cart/customer data and require a fresh confirmation), and cancellation
(never call `create_order`). No `fake_api.py` or guard-logic changes.

## Phase 8 scope

Phase 8 adds a resilience layer for invalid input and tool failures.
`app/tool_safety.py` wraps the menu, item-detail, order-status, and
create-order tool bodies so an unexpected exception is logged locally
and turned into a short grounded Ukrainian recovery message instead of
crashing the tool call or exposing internals — cart/checkout state is
never lost. `Cart.set_customer_info` now rejects blank/whitespace-only
phone or address values instead of storing them as valid. Malformed
order ids, unknown categories/dishes, and unavailable items already
failed safely from earlier phases; this phase adds explicit coverage
and prompt guidance so menu/status lookups during an active order
never disturb the cart or already-collected checkout data.

## Project layout

- `fake_api.py` — mock backend (menu, orders) used as the source of truth for tool data.
- `app/tools.py` — stable import path re-exporting the mock API functions for agent tool-calling.
- `app/menu_lookup.py` — deterministic item-name-to-id resolution grounded in `fake_api.py` (Phase 3).
- `app/order_lookup.py` — deterministic `ORD-###` order-id recognition/normalization (Phase 6).
- `app/pagination.py` — pure chunking helper used to cap long tool results per turn (Phase 7).
- `app/tool_safety.py` — exception boundary for tool bodies: catches unexpected errors, logs them, and returns a grounded recovery message (Phase 8).
- `app/agent_tools.py` — stateless LiveKit function-calling tools (menu, item details, order status, item-name/order-id resolution).
- `app/cart.py` — session-scoped cart state: items, quantities, customer info, and the summary/confirmation guard (Phase 4/5), with blank-field rejection (Phase 8).
- `app/cart_tools.py` — LiveKit function-calling tools bound to one session's cart (add/change/remove/summarize/create order).
- `app/config.py` — loads `.env` via `python-dotenv` for runtime configuration.
- `app/agent.py` — LiveKit worker/agent entrypoint; builds a fresh `Cart` and registers all tools per session.
- `scripts/verify_mock_tools.py` — standalone script that exercises the mock tools and their tool wrappers without LiveKit/OpenAI.
- `scripts/verify_menu_flow.py` — standalone script that exercises the Phase 3 menu/item-detail data flow (categories, name resolution, price/availability) without LiveKit/OpenAI.
- `scripts/verify_cart_flow.py` — standalone script that exercises the Phase 4 cart operations and order-creation guards without LiveKit/OpenAI.
- `scripts/verify_checkout_flow.py` — standalone script that exercises the Phase 5 checkout handoff (confirmation, grounded result, no duplicate order) without LiveKit/OpenAI.
- `scripts/verify_order_status_flow.py` — standalone script that exercises the Phase 6 order-id recognition and status grounding without LiveKit/OpenAI.
- `scripts/verify_conversation_polish.py` — standalone script that exercises the Phase 7 menu pagination, minimal-clarification, and prompt-policy checks without LiveKit/OpenAI.
- `scripts/verify_error_handling.py` — standalone script that exercises the Phase 8 edge cases: unknown category/dish, unavailable items, blank fields, malformed ids, tool exceptions, and state preservation, without LiveKit/OpenAI.

## Local setup

Requires Python 3.10+ (`livekit-agents` needs it).

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -e .
   ```

3. Configure environment variables:

   ```bash
   cp .env.example .env
   # then fill in LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET, OPENAI_API_KEY
   ```

## Verify the mock tools

Run the standalone check (no LiveKit/OpenAI credentials required):

```bash
python scripts/verify_mock_tools.py
```

This calls the mock API functions from `fake_api.py` directly and
through the `app/agent_tools.py` wrappers (menu, item details, order
status, order creation, including failure cases), and asserts the
wrapper output matches `fake_api.py` exactly.

Then run the Phase 3 menu-flow check:

```bash
python scripts/verify_menu_flow.py
```

This verifies the full menu, each category (including Ukrainian
aliases), item-name resolution ("Маргарита" -> `pz1`, unknown names
fail to resolve), and that price/availability data needed for
follow-up answers (e.g. the unavailable "Гавайська") is grounded in
`fake_api.py`.

Then run the Phase 4 cart-flow check:

```bash
python scripts/verify_cart_flow.py
```

This verifies cart add/change/remove behavior (default and explicit
quantities, repeated adds increasing quantity, multiple items,
removing one item without affecting others), that unavailable items
are rejected and never stored, and that `create_order` is blocked
until the cart and customer data are complete and freshly summarized
(and that changing the cart after a summary requires a new one).

Then run the Phase 5 checkout-flow check:

```bash
python scripts/verify_checkout_flow.py
```

This verifies the full checkout handoff: empty cart and missing
name/phone/address block checkout individually, a cart or customer
data change after summarizing invalidates the pending confirmation, a
confirmed checkout calls `create_order` with exactly the current cart
items/quantities and customer data and reports the returned
`order_id`/`total`/`estimated_minutes`, and a repeated confirmation
after success does not create a duplicate order.

Then run the Phase 6 order-status-flow check:

```bash
python scripts/verify_order_status_flow.py
```

This verifies order-id normalization (`ORD-101`, `ord-101`, `ORD 101`,
and ids embedded in a sentence all normalize to `ORD-101`; incomplete
or non-matching numbers return no id), that both fixture orders
(`ORD-101`/`ORD-102`) report their real status/items/total, and that
`ORD-999` reports the returned error without inventing a status.

Then run the Phase 7 conversation-polish check:

```bash
python scripts/verify_conversation_polish.py
```

This verifies the `paginate()` chunking helper, that the menu tool
never returns more than 4 items per call and reports `has_more`/
`next_offset` correctly, that a small category fits on one page, that
`Cart.missing_requirements()` reports only the field that's actually
missing (not fields already known), and that the system prompt
documents the required style/no-repeat/interruption/cancellation
rules.

Then run the Phase 8 error-handling check:

```bash
python scripts/verify_error_handling.py
```

This verifies: an unknown category returns nothing and leaves the cart
and checkout data untouched; an unresolved dish name fails both detail
lookup and add-to-cart cleanly; the unavailable "Гавайська" never
enters the cart; whitespace-only phone/address are rejected (not
stored) and keep `create_order` blocked; malformed order ids never
normalize; a well-formed but unknown order id reports the tool's error
without inventing a status; simulated exceptions in the menu, order
status, and create-order tools are caught and turned into short
grounded errors (cart/checkout data survives a create-order exception
for retry); and menu lookups made mid-checkout don't disturb the cart
or already-collected customer data.

## Run the voice agent (Phase 8)

Requires real `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET`, and
`OPENAI_API_KEY` values in `.env` (see `.env.example`). Missing
credentials fail fast with a clear error instead of starting silently.

Start the worker in dev mode:

```bash
python -m app.agent dev
```

To manually verify the voice dialogue and tool calling:

1. Start the worker as above and leave it running.
2. Join the LiveKit room the worker is dispatched to (e.g. with the
   [LiveKit Agents Playground](https://agents-playground.livekit.io/) or
   any LiveKit client, using your `LIVEKIT_URL`/API credentials to mint a
   room token).
3. **Menu lookup:** say "покажи меню" for the full menu, then "покажи
   піцу", "покажи напої", "покажи десерти" for each category. Confirm
   items/prices match `fake_api.py` and the answer has no ids, JSON, or
   Markdown. Ask for a made-up category and confirm it asks a short
   clarification instead of inventing items.
4. **Item composition:** ask "що входить у Маргариту?". Confirm the
   agent resolves the name to `pz1` and answers with its description.
   Ask about a made-up dish name and confirm it asks a clarification.
5. **Price/availability follow-up:** after asking about "Маргарита",
   ask the short follow-up "скільки коштує?" and then "є в наявності?"
   without repeating the name — confirm it answers about "Маргарита"
   using its price (189) and availability. Then ask about "Гавайська"
   and confirm the agent says it's currently unavailable.
6. **Order status:** ask for the status of `ORD-101` or `ORD-102`.
   Confirm the agent answers with the returned status, items, and total.
   Then ask about a made-up order id and confirm it reports "not found"
   without inventing a status. Ask for status with no order number and
   confirm it asks for one. Try spoken variants like "ord 101" or
   "ORD сто один" and confirm it either normalizes correctly or, for
   the unclear one, asks you to repeat the number instead of guessing.
7. **Cart — add/change/remove:** add "Маргарита", then add it again and
   confirm the agent says quantity 2, not two separate lines. Add a
   second item (e.g. a Coca-Cola). Ask to change the pizza quantity,
   then remove the drink, and confirm the other item is unaffected.
8. **Cart — unavailable item:** try to add "Гавайська" and confirm the
   agent says it's unavailable and does not add it to the cart.
9. **Order creation from cart:** with items in the cart, try to order
   before giving your name/phone/address — confirm the agent asks for
   whatever is missing instead of creating the order. Once all data is
   given, confirm the agent summarizes the cart and totals *before*
   asking for confirmation, and only creates the order after you
   confirm. Then, as a stricter check, ask it to add one more item
   right after it summarizes but before you confirm — confirm it
   re-summarizes and asks again rather than creating the stale order.
10. **Checkout confirmation and result:** when the agent gives the
    final summary, say something that rejects it (e.g. "ні, зачекай")
    and confirm it does not create an order and asks what to change.
    Then confirm normally and check the spoken response uses exactly
    the returned order id, total, and estimated time. Say a follow-up
    "так, підтверджую" again afterward and confirm it does *not* create
    a second order (the cart is now empty, so it should ask what to
    add instead).
11. **Chunked full menu:** ask "покажи меню" and confirm it names only
    a handful of items (not all 10) and offers to continue or narrow to
    a category, instead of reading everything at once.
12. **Minimal clarification:** give your name and phone, then ask to
    checkout — confirm it asks only for the delivery address, not your
    name or phone again.
13. **Interruption:** while the agent is listing the menu or asking for
    checkout info, interrupt with an unrelated request (e.g. "додай
    Пепероні в кошик" or "яка ціна на Тірамісу?") and confirm it drops
    the current listing/prompt and handles the new request, without
    losing any cart/customer data already collected.
14. **Changed decision / cancellation:** after confirming a checkout
    summary is being asked for, change your mind about an item or say
    you don't want to order anymore — confirm the agent updates the
    cart/asks for a fresh confirmation, or acknowledges the
    cancellation, and never calls the create-order tool for the
    abandoned order.
15. **Unknown category/dish and unavailable item:** ask for a
    made-up category or dish and confirm it asks a short clarification
    without inventing anything, and that your existing cart/checkout
    data (if any) is unaffected. Try to add "Гавайська" and confirm
    it's rejected as unavailable and never appears in the cart.
16. **Blank checkout field:** when asked for phone or address, respond
    with silence/mumbling that transcribes as empty or unclear — confirm
    the agent asks for that field again instead of proceeding with a
    blank value.
17. **Malformed order number:** ask for order status with a clearly
    incomplete or garbled number (e.g. "ORD-9") and confirm it asks you
    to repeat the number instead of guessing or calling the status tool.
18. **Menu during checkout resumes cleanly:** partway through giving
    your name/phone/address, ask to hear the menu again — confirm it
    answers the menu question, then resumes by asking only for
    whatever checkout info is still missing (not repeating what's
    already known).
