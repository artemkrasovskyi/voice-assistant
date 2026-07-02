## Why

Reviewers need to understand the project quickly and verify the voice agent without reading every source file. Phase 9 turns the README into a practical demo guide with setup, run commands, supported scenarios, architecture, and mock API limits.

## What Changes

- Document required environment variables and where to configure them.
- Document install and run commands.
- Add reviewer-oriented demo scenarios for menu, cart, checkout, order status, and error handling.
- List supported user commands/utterances in Ukrainian.
- Add a short architecture overview of LiveKit Agents, OpenAI Realtime, function tools, cart/checkout state, and `fake_api.py`.
- Document mock API limitations, including in-memory state, fixed menu/orders, no payment, and no real delivery backend.

## Capabilities

### New Capabilities

- `demo-readme`: Reviewer-facing documentation that explains setup, execution, demo scenarios, supported commands, architecture, and mock API limitations.

### Modified Capabilities

- None.

## Impact

- Affected files: primarily `README.md`; optionally `.env.example` if documented environment variables are missing or stale.
- Affected runtime: none.
- Dependencies: documentation must match the implemented commands, scripts, and environment variables.
