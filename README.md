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

## Project layout

- `fake_api.py` — mock backend (menu, orders) used as the source of truth for tool data.
- `app/tools.py` — stable import path re-exporting the mock API functions for agent tool-calling.
- `app/config.py` — loads `.env` via `python-dotenv` for runtime configuration.
- `app/agent.py` — minimal LiveKit worker/agent entrypoint (Phase 1), no tools registered.
- `scripts/verify_mock_tools.py` — standalone script that exercises the mock tools without LiveKit/OpenAI.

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

This calls a menu function and an order function from `fake_api.py` via
`app/tools.py` and prints their results.

## Run the minimal voice agent (Phase 1)

Requires real `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET`, and
`OPENAI_API_KEY` values in `.env` (see `.env.example`). Missing
credentials fail fast with a clear error instead of starting silently.

Start the worker in dev mode:

```bash
python -m app.agent dev
```

To manually verify the voice dialogue:

1. Start the worker as above and leave it running.
2. Join the LiveKit room the worker is dispatched to (e.g. with the
   [LiveKit Agents Playground](https://agents-playground.livekit.io/) or
   any LiveKit client, using your `LIVEKIT_URL`/API credentials to mint a
   room token).
3. Speak a simple greeting or question. The agent should respond by
   voice through the OpenAI Realtime model.
4. Confirm the exchange works with no tool/function calls — Phase 1
   intentionally has no tools registered.
