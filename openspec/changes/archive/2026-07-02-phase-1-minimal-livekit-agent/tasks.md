## 1. Runtime Configuration

- [x] 1.1 Confirm Phase 0 dependency metadata includes LiveKit agents, the OpenAI plugin, and dotenv support.
- [x] 1.2 Add or update environment variable loading for LiveKit URL/API credentials and OpenAI API credentials.
- [x] 1.3 Update `.env.example` and README if any Phase 1-specific variables are required.

## 2. LiveKit Worker

- [x] 2.1 Add a LiveKit worker entry point that can be started from the local command line.
- [x] 2.2 Configure the worker to accept room jobs and initialize the agent runtime.
- [x] 2.3 Add visible startup and connection errors for missing or invalid configuration.

## 3. Agent Session

- [x] 3.1 Create an `AgentSession` for the assigned LiveKit room.
- [x] 3.2 Configure the session to use OpenAI Realtime with model `gpt-realtime-mini`.
- [x] 3.3 Add a basic system prompt for a concise voice assistant.
- [x] 3.4 Ensure no tools or mock API functions are registered in Phase 1.

## 4. Voice Dialogue Verification

- [ ] 4.1 Start the worker locally with valid LiveKit and OpenAI credentials.
- [ ] 4.2 Join or dispatch a test LiveKit room to the worker.
- [ ] 4.3 Verify the agent responds by voice to a simple spoken greeting or question.
- [ ] 4.4 Confirm the dialogue succeeds without tool calls.

## 5. Documentation

- [x] 5.1 Document the local worker start command.
- [x] 5.2 Document the manual LiveKit room voice-dialogue verification flow.
- [x] 5.3 Document that Phase 1 intentionally excludes tools and mock API integration.
