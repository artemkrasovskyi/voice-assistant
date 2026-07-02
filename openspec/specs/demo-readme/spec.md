# demo-readme Specification

## Purpose
Defines requirements for reviewer-facing documentation: environment/setup, install and run commands, demo scenarios, supported commands, architecture overview, and mock API limitations.

## Requirements

### Requirement: README documents environment variables
The README SHALL list the environment variables required to run the voice agent.

#### Scenario: Required LiveKit variables are documented
- **WHEN** a reviewer reads the setup section
- **THEN** the README lists `LIVEKIT_URL`, `LIVEKIT_API_KEY`, and `LIVEKIT_API_SECRET`

#### Scenario: Required OpenAI variable is documented
- **WHEN** a reviewer reads the setup section
- **THEN** the README lists `OPENAI_API_KEY`

#### Scenario: Realtime model variable is documented
- **WHEN** a reviewer reads the setup section
- **THEN** the README documents that the agent uses `gpt-realtime-mini`
- **AND** if `OPENAI_REALTIME_MODEL` is supported by the code, the README describes it as optional with default `gpt-realtime-mini`

#### Scenario: Env file workflow is documented
- **WHEN** a reviewer reads the setup section
- **THEN** the README explains copying `.env.example` to `.env` and filling required credentials

### Requirement: README documents install and run commands
The README SHALL provide exact commands for installing dependencies, running local checks, and starting the voice agent.

#### Scenario: Install command
- **WHEN** a reviewer reads the quick start
- **THEN** the README includes the project install command `pip install -e .`

#### Scenario: Local verification commands
- **WHEN** a reviewer reads the quick start
- **THEN** the README lists deterministic local verification commands that do not require LiveKit or OpenAI credentials

#### Scenario: Voice agent run command
- **WHEN** a reviewer reads the run section
- **THEN** the README includes the worker command `python -m app.agent dev`

#### Scenario: Credential requirement is clear
- **WHEN** the README describes the voice agent run command
- **THEN** it states that LiveKit and OpenAI credentials are required for the voice demo

### Requirement: README provides demo scenarios
The README SHALL include reviewer-oriented demo scenarios that cover the supported voice agent behavior.

#### Scenario: Menu demo scenario
- **WHEN** a reviewer reads demo scenarios
- **THEN** the README includes prompts for full menu and category menu checks

#### Scenario: Item details demo scenario
- **WHEN** a reviewer reads demo scenarios
- **THEN** the README includes a prompt such as "що входить у Маргариту?"

#### Scenario: Cart demo scenario
- **WHEN** a reviewer reads demo scenarios
- **THEN** the README includes adding multiple items, quantities, changing quantity, and removing an item

#### Scenario: Checkout demo scenario
- **WHEN** a reviewer reads demo scenarios
- **THEN** the README includes collecting name, phone, address, confirming the summary, and checking returned order id, total, and estimated time

#### Scenario: Order status demo scenario
- **WHEN** a reviewer reads demo scenarios
- **THEN** the README includes checking `ORD-101`, `ORD-102`, and an unknown order id

#### Scenario: Error handling demo scenario
- **WHEN** a reviewer reads demo scenarios
- **THEN** the README includes unknown category, unknown dish, unavailable "Гавайська", empty phone/address, malformed order id, and repeated menu request during an active order

### Requirement: README lists supported user commands
The README SHALL list supported Ukrainian user commands or utterance examples for the agent.

#### Scenario: Menu commands listed
- **WHEN** a reviewer reads the supported commands section
- **THEN** the README lists examples for "покажи меню", "покажи піцу", "покажи напої", and "покажи десерти"

#### Scenario: Item detail commands listed
- **WHEN** a reviewer reads the supported commands section
- **THEN** the README lists examples for item composition, price, and availability questions

#### Scenario: Cart commands listed
- **WHEN** a reviewer reads the supported commands section
- **THEN** the README lists examples for adding, changing, and removing cart items

#### Scenario: Checkout commands listed
- **WHEN** a reviewer reads the supported commands section
- **THEN** the README lists examples for providing name, phone, address, and confirming or changing the order

#### Scenario: Status commands listed
- **WHEN** a reviewer reads the supported commands section
- **THEN** the README lists examples for checking order status by order id

### Requirement: README explains architecture briefly
The README SHALL include a short architecture overview.

#### Scenario: Runtime architecture described
- **WHEN** a reviewer reads the architecture section
- **THEN** the README explains that LiveKit Agents runs the worker and `AgentSession`
- **AND** OpenAI Realtime with model `gpt-realtime-mini` provides voice responses

#### Scenario: Tool architecture described
- **WHEN** a reviewer reads the architecture section
- **THEN** the README explains that function-calling tools wrap `fake_api.py`

#### Scenario: State architecture described
- **WHEN** a reviewer reads the architecture section
- **THEN** the README explains that cart and checkout state are kept in the active conversation/session layer

### Requirement: README documents mock API limitations
The README SHALL document the limitations of the mock backend.

#### Scenario: In-memory limitation
- **WHEN** a reviewer reads mock API limitations
- **THEN** the README states that orders are in-memory and reset when the process restarts

#### Scenario: Fixed data limitation
- **WHEN** a reviewer reads mock API limitations
- **THEN** the README states that menu items, prices, availability, and seed orders come from `fake_api.py`

#### Scenario: Production feature limitations
- **WHEN** a reviewer reads mock API limitations
- **THEN** the README states that there is no real payment, delivery backend, persistence, authentication, or inventory reservation
