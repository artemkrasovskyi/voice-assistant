# local-project-bootstrap Specification

## Purpose
TBD - defines requirements for local project bootstrap: repository structure, Python environment dependencies, environment variable documentation, standalone mock tool verification, and README-based local startup instructions.

## Requirements

### Requirement: Repository structure supports local Python development
The project SHALL define a clear repository structure for a Python-based LiveKit agent application while preserving access to the existing mock API.

#### Scenario: Developer inspects project layout
- **WHEN** a developer opens the repository after Phase 0 setup
- **THEN** the repository contains Python application or support modules, dependency metadata, environment documentation, README instructions, and the existing `fake_api.py`

#### Scenario: Existing mock API remains importable
- **WHEN** Python code imports the mock API functions
- **THEN** the functions from `fake_api.py` remain available without requiring LiveKit, OpenAI, or an agent runtime

### Requirement: Python environment dependencies are declared
The project SHALL declare the dependencies required for local development with LiveKit agents, the LiveKit OpenAI plugin, and dotenv configuration loading.

#### Scenario: Developer installs dependencies
- **WHEN** a developer follows the documented Python environment setup
- **THEN** the environment installs `livekit-agents`, the OpenAI plugin for LiveKit agents, and dotenv support

#### Scenario: Dependency installation is repeatable
- **WHEN** another developer starts from a fresh checkout
- **THEN** they can install the declared Python dependencies without copying package names from chat history

### Requirement: Environment variables are documented
The project SHALL include a `.env.example` file documenting the environment variables needed for local LiveKit and OpenAI agent development.

#### Scenario: Developer configures local environment
- **WHEN** a developer prepares local configuration
- **THEN** they can copy `.env.example` to `.env` and fill in required values without searching source code for variable names

#### Scenario: Secrets are not committed
- **WHEN** Phase 0 setup is committed
- **THEN** real secret values are absent from `.env.example` and no local `.env` file is required to be committed

### Requirement: Mock tools can run without an agent
The project SHALL provide a standalone verification path that invokes the mock menu/order tools without starting a LiveKit agent.

#### Scenario: Developer verifies mock menu tool
- **WHEN** the standalone mock tool check is executed locally
- **THEN** it calls at least one menu-related mock function and prints or returns a successful result

#### Scenario: Developer verifies mock order tool
- **WHEN** the standalone mock tool check is executed locally
- **THEN** it calls at least one order-related mock function and prints or returns a successful result

#### Scenario: Agent runtime is not required
- **WHEN** the standalone mock tool check is executed
- **THEN** it completes without connecting to LiveKit, calling OpenAI, or requiring agent credentials

### Requirement: README documents local startup
The project SHALL include a basic README that explains how to prepare the Python environment, configure environment variables, install dependencies, and run the mock tool verification.

#### Scenario: New developer follows README
- **WHEN** a new developer follows the README from a fresh checkout
- **THEN** they can create the Python environment, install dependencies, configure `.env`, and execute the mock tool verification command

#### Scenario: README states current phase limitations
- **WHEN** a developer reads the README
- **THEN** it clearly states that Phase 0 verifies setup and mock tools, not a fully running LiveKit agent
