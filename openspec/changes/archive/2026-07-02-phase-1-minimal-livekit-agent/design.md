## Context

Phase 0 defines the local Python setup, environment documentation, and mock tool verification. Phase 1 introduces the first runnable voice-agent path: a LiveKit worker starts locally, creates an agent session, joins a LiveKit room, connects to OpenAI Realtime, and responds by voice.

This phase intentionally avoids tool calling so that connectivity, audio flow, model configuration, and the basic system prompt can be validated independently.

## Goals / Non-Goals

**Goals:**
- Add a LiveKit worker entry point that can be started locally.
- Create an `AgentSession` for a single minimal voice assistant.
- Configure OpenAI Realtime as the speech-to-speech model provider.
- Use `gpt-realtime-mini` as the configured realtime model.
- Add a simple system prompt that defines assistant behavior.
- Verify a basic voice dialogue in a LiveKit room without tools.

**Non-Goals:**
- Add menu/order tools or connect `fake_api.py` to the agent.
- Implement production deployment or scaling behavior.
- Add complex turn-taking, interruption policy tuning, custom voices, or conversation memory.
- Build a web/mobile client for joining the room.
- Implement automated end-to-end audio testing.

## Decisions

- Use the LiveKit worker as the runtime boundary.
  - Rationale: The worker is the standard place to accept LiveKit jobs and start agent sessions. This keeps Phase 1 aligned with how later phases will run.
  - Alternative considered: create a standalone script that manually joins a room. That can be useful for debugging but does not prove the worker path.

- Create a minimal `AgentSession` with no tools registered.
  - Rationale: The milestone is voice connectivity, not business logic. Leaving tools out makes failures easier to isolate.
  - Alternative considered: attach mock tools immediately. That would combine Phase 1 with the next capability and make validation less focused.

- Configure OpenAI Realtime with `gpt-realtime-mini`.
  - Rationale: The requested model is appropriate for a minimal realtime voice loop and should reduce latency/cost for early testing.
  - Alternative considered: use a larger realtime model. That can be revisited after the minimal loop is proven.

- Put the system prompt in code or a small local configuration surface.
  - Rationale: Phase 1 only needs a basic prompt and should avoid a prompt-management system.
  - Alternative considered: external prompt files. That is unnecessary until prompts become longer or variant-driven.

## Risks / Trade-offs

- LiveKit/OpenAI API shape may differ by installed package version -> verify imports and constructor arguments during implementation against the installed dependency versions.
- Realtime voice testing requires valid local credentials and a reachable LiveKit room -> document required environment variables and manual verification steps clearly.
- No automated audio E2E test means regressions can slip through -> keep a deterministic startup check and README/manual verification checklist.
- Excluding tools limits usefulness in this phase -> this is intentional to isolate the voice runtime before adding business tool calls.
