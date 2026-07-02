## 1. Documentation Audit

- [x] 1.1 Verify required environment variables against `app/config.py`, `app/agent.py`, and `.env.example`.
- [x] 1.2 Verify install and run commands against `pyproject.toml` and the current agent entrypoint.
- [x] 1.3 Verify local verification script names and behavior against `scripts/`.

## 2. README Quick Start

- [x] 2.1 Rework the README so reviewer quick start appears before long phase history.
- [x] 2.2 Document required env vars: `LIVEKIT_URL`, `LIVEKIT_API_KEY`, `LIVEKIT_API_SECRET`, and `OPENAI_API_KEY`.
- [x] 2.3 Document `gpt-realtime-mini` and optional `OPENAI_REALTIME_MODEL` if supported.
- [x] 2.4 Document `.env.example` to `.env` setup.
- [x] 2.5 Document install command `pip install -e .`.
- [x] 2.6 Document local verification commands that do not require LiveKit/OpenAI credentials.
- [x] 2.7 Document voice agent run command `python -m app.agent dev`.

## 3. Demo Guide

- [x] 3.1 Add demo scenarios for full menu, category menus, item details, price, and availability.
- [x] 3.2 Add demo scenarios for cart add, quantities, multiple items, change, and removal.
- [x] 3.3 Add demo scenarios for checkout name, phone, address, final confirmation, and returned order result.
- [x] 3.4 Add demo scenarios for `ORD-101`, `ORD-102`, unknown order id, and malformed order id.
- [x] 3.5 Add demo scenarios for unknown category, unknown dish, unavailable item, empty phone/address, tool failure recovery if locally simulatable, and repeated menu request during active order.

## 4. Supported Commands and Architecture

- [x] 4.1 Add a supported Ukrainian commands section for menu, item details, cart, checkout, and order status.
- [x] 4.2 Add a short architecture section covering LiveKit worker, `AgentSession`, OpenAI Realtime `gpt-realtime-mini`, function tools, cart/checkout state, and `fake_api.py`.
- [x] 4.3 Add a mock API limitations section covering fixed menu, fixed seed orders, in-memory state, no payment, no real delivery backend, no auth, and no inventory reservation.

## 5. Verification

- [x] 5.1 Run documented local verification commands and update README if any command is stale.
- [x] 5.2 Check README for all required sections and supported command examples from the Phase 9 spec.
- [x] 5.3 Run `openspec validate --all --strict --no-interactive`.
