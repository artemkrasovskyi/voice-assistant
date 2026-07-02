# AGENTS.md

Guidance for AI coding agents working in this repository.

## Project Overview

This is an early-stage sandbox project.

- `index.js` is a placeholder Node entry point.
- `fake_api.py` is a standalone in-memory mock API for a pizza-ordering assistant.
- `package.json` has no real build, lint, or test workflow yet.
- OpenSpec is installed for spec-driven development.

## OpenSpec Workflow

Use OpenSpec for non-trivial changes.

- Explore unclear work with `/opsx:explore`.
- Propose planned work with `/opsx:propose "short description"`.
- Keep change artifacts under `openspec/changes/`.
- Validate specs before and after implementation with:

```bash
openspec validate --all --strict --no-interactive
```

Codex OpenSpec skills are installed under `.codex/skills/`.

## Development Notes

- Do not assume a test suite exists. `npm test` is currently a stub that exits with an error.
- Keep changes small and aligned with the current lightweight structure.
- Preserve Ukrainian user-facing strings in `fake_api.py` unless a task explicitly asks to change them.
- Expected failure cases in `fake_api.py` are returned as dictionaries such as `{"success": False, "error": "..."}`.
- Avoid introducing frameworks, servers, or persistence unless required by an OpenSpec change.

## Git Hygiene

- The repository may contain uncommitted user changes.
- Do not revert or overwrite unrelated files.
- Before broad edits, inspect the current file state and keep changes scoped to the requested task.

## Target Assignment

Build a voice agent for a pizza restaurant.

Required stack:
- LiveKit Agents as the main framework
- Worker + AgentSession
- OpenAI Realtime API
- Model: gpt-realtime-mini
- Tools from fake_api.py via function calling
- Configuration through .env

The agent must:
- show the full menu or a category
- explain item details
- collect and create an order
- check order status by order id

Use fake_api.py as the source of truth. Do not invent menu items, prices, availability, totals, or order statuses.

## Conversation Rules

The agent speaks Ukrainian.

Responses must be:
- short
- natural for voice
- without Markdown
- grounded in tool results

Before calling create_order, the agent must collect:
- items and quantities
- customer name
- phone
- delivery address

Then it must summarize the order and ask for confirmation.

Never call create_order before confirmation.
