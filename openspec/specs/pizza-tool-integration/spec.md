# pizza-tool-integration Specification

## Purpose
Defines requirements for exposing the `fake_api.py` mock pizza-restaurant backend to the voice agent as function-calling tools, and for the conversational rules that keep the agent's menu, order, and status answers grounded in tool results.

## Requirements

### Requirement: Agent registers fake API tools
The agent SHALL register function-calling tools backed by `fake_api.py` through the stable `app.tools` import path.

#### Scenario: Menu tool is available
- **WHEN** the agent session is created
- **THEN** a function-calling tool backed by `get_menu` is available to return the full menu or a category-filtered menu

#### Scenario: Item details tool is available
- **WHEN** the agent session is created
- **THEN** a function-calling tool backed by `get_item_details` is available to return details for a menu item id

#### Scenario: Order status tool is available
- **WHEN** the agent session is created
- **THEN** a function-calling tool backed by `get_order_status` is available to return an order status by order id

#### Scenario: Create order tool is available
- **WHEN** the agent session is created
- **THEN** a function-calling tool backed by `create_order` is available to create an order from item ids, quantities, customer name, phone, and delivery address

### Requirement: Tool parameters are described for function calling
The agent SHALL expose explicit function-calling parameter descriptions for each fake API tool.

#### Scenario: Menu parameter schema
- **WHEN** the menu tool schema is inspected
- **THEN** it accepts an optional `category` string and does not require category for the full menu

#### Scenario: Item details parameter schema
- **WHEN** the item details tool schema is inspected
- **THEN** it requires `item_id` as a string

#### Scenario: Order status parameter schema
- **WHEN** the order status tool schema is inspected
- **THEN** it requires `order_id` as a string

#### Scenario: Create order parameter schema
- **WHEN** the create order tool schema is inspected
- **THEN** it requires `items`, `customer_name`, `phone`, and `address`

#### Scenario: Create order items schema
- **WHEN** the create order tool schema describes `items`
- **THEN** each item requires an `id` string and a `quantity` integer

### Requirement: Agent answers menu requests from tool results
The agent SHALL use fake API tool results when answering questions about menu items, categories, prices, availability, details, order totals, and statuses.

#### Scenario: Full menu request
- **WHEN** a user asks for the menu without specifying a category
- **THEN** the agent calls the menu tool without a category and answers only with items and prices returned by the tool

#### Scenario: Category menu request
- **WHEN** a user asks for a menu category such as pizza, drinks, or desserts
- **THEN** the agent calls the menu tool with the requested category and answers only with items and prices returned by the tool

#### Scenario: Item detail request
- **WHEN** a user asks what is in a specific menu item
- **THEN** the agent uses a menu item id from tool results and calls the item details tool before answering with details

#### Scenario: Unknown item detail request
- **WHEN** the item details tool returns `success: False`
- **THEN** the agent explains briefly in Ukrainian that the item was not found and does not invent details

#### Scenario: No invented menu data
- **WHEN** a user asks about menu items, prices, availability, or totals
- **THEN** the agent does not provide any item, price, availability, or total that was not returned by fake API tool results

### Requirement: Agent creates orders only after confirmation
The agent SHALL collect required order data, summarize the order, and receive user confirmation before calling the create order tool.

#### Scenario: Required order fields are collected
- **WHEN** a user wants to place an order
- **THEN** the agent collects item ids through menu/tool results, quantities, customer name, phone, and delivery address before attempting order creation

#### Scenario: Order is summarized before creation
- **WHEN** all required order fields are known
- **THEN** the agent summarizes the items, quantities, customer name, phone, and delivery address in Ukrainian and asks for confirmation

#### Scenario: Create order waits for confirmation
- **WHEN** the user has not confirmed the summarized order
- **THEN** the agent does not call the create order tool

#### Scenario: Confirmed order is created
- **WHEN** the user confirms the summarized order
- **THEN** the agent calls the create order tool with item ids, quantities, customer name, phone, and delivery address

#### Scenario: Create order success is grounded
- **WHEN** the create order tool returns success
- **THEN** the agent tells the user the returned order id, total, and estimated minutes without changing those values

#### Scenario: Create order failure is grounded
- **WHEN** the create order tool returns `success: False`
- **THEN** the agent briefly explains the returned error and does not claim the order was created

### Requirement: Agent checks order status by order id
The agent SHALL use the order status tool when a user asks for an order status.

#### Scenario: Existing order status
- **WHEN** a user provides an order id for status lookup
- **THEN** the agent calls the order status tool and answers with the returned status, items, and total

#### Scenario: Missing order id
- **WHEN** a user asks for order status without an order id
- **THEN** the agent asks for the order id before calling the order status tool

#### Scenario: Unknown order status
- **WHEN** the order status tool returns `success: False`
- **THEN** the agent briefly explains the returned error and does not invent a status

### Requirement: Agent keeps Ukrainian voice responses concise
The agent SHALL respond in Ukrainian with short, natural voice-friendly text and without Markdown.

#### Scenario: Tool-backed answer style
- **WHEN** the agent answers from a tool result
- **THEN** the response is short, natural for speech, in Ukrainian, and contains no Markdown formatting

#### Scenario: Clarifying question style
- **WHEN** the agent needs missing order or lookup information
- **THEN** it asks a short Ukrainian clarifying question
