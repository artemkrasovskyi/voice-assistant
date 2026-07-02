## Why

After Phase 0 establishes local setup and mock tool verification, the next milestone is proving the core voice-agent runtime works end to end. Phase 1 validates that a minimal LiveKit agent can join a room, use OpenAI Realtime, and answer by voice without tool complexity.

## What Changes

- Configure a LiveKit worker entry point for local agent execution.
- Create an `AgentSession` that can connect to a LiveKit room.
- Connect the session to the OpenAI Realtime API.
- Use the `gpt-realtime-mini` model for the realtime voice interaction.
- Add a basic system prompt that defines the assistant role and behavior.
- Verify a simple voice dialogue with no tools enabled.

## Capabilities

### New Capabilities
- `minimal-livekit-voice-agent`: Defines the requirements for a basic LiveKit voice agent that connects to a room and responds with voice through OpenAI Realtime without tools.

### Modified Capabilities

## Impact

- Adds the first runnable LiveKit agent runtime path.
- Uses LiveKit worker/session APIs and OpenAI Realtime configuration.
- Depends on environment variables and dependencies established in Phase 0.
- Does not add mock API tools, order/menu tool calling, persistence, production deployment, or advanced conversation flows.
