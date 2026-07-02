# order-status-flow Specification

## Purpose
Defines requirements for recognizing/normalizing `ORD-###` order ids from user speech, calling `get_order_status` with the normalized id, and reporting only grounded status/items/total values, including for unknown orders.

## Requirements

### Requirement: Agent recognizes order ids
The agent SHALL recognize order ids in the `ORD-###` format before checking order status.

#### Scenario: Recognize explicit order id
- **WHEN** the user asks for the status of `ORD-101`
- **THEN** the agent extracts order id `ORD-101`

#### Scenario: Normalize lowercase order id
- **WHEN** the user asks for the status of `ord-101`
- **THEN** the agent normalizes the order id to `ORD-101`

#### Scenario: Normalize spaced order id
- **WHEN** the user asks for the status of `ORD 101`
- **THEN** the agent normalizes the order id to `ORD-101`

#### Scenario: Missing order id
- **WHEN** the user asks for order status without an order id
- **THEN** the agent asks for the order number in short Ukrainian speech
- **AND** the agent does not call the order status tool

#### Scenario: Ambiguous order id
- **WHEN** the user provides an incomplete or ambiguous order number
- **THEN** the agent asks the user to repeat the order number
- **AND** the agent does not guess a status

### Requirement: Agent calls get_order_status
The agent SHALL call `get_order_status(order_id)` for every order status answer.

#### Scenario: Status lookup calls tool
- **WHEN** the agent has a recognized order id
- **THEN** the agent calls the order status tool with that `order_id`

#### Scenario: Tool argument is normalized id
- **WHEN** the user provides a safely normalized variant such as `ord-101` or `ORD 101`
- **THEN** the `order_id` argument passed to the order status tool is `ORD-101`

### Requirement: Agent handles known fake API orders
The agent SHALL answer known fake API order status requests using only values returned by `get_order_status`.

#### Scenario: ORD-101 status
- **WHEN** the user asks for the status of `ORD-101`
- **THEN** the agent calls `get_order_status` with `ORD-101`
- **AND** the agent answers with returned status `Готується`
- **AND** the agent may include returned items and total `327`

#### Scenario: ORD-102 status
- **WHEN** the user asks for the status of `ORD-102`
- **THEN** the agent calls `get_order_status` with `ORD-102`
- **AND** the agent answers with returned status `Їде до вас`
- **AND** the agent may include returned items and total `378`

#### Scenario: Known order response style
- **WHEN** the agent answers a known order status
- **THEN** the response is short, natural Ukrainian speech and contains no Markdown

### Requirement: Agent handles missing orders
The agent SHALL handle missing order lookups using the fake API error response.

#### Scenario: Unknown order id
- **WHEN** the user asks for the status of `ORD-999`
- **THEN** the agent calls `get_order_status` with `ORD-999`
- **AND** the tool returns `success: False`
- **AND** the agent briefly says in Ukrainian that the order was not found using the returned error

#### Scenario: Missing order response has no invented status
- **WHEN** the order status tool returns `success: False`
- **THEN** the agent does not state any order status, items, total, delivery progress, or estimated time unless returned by the tool

### Requirement: Agent does not invent order status
The agent SHALL NOT invent statuses, item lists, totals, or delivery progress for order status requests.

#### Scenario: Status value is grounded
- **WHEN** the agent states an order status
- **THEN** that status exactly matches the latest order status tool result

#### Scenario: Items and total are grounded
- **WHEN** the agent states order items or total in a status answer
- **THEN** those values exactly match the latest order status tool result

#### Scenario: No model-only status answer
- **WHEN** the user asks for order status
- **THEN** the agent does not answer from model memory without a successful order status tool result
