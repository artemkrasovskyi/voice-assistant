# tz_py — Pizza Restaurant Voice Agent

A voice agent for a pizza restaurant, built on LiveKit Agents with the
OpenAI Realtime API (`gpt-realtime-mini`). The agent's tools (menu lookup,
item details, order creation, order status) are backed by the mock API in
`fake_api.py`.

## Phase 0 scope

This phase only establishes the local project baseline: repository
structure, Python environment, declared dependencies, environment
variable documentation, and a standalone check that the mock tools work.
**It does not run a LiveKit agent or call OpenAI.** That is implemented
in a later phase.

`index.js` and `package.json` are leftover Node placeholders from before
this project became Python-first; they are not part of the Python
runtime and can be ignored (or removed later).

## Project layout

- `fake_api.py` — mock backend (menu, orders) used as the source of truth for tool data.
- `app/tools.py` — stable import path re-exporting the mock API functions for agent tool-calling.
- `app/config.py` — loads `.env` via `python-dotenv` for runtime configuration.
- `scripts/verify_mock_tools.py` — standalone script that exercises the mock tools without LiveKit/OpenAI.

## Local setup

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
