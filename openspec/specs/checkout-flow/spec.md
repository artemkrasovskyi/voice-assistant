# checkout-flow Specification

## Purpose
Defines requirements for the final checkout handoff: collecting customer data, confirming a fresh cart-and-customer summary, calling `create_order` exactly once per confirmed checkout, and reporting the grounded result or failure.

## Requirements

### Requirement: Agent collects checkout customer data
The agent SHALL collect customer name, phone, and delivery address before attempting checkout.

#### Scenario: Collect customer name
- **WHEN** the user wants to checkout and the customer name is missing
- **THEN** the agent asks for the customer name in Ukrainian
- **AND** the agent does not call the create order tool

#### Scenario: Collect phone
- **WHEN** the user wants to checkout and the phone is missing
- **THEN** the agent asks for the phone in Ukrainian
- **AND** the agent does not call the create order tool

#### Scenario: Collect delivery address
- **WHEN** the user wants to checkout and the delivery address is missing
- **THEN** the agent asks for the delivery address in Ukrainian
- **AND** the agent does not call the create order tool

#### Scenario: Store provided checkout data
- **WHEN** the user provides customer name, phone, or delivery address
- **THEN** the agent stores that value in the active checkout state for the current conversation

### Requirement: Agent confirms final order before creation
The agent SHALL summarize the current cart and customer data and receive explicit confirmation before calling the create order tool.

#### Scenario: Summary includes order contents and customer data
- **WHEN** the cart has at least one available item and customer name, phone, and delivery address are known
- **THEN** the agent summarizes item names, quantities, cart total, customer name, phone, and delivery address in Ukrainian
- **AND** the agent asks the user to confirm the order

#### Scenario: No create order before confirmation
- **WHEN** the agent has summarized the order
- **AND** the user has not clearly confirmed it
- **THEN** the agent does not call the create order tool

#### Scenario: User rejects summary
- **WHEN** the user rejects or corrects the summarized order
- **THEN** the agent does not call the create order tool
- **AND** the agent asks what should be changed

#### Scenario: Changed data invalidates confirmation
- **WHEN** the cart, customer name, phone, or delivery address changes after the checkout summary
- **THEN** the agent requires a new summary and confirmation before calling the create order tool

### Requirement: Agent calls create order after confirmation
The agent SHALL call the create order tool only after a confirmed checkout summary and SHALL pass the current cart and customer data.

#### Scenario: Confirmed checkout calls create order
- **WHEN** the user clearly confirms the latest checkout summary
- **THEN** the agent calls the create order tool

#### Scenario: Create order uses cart item ids and quantities
- **WHEN** the agent calls the create order tool
- **THEN** the `items` argument contains the current cart item ids and quantities only

#### Scenario: Create order uses customer data
- **WHEN** the agent calls the create order tool
- **THEN** the `customer_name`, `phone`, and `address` arguments match the confirmed checkout data

#### Scenario: Create order is not called twice after success
- **WHEN** a confirmed checkout has already produced a successful order
- **AND** the user repeats a confirmation phrase
- **THEN** the agent does not call the create order tool again for the same submitted checkout

### Requirement: Agent reports successful order result
The agent SHALL report successful checkout using only values returned by the create order tool.

#### Scenario: Successful order response
- **WHEN** the create order tool returns `success: True`
- **THEN** the agent tells the user the returned `order_id`, `total`, and `estimated_minutes`

#### Scenario: Successful response is grounded
- **WHEN** the agent reports order id, total, or estimated time
- **THEN** those values exactly match the latest create order tool result

#### Scenario: Successful response is voice-friendly
- **WHEN** the agent reports a successful order
- **THEN** the response is short, natural Ukrainian speech and contains no Markdown

### Requirement: Agent handles create order failures
The agent SHALL handle create-order failures without claiming the order was created.

#### Scenario: Create order failure response
- **WHEN** the create order tool returns `success: False`
- **THEN** the agent briefly tells the user the returned error in Ukrainian
- **AND** the agent does not provide an order id, total, or estimated time unless returned by the tool

#### Scenario: Failed checkout can be corrected
- **WHEN** create order fails
- **THEN** the cart and checkout data remain available in the active conversation so the user can correct the problem or retry

### Requirement: Agent blocks checkout without cart
The agent SHALL NOT start order creation when the cart is empty.

#### Scenario: Checkout with empty cart
- **WHEN** the user asks to checkout with an empty cart
- **THEN** the agent does not call the create order tool
- **AND** the agent asks what the user wants to add to the order
