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

## Project layout

- `fake_api.py` — mock backend (menu, orders) used as the source of truth for tool data.
- `app/tools.py` — stable import path re-exporting the mock API functions for agent tool-calling.
- `app/menu_lookup.py` — deterministic item-name-to-id resolution grounded in `fake_api.py` (Phase 3).
- `app/agent_tools.py` — LiveKit function-calling tool wrappers around `app/tools.py` and `app/menu_lookup.py`.
- `app/config.py` — loads `.env` via `python-dotenv` for runtime configuration.
- `app/agent.py` — LiveKit worker/agent entrypoint with tool calling registered.
- `scripts/verify_mock_tools.py` — standalone script that exercises the mock tools and their tool wrappers without LiveKit/OpenAI.
- `scripts/verify_menu_flow.py` — standalone script that exercises the Phase 3 menu/item-detail data flow (categories, name resolution, price/availability) without LiveKit/OpenAI.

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

## Run the voice agent (Phase 3)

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
   without inventing a status.
7. **Order creation:** order one or more items, providing name, phone,
   and delivery address when asked. Confirm the agent summarizes the
   order and asks for confirmation *before* calling the create-order
   tool, and only creates the order after you confirm.
