## 1. Project Structure

- [x] 1.1 Create a Python application/support module layout for the future LiveKit agent.
- [x] 1.2 Keep `fake_api.py` available and add a stable import path or thin wrapper for mock tool calls.
- [x] 1.3 Remove or document any incidental placeholder files that are not part of the Python runtime.

## 2. Python Environment

- [x] 2.1 Add Python dependency metadata for local installation.
- [x] 2.2 Add dependencies for `livekit-agents`, the LiveKit OpenAI plugin, and dotenv support.
- [x] 2.3 Verify dependencies install in a fresh virtual environment.

## 3. Environment Configuration

- [x] 3.1 Add `.env.example` with required LiveKit and OpenAI-related variables.
- [x] 3.2 Ensure local secret files such as `.env` are ignored or documented as uncommitted.
- [x] 3.3 Add dotenv loading where runtime configuration will be read.

## 4. Mock Tool Verification

- [x] 4.1 Add a standalone script or test command that calls menu-related mock functionality.
- [x] 4.2 Add a standalone script or test command that calls order-related mock functionality.
- [x] 4.3 Confirm the mock tool verification runs without LiveKit, OpenAI, or agent credentials.

## 5. Documentation

- [x] 5.1 Add a basic README explaining project purpose and Phase 0 scope.
- [x] 5.2 Document local Python environment creation and dependency installation.
- [x] 5.3 Document `.env` setup from `.env.example`.
- [x] 5.4 Document the command for running mock tool verification.
