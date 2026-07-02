# final-qa Specification

## Purpose
Defines the final acceptance QA gate: deterministic checks (including tool-call timing) for menu, item-detail, order-creation, and order-status flows, plus a manual voice smoke checklist, proving the assignment's requirements end to end.

## Requirements

### Requirement: Final QA covers menu flow
The final QA SHALL verify full menu and category menu behavior against `fake_api.py`.

#### Scenario: Full menu QA
- **WHEN** the final QA menu check runs
- **THEN** it verifies that full-menu output is grounded in `get_menu()` results
- **AND** it verifies that no invented item names or prices are present

#### Scenario: Category menu QA
- **WHEN** the final QA menu check runs
- **THEN** it verifies pizza, drinks, and desserts category requests against `get_menu(category)` results

#### Scenario: Unknown category QA
- **WHEN** the final QA menu check runs
- **THEN** it verifies unknown categories do not produce invented items

### Requirement: Final QA covers item details flow
The final QA SHALL verify item detail behavior against `fake_api.py`.

#### Scenario: Known item details QA
- **WHEN** the final QA details check runs for "Маргарита"
- **THEN** it verifies the item resolves to `pz1`
- **AND** details match `get_item_details("pz1")`

#### Scenario: Unknown item details QA
- **WHEN** the final QA details check runs for an unknown dish
- **THEN** it verifies no ingredients, prices, or availability are invented

### Requirement: Final QA covers create order flow
The final QA SHALL verify order creation behavior and required checkout gating.

#### Scenario: Create order success QA
- **WHEN** the final QA create-order check runs with available items and confirmed checkout data
- **THEN** it verifies `create_order` returns success with an order id, total, and estimated minutes
- **AND** those values come from the create-order tool result

#### Scenario: Required fields QA
- **WHEN** the final QA create-order check runs without customer name, phone, or delivery address
- **THEN** it verifies `create_order` is not called

#### Scenario: Confirmation gate QA
- **WHEN** the final QA create-order check runs before user confirmation
- **THEN** it verifies `create_order` is not called

#### Scenario: Unavailable item QA
- **WHEN** the final QA create-order check includes unavailable "Гавайська"
- **THEN** it verifies the item is not added to the cart or submitted to `create_order`

### Requirement: Final QA covers order status flow
The final QA SHALL verify order status behavior against `fake_api.py`.

#### Scenario: Known status QA
- **WHEN** the final QA status check runs
- **THEN** it verifies `ORD-101` and `ORD-102` status responses match `get_order_status` results

#### Scenario: Unknown status QA
- **WHEN** the final QA status check runs for an unknown valid order id
- **THEN** it verifies the returned fake API error is reported and no status is invented

#### Scenario: Invalid order id QA
- **WHEN** the final QA status check runs for a malformed order id
- **THEN** it verifies the status tool is not called

### Requirement: Final QA includes voice smoke test
The final QA SHALL include a documented manual voice smoke test for the LiveKit agent.

#### Scenario: Voice smoke setup
- **WHEN** a reviewer follows the final QA smoke test
- **THEN** the README or QA checklist explains required credentials and the `python -m app.agent dev` run command

#### Scenario: Voice smoke scenarios
- **WHEN** a reviewer follows the final QA smoke test
- **THEN** it covers menu, item details, cart/order checkout, and order status in a LiveKit room

#### Scenario: Voice smoke expected style
- **WHEN** the agent responds during the voice smoke test
- **THEN** responses are short Ukrainian speech and contain no Markdown

### Requirement: Final QA checks no Markdown responses
The final QA SHALL verify representative user-facing responses contain no Markdown or raw tool output.

#### Scenario: No Markdown QA
- **WHEN** final QA checks representative menu, detail, cart, checkout, and status responses
- **THEN** none contain Markdown bullets, headings, tables, code formatting, JSON, or raw function/tool names

#### Scenario: Ukrainian response QA
- **WHEN** final QA checks representative responses
- **THEN** they are Ukrainian user-facing responses

### Requirement: Final QA checks tool call timing
The final QA SHALL verify tools are called at the correct moment and not called prematurely.

#### Scenario: Menu tool timing QA
- **WHEN** a menu request is tested
- **THEN** `get_menu` is called before answering with menu items or prices

#### Scenario: Details tool timing QA
- **WHEN** an item details request is tested
- **THEN** `get_item_details` is called after the item id is resolved and before answering with ingredients

#### Scenario: Create order timing QA
- **WHEN** checkout is missing required data or confirmation
- **THEN** `create_order` is not called

#### Scenario: Confirmed create order timing QA
- **WHEN** checkout data is complete and the user confirms the summary
- **THEN** `create_order` is called exactly once with confirmed item ids, quantities, name, phone, and address

#### Scenario: Status tool timing QA
- **WHEN** a valid order id status request is tested
- **THEN** `get_order_status` is called before answering with status
