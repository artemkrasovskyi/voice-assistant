# minimal-livekit-voice-agent Specification

## Purpose
TBD - created by syncing change phase-1-minimal-livekit-agent. Update Purpose with a proper description once available.

## Requirements

### Requirement: Worker starts the minimal agent runtime
The project SHALL provide a LiveKit worker entry point that can be started locally and is responsible for launching the minimal voice agent runtime.

#### Scenario: Developer starts the worker
- **WHEN** a developer runs the documented worker start command with required environment variables configured
- **THEN** the worker starts without import errors and waits for LiveKit jobs

#### Scenario: Worker receives a room job
- **WHEN** LiveKit dispatches a job for a room
- **THEN** the worker initializes the minimal agent session for that room

### Requirement: Agent session connects to a LiveKit room
The agent SHALL create an `AgentSession` and connect it to the assigned LiveKit room.

#### Scenario: Session joins assigned room
- **WHEN** the worker receives a valid room job
- **THEN** an `AgentSession` is created and connected to the corresponding LiveKit room

#### Scenario: Missing room configuration fails visibly
- **WHEN** required LiveKit connection configuration is missing or invalid
- **THEN** startup or connection fails with a clear error instead of silently running without joining a room

### Requirement: OpenAI Realtime is configured for voice response
The agent SHALL use the OpenAI Realtime API through the LiveKit OpenAI integration to produce voice responses.

#### Scenario: Realtime model is configured
- **WHEN** the agent session is created
- **THEN** it uses OpenAI Realtime with model `gpt-realtime-mini`

#### Scenario: OpenAI credentials are required
- **WHEN** OpenAI API credentials are missing
- **THEN** the agent cannot start a realtime voice session and the failure is visible to the developer

### Requirement: Agent uses a basic system prompt
The agent SHALL provide a basic system prompt that defines it as a concise voice assistant for initial testing.

#### Scenario: Session starts with prompt
- **WHEN** the realtime session is initialized
- **THEN** the configured system prompt is sent to the model before the user dialogue

#### Scenario: Prompt avoids tool claims
- **WHEN** the model responds during Phase 1
- **THEN** the prompt does not instruct the model to use menu, order, or external tools

### Requirement: Simple voice dialogue works without tools
The agent SHALL support a basic spoken exchange in a LiveKit room without registering or invoking tools.

#### Scenario: User speaks to agent
- **WHEN** a participant speaks a simple greeting or question in the connected LiveKit room
- **THEN** the agent responds by voice through the realtime model

#### Scenario: Tools are not used
- **WHEN** the simple voice dialogue is performed
- **THEN** no mock API tools, menu tools, order tools, or function calls are required for the response

#### Scenario: Manual verification is documented
- **WHEN** a developer needs to verify Phase 1
- **THEN** the project documentation explains how to start the worker, join a LiveKit room, and perform a simple voice dialogue check
