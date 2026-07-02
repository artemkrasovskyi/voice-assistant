# tz_py — Pizza Restaurant Voice Agent

A voice agent for a pizza restaurant, built on [LiveKit
Agents](https://docs.livekit.io/agents/) with the OpenAI Realtime API
(`gpt-realtime-mini`). The agent speaks Ukrainian and can browse the
menu, answer item questions, build a cart, collect checkout details,
create orders, and check order status — all backed by the mock
`fake_api.py` restaurant backend.

## Quick start

### 1. Prerequisites

- Python 3.10+ (`livekit-agents` requires it).
- A LiveKit server/project (for the voice demo only — not needed for local checks).
- An OpenAI API key with Realtime API access (for the voice demo only).

### 2. Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 3. Configure environment variables

```bash
cp .env.example .env
```

Fill in `.env`:

| Variable | Required for | Notes |
| --- | --- | --- |
| `LIVEKIT_URL` | voice demo | Your LiveKit server/project URL. |
| `LIVEKIT_API_KEY` | voice demo | LiveKit API key. |
| `LIVEKIT_API_SECRET` | voice demo | LiveKit API secret. |
| `OPENAI_API_KEY` | voice demo | OpenAI API key with Realtime access. |
| `OPENAI_REALTIME_MODEL` | optional | Realtime model name; defaults to `gpt-realtime-mini` if unset. |

The local verification scripts below need none of these. The voice
agent (`python -m app.agent dev`) needs all four required variables
and fails fast with a clear error if any are missing.

### 4. Run local verification (no credentials needed)

Each script is standalone and checks one layer of the agent without
LiveKit or OpenAI:

```bash
python scripts/verify_mock_tools.py         # fake_api.py + tool wrappers
python scripts/verify_menu_flow.py          # menu/category/item-detail data flow
python scripts/verify_cart_flow.py          # cart add/change/remove + guards
python scripts/verify_checkout_flow.py      # checkout confirmation + create_order
python scripts/verify_order_status_flow.py  # order-id recognition + status lookup
python scripts/verify_conversation_polish.py# menu chunking + minimal clarification
python scripts/verify_error_handling.py     # edge cases + tool exception handling
python scripts/verify_final_qa.py           # final QA gate: acceptance + tool-call timing
```

`verify_final_qa.py` is the final acceptance gate: it re-checks menu,
item-detail, and order-status grounding, and additionally proves *tool
call timing* with spies — e.g. that `create_order` is never called
while the cart is empty, required fields are missing, or the checkout
hasn't been freshly confirmed, and is called **exactly once** with the
confirmed items/name/phone/address on success; and that a malformed
order id never reaches `get_order_status`. The other scripts remain
useful individually for debugging a specific flow.

### 5. Run the voice agent

```bash
python -m app.agent dev
```

Then join the LiveKit room the worker is dispatched to — e.g. with the
[LiveKit Agents Playground](https://agents-playground.livekit.io/), or
any LiveKit client using your `LIVEKIT_URL`/API credentials to mint a
room token — and talk to it in Ukrainian.

## Demo scenarios

Suggested run-through for evaluating the agent by voice:

1. **Menu:** "покажи меню" (full menu, chunked to a few items with an
   offer to continue), then "покажи піцу" / "покажи напої" / "покажи
   десерти" (category menus).
2. **Item details:** "що входить у Маргариту?", then a price follow-up
   like "скільки коштує?" and an availability follow-up "є в
   наявності?" without repeating the name.
3. **Cart:** add "Маргарита" twice (quantity becomes 2, not two lines),
   add a second item (e.g. Coca-Cola), change the pizza's quantity,
   then remove the drink.
4. **Checkout:** give your name, phone, and delivery address; confirm
   the agent summarizes the cart/total/customer data and asks for
   confirmation before creating the order; check the spoken result
   matches the returned order id, total, and estimated time.
5. **Order status:** ask for `ORD-101` and `ORD-102` (both exist in
   `fake_api.py`), then an unknown id like `ORD-999`, then a malformed
   number like "ORD-9" (should ask you to repeat, not guess).
6. **Edge cases:** ask for a made-up category or dish, try to add the
   unavailable "Гавайська", leave phone/address blank/unclear, and ask
   for the menu again mid-checkout — the agent should recover
   gracefully each time without losing your cart or collected data.

## Voice smoke QA

Deterministic checks (`scripts/verify_*.py`, especially
`verify_final_qa.py`) cover business logic and tool-call timing
without needing LiveKit/OpenAI. They cannot prove the Realtime model
itself behaves correctly, so pair them with this manual smoke test
before considering the agent done:

1. Fill in `.env` with real `LIVEKIT_URL`/`LIVEKIT_API_KEY`/
   `LIVEKIT_API_SECRET`/`OPENAI_API_KEY`, then run `python -m app.agent
   dev` and join the dispatched room (see Quick start above).
2. Run through the menu, item-details, cart/checkout, and order-status
   scenarios from **Demo scenarios** above in a single conversation.
3. Confirm every response is short, natural Ukrainian speech with no
   Markdown, JSON, or raw tool/field names spoken aloud.
4. Confirm `create_order` only ever fires once, right after you
   explicitly confirm the final summary — never earlier, and never a
   second time if you repeat a confirmation phrase afterward.

If LiveKit/OpenAI credentials aren't available, note that explicitly
when reporting results — the deterministic scripts above are the only
coverage that ran.

## Supported Ukrainian commands

- **Menu:** "покажи меню", "покажи піцу", "покажи напої", "покажи десерти"
- **Item details/price/availability:** "що входить у Маргариту?", "скільки коштує Пепероні?", "чи є в наявності Гавайська?", or a bare follow-up "скільки коштує?" / "є в наявності?"
- **Cart:** "додай Маргариту", "додай дві Кока-коли", "зроби три Маргарити", "прибери Кока-колу"
- **Checkout:** provide your name, phone, and address when asked; "так, підтверджую" / "ні, зачекай" to confirm or reject the final summary
- **Order status:** "який статус замовлення ORD-101?", "перевір статус ORD 101" (spoken/spaced variants are normalized)

## Architecture

- A LiveKit **worker** (`app/agent.py`, `python -m app.agent dev`) runs
  an `AgentSession` per room, using `livekit.plugins.openai`'s
  `RealtimeModel` (`gpt-realtime-mini`) for speech-to-speech.
- **Function-calling tools** (`app/agent_tools.py`) wrap `fake_api.py`
  for menu, item-detail, item-name/order-id resolution, and order
  status — all grounded in `fake_api.py`, never invented.
- A per-session **cart** (`app/cart.py`, `app/cart_tools.py`) holds
  selected items, quantities, and customer info in memory for the
  active conversation, enforcing (in code, not just the prompt) that
  `create_order` only runs after the cart and customer data are
  complete and freshly summarized.
- `app/pagination.py` chunks long tool results (e.g. a 10-item menu)
  to at most 4 per turn; `app/tool_safety.py` catches unexpected tool
  exceptions and turns them into short recovery messages instead of
  crashing or losing state.
- The system prompt (in `app/agent.py`) governs conversational
  behavior: concise Ukrainian, no Markdown/JSON, asking only for
  missing information, handling interruptions/changed decisions, and
  never fabricating menu, price, availability, order, or status data.

## Mock API limitations

`fake_api.py` is an in-memory mock, not a production backend:

- Menu items, prices, availability, and the two seed orders
  (`ORD-101`, `ORD-102`) are fixed in `fake_api.py`.
- All state (orders created during a run) lives only in process
  memory and resets when the worker restarts.
- There is no real payment processing, delivery backend, persistence,
  authentication, or inventory reservation — this is a sandbox for
  demonstrating the voice agent's conversation and tool-calling
  behavior, not a real ordering system.

## Project layout

- `fake_api.py` — mock backend (menu, orders) used as the source of truth for tool data.
- `app/tools.py` — stable import path re-exporting the mock API functions for agent tool-calling.
- `app/menu_lookup.py` — deterministic item-name-to-id resolution grounded in `fake_api.py`.
- `app/order_lookup.py` — deterministic `ORD-###` order-id recognition/normalization.
- `app/pagination.py` — pure chunking helper used to cap long tool results per turn.
- `app/tool_safety.py` — exception boundary for tool bodies: catches unexpected errors, logs them, and returns a grounded recovery message.
- `app/agent_tools.py` — stateless LiveKit function-calling tools (menu, item details, order status, item-name/order-id resolution).
- `app/cart.py` — session-scoped cart state: items, quantities, customer info, and the summary/confirmation guard.
- `app/cart_tools.py` — LiveKit function-calling tools bound to one session's cart (add/change/remove/summarize/create order).
- `app/config.py` — loads `.env` via `python-dotenv` for runtime configuration.
- `app/agent.py` — LiveKit worker/agent entrypoint; builds a fresh `Cart` and registers all tools per session.
- `scripts/verify_*.py` — standalone scripts exercising each layer without LiveKit/OpenAI (see Quick start above).

`index.js` and `package.json` are leftover Node placeholders from
before this project became Python-first; they are not part of the
Python runtime and can be ignored (or removed later).

## Phase history

- **Phase 0** — repository/environment baseline and a standalone mock-tool check.
- **Phase 1** — minimal LiveKit worker speaking via OpenAI Realtime, no tools yet.
- **Phase 2** — wired `fake_api.py` into function-calling tools (menu, item details, order status, order creation) with a grounded, confirm-before-creating system prompt.
- **Phase 3** — hardened menu/category/item-detail conversation flow, including price/availability follow-ups about the last discussed item.
- **Phase 4** — added a session-scoped cart (add/change/remove, availability guard, quantity handling) between browsing and order creation.
- **Phase 5** — completed the checkout handoff: collect customer data, summarize, confirm, create the order, report the grounded result, and prevent duplicate submission.
- **Phase 6** — hardened order-status lookup: `ORD-###` recognition/normalization and grounded status/"not found" answers.
- **Phase 7** — cross-flow conversation polish: menu chunking, asking only for missing info, and interruption/changed-decision handling.
- **Phase 8** — resilience layer: tool exception handling, blank-field rejection, and state preservation across edge cases.
- **Phase 9** — this README rewrite into a reviewer-facing quick start, demo guide, architecture overview, and mock API limitations.
- **Phase 10** — final QA gate: `scripts/verify_final_qa.py` proves acceptance behavior and tool-call timing (e.g. `create_order` never fires early and exactly once when confirmed), plus this manual voice smoke checklist.
