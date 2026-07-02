# error-handling-edge-cases Specification

## Purpose
Defines cross-flow resilience requirements: graceful handling of unknown categories/dishes, unavailable items, blank checkout fields, invalid order ids, and tool exceptions, all while preserving cart/checkout state and never inventing data.

## Requirements

### Requirement: Agent handles unknown menu categories
The agent SHALL handle unknown or empty menu categories without inventing category contents.

#### Scenario: Unknown category returns no menu items
- **WHEN** the user asks for a category that is not supported by fake API
- **THEN** the agent does not invent menu items
- **AND** the agent briefly says in Ukrainian that it did not find that category
- **AND** the agent offers known categories such as pizza, drinks, or desserts

#### Scenario: Unknown category preserves order state
- **WHEN** the user asks for an unknown category while an order cart exists
- **THEN** the cart and checkout data remain unchanged

### Requirement: Agent handles unknown dishes
The agent SHALL handle unresolved or unknown dish names without inventing item details, prices, or availability.

#### Scenario: Unknown dish detail request
- **WHEN** the user asks about a dish that cannot be resolved from fake API menu results
- **THEN** the agent asks a short Ukrainian clarification
- **AND** the agent does not invent ingredients, price, or availability

#### Scenario: Unknown dish add request
- **WHEN** the user asks to add a dish that cannot be resolved from fake API menu results
- **THEN** the agent does not add anything to the cart
- **AND** the agent asks the user to choose an item from the menu

#### Scenario: Fake API item lookup failure
- **WHEN** the item details tool returns `success: False`
- **THEN** the agent briefly reports the returned error
- **AND** the agent does not state item details unless returned by the tool

### Requirement: Agent blocks unavailable items robustly
The agent SHALL reject unavailable items in menu, cart, and checkout paths.

#### Scenario: Unavailable item add request
- **WHEN** the user asks to add "Гавайська"
- **THEN** the agent detects from fake API data that item id `pz4` is unavailable
- **AND** the agent does not add it to the cart
- **AND** the agent briefly says in Ukrainian that it is currently unavailable

#### Scenario: Unavailable item reaches create order guard
- **WHEN** an unavailable item is present in pending order data due to stale or corrupted state
- **THEN** the agent does not call `create_order`
- **AND** the agent asks the user to choose another available item

#### Scenario: Create order unavailable failure
- **WHEN** the create order tool returns `success: False` because an item is unavailable
- **THEN** the agent briefly reports the returned error
- **AND** the agent does not claim the order was created

### Requirement: Agent treats empty phone and address as missing data
The agent SHALL treat blank or whitespace-only phone and address values as missing checkout data.

#### Scenario: Empty phone
- **WHEN** the user provides an empty or whitespace-only phone value
- **THEN** the agent does not store it as a valid phone
- **AND** the agent asks for the phone again in short Ukrainian speech

#### Scenario: Empty address
- **WHEN** the user provides an empty or whitespace-only delivery address
- **THEN** the agent does not store it as a valid address
- **AND** the agent asks for the delivery address again in short Ukrainian speech

#### Scenario: Empty field blocks order creation
- **WHEN** phone or delivery address is empty
- **THEN** the agent does not call `create_order`

### Requirement: Agent handles invalid order ids
The agent SHALL handle malformed, missing, or unknown order ids without inventing status.

#### Scenario: Malformed order id
- **WHEN** the user provides an order id that cannot be normalized to `ORD-###`
- **THEN** the agent does not call the order status tool
- **AND** the agent asks the user to repeat the order number

#### Scenario: Unknown but valid order id
- **WHEN** the user provides a valid-format order id that fake API does not know
- **THEN** the agent calls `get_order_status` with that order id
- **AND** if the tool returns `success: False`, the agent briefly reports the returned error
- **AND** the agent does not invent a status

### Requirement: Agent handles tool exceptions
The agent SHALL catch tool exceptions and respond without exposing internal errors or losing conversation state.

#### Scenario: Menu tool exception
- **WHEN** a menu tool call raises an exception
- **THEN** the agent says briefly in Ukrainian that it cannot check the menu right now
- **AND** the agent does not expose stack traces, exception names, JSON, or internal tool details

#### Scenario: Create order tool exception
- **WHEN** a create order tool call raises an exception
- **THEN** the agent says briefly in Ukrainian that it could not place the order right now
- **AND** the cart and checkout data remain available for retry
- **AND** the agent does not claim the order was created

#### Scenario: Order status tool exception
- **WHEN** an order status tool call raises an exception
- **THEN** the agent says briefly in Ukrainian that it cannot check the status right now
- **AND** the agent does not invent a status

### Requirement: Agent supports menu requests during an active order
The agent SHALL answer menu requests after an order has started without clearing cart or checkout state.

#### Scenario: Menu request after cart started
- **WHEN** the cart contains at least one item
- **AND** the user asks to see the menu again
- **THEN** the agent answers the menu request using fake API tool results
- **AND** the existing cart remains unchanged

#### Scenario: Menu request during checkout
- **WHEN** checkout data collection is in progress
- **AND** the user asks to see the menu again
- **THEN** the agent answers the menu request using fake API tool results
- **AND** previously collected checkout data remains unchanged

#### Scenario: Resume order after menu repeat
- **WHEN** the agent answers a menu request during an active order
- **THEN** the agent may briefly ask whether the user wants to add something or continue the order
- **AND** the agent asks only for the next missing order or checkout information

### Requirement: Agent uses concise grounded error responses
The agent SHALL keep all error and edge-case responses short, Ukrainian, voice-friendly, and grounded in known data or tool errors.

#### Scenario: Error response style
- **WHEN** the agent handles any expected error or edge case
- **THEN** the response is short Ukrainian speech and contains no Markdown

#### Scenario: No invented recovery data
- **WHEN** the agent lacks valid tool data due to invalid input or tool failure
- **THEN** the agent asks for correction or retry instead of inventing menu items, prices, statuses, totals, or order ids
