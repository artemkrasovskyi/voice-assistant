## Context

The repository currently contains a minimal Node placeholder, a standalone Python `fake_api.py`, OpenSpec metadata, and agent guidance. There is no Python package metadata, no dependency lock/setup file, no README, and no verification path for calling the mock API functions outside an agent runtime.

Phase 0 prepares the repository for a Python-based LiveKit agent project while keeping the existing mock API usable and isolated.

## Goals / Non-Goals

**Goals:**
- Establish a Python-first project structure suitable for a LiveKit agent.
- Provide a repeatable local setup path using a virtual environment and declared dependencies.
- Document required environment variables through `.env.example`.
- Wire `fake_api.py` into a tools/module boundary that later agent code can import.
- Add a small standalone script or test entry point that calls mock tools without starting LiveKit or an agent.
- Add README instructions for setup, environment configuration, and mock tool verification.

**Non-Goals:**
- Implement the final LiveKit voice agent behavior.
- Connect to a real LiveKit room or OpenAI model at runtime.
- Replace `fake_api.py` with a database, HTTP API, or production backend.
- Add deployment, Docker, CI, or production secrets management.

## Decisions

- Use Python project metadata as the source of truth for runtime dependencies.
  - Rationale: The planned application is Python-based, and dependencies such as `livekit-agents`, the OpenAI plugin, and dotenv support belong in Python dependency metadata.
  - Alternative considered: keep dependencies only in README commands. That is less reproducible and easier to drift.

- Keep `fake_api.py` as the mock backend and add a thin integration layer for tool calls.
  - Rationale: The existing file already models menu lookup, item details, order creation, and order status. A thin layer avoids rewriting working mock behavior while giving future agent code a stable import target.
  - Alternative considered: move all fake API code immediately into a package module. That creates churn before the app structure is proven.

- Verify mock tools with a standalone local command.
  - Rationale: Phase 0 must prove the tool layer works independently from LiveKit, OpenAI, and agent orchestration. This gives a fast sanity check for future phases.
  - Alternative considered: verify through an agent entry point. That would mix environment/bootstrap validation with agent runtime behavior too early.

- Use `.env.example` for documented configuration and keep real secrets out of the repository.
  - Rationale: Developers need to know which variables are expected, while `.env` remains local-only.
  - Alternative considered: hardcode development defaults. That risks leaking assumptions into later runtime code.

## Risks / Trade-offs

- Dependency naming may differ across LiveKit package versions -> verify install names against current package documentation or package metadata during implementation.
- Adding project structure too early can overfit later phases -> keep Phase 0 modules minimal and avoid framework-heavy abstractions.
- Mock validation can drift from real agent tool schemas -> keep the standalone verification close to the same functions/import path that future agent code will use.
- Existing Node files may confuse project purpose -> README should make clear that Phase 0 is Python-first and `index.js` is currently incidental.
