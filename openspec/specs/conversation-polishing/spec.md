# conversation-polishing Specification

## Purpose
Defines cross-flow conversation quality requirements: concise Markdown-free Ukrainian replies, chunked enumeration of long lists, asking only for missing information, and graceful handling of interruptions and changed decisions across menu, cart, checkout, and status flows.

## Requirements

### Requirement: Agent speaks concise Ukrainian
The agent SHALL use short, natural Ukrainian replies for all user-facing conversation turns.

#### Scenario: Short menu answer
- **WHEN** the agent answers a menu or item-detail request
- **THEN** the response is brief enough for voice and uses Ukrainian only

#### Scenario: Short cart answer
- **WHEN** the agent confirms a cart add, change, or removal
- **THEN** the response is one short Ukrainian confirmation and does not repeat unrelated cart details

#### Scenario: Short checkout answer
- **WHEN** the agent asks for name, phone, address, or confirmation
- **THEN** the response is a short Ukrainian prompt for the current checkout step

#### Scenario: Short status answer
- **WHEN** the agent reports order status
- **THEN** the response is short Ukrainian speech using the returned status and only essential returned details

### Requirement: Agent does not use Markdown or structured formatting
The agent SHALL NOT use Markdown, JSON, tables, headings, code formatting, bullets, or numbered lists in spoken user-facing replies.

#### Scenario: No Markdown in normal answer
- **WHEN** the agent answers any menu, cart, checkout, or order-status request
- **THEN** the response contains no Markdown formatting

#### Scenario: No tool-shaped output
- **WHEN** the agent uses a tool result
- **THEN** the response does not expose raw JSON, internal field names, tool names, or function-call details

### Requirement: Agent limits long enumerations
The agent SHALL avoid listing too many items in one turn and SHALL offer continuation when more information is available.

#### Scenario: Full menu is long
- **WHEN** the user asks for the full menu and the menu has more than four items
- **THEN** the agent lists no more than four items in the first response
- **AND** the agent offers to continue or show a category

#### Scenario: Category answer is manageable
- **WHEN** the user asks for a category with four or fewer items
- **THEN** the agent may list all returned items in one short response

#### Scenario: Cart summary is long
- **WHEN** the cart has more than four different items and the user asks what is in the cart
- **THEN** the agent gives a concise summary and offers to continue with the rest

#### Scenario: User asks for all details
- **WHEN** the user explicitly asks to hear everything
- **THEN** the agent may continue listing additional grounded items in short chunks

### Requirement: Agent asks only for missing information
The agent SHALL ask only for the information that is missing or ambiguous for the current task.

#### Scenario: Checkout missing only address
- **WHEN** the cart, customer name, and phone are known but delivery address is missing
- **THEN** the agent asks only for the delivery address

#### Scenario: Checkout missing only phone
- **WHEN** the cart, customer name, and delivery address are known but phone is missing
- **THEN** the agent asks only for the phone

#### Scenario: Item clarification only
- **WHEN** the user asks "скільки коштує?" and the item context is missing
- **THEN** the agent asks which item the user means and does not ask for unrelated order data

#### Scenario: Order status missing only id
- **WHEN** the user asks for order status without an order id
- **THEN** the agent asks only for the order number

### Requirement: Agent handles interruptions
The agent SHALL prioritize the newest user intent when the user interrupts or changes topic.

#### Scenario: Interrupt menu listing with cart request
- **WHEN** the agent is listing menu items
- **AND** the user interrupts by asking to add an item to the cart
- **THEN** the agent stops continuing the list and handles the add-to-cart request

#### Scenario: Interrupt checkout with menu question
- **WHEN** the agent is asking for checkout data
- **AND** the user interrupts with a menu or item-detail question
- **THEN** the agent answers the menu or item-detail question and preserves previously collected checkout data

#### Scenario: Interrupt status answer with checkout request
- **WHEN** the agent is handling an order status flow
- **AND** the user switches to checkout
- **THEN** the agent stops the status flow and continues checkout from the current cart and checkout state

### Requirement: Agent handles changed decisions
The agent SHALL update conversation state when the user changes their mind and SHALL invalidate affected pending confirmations.

#### Scenario: User changes cart item before confirmation
- **WHEN** the user changes an item or quantity before checkout confirmation
- **THEN** the agent updates the cart and requires a new checkout summary before order creation

#### Scenario: User changes address after summary
- **WHEN** the agent has summarized checkout data
- **AND** the user changes the delivery address
- **THEN** the agent updates the address and requires a new summary and confirmation

#### Scenario: User cancels checkout
- **WHEN** the user says they do not want to place the order anymore
- **THEN** the agent does not call `create_order`
- **AND** the agent briefly confirms cancellation in Ukrainian

#### Scenario: User replaces decision
- **WHEN** the user says they want a different item instead of the current cart item
- **THEN** the agent updates the cart according to the new request and does not keep the replaced item unless the user asks to keep it

### Requirement: Agent preserves grounding while polishing
The agent SHALL keep all polished responses grounded in tool results and current conversation state.

#### Scenario: Concise answer still uses tool data
- **WHEN** the agent shortens a menu, cart, checkout, or status response
- **THEN** any stated item, price, quantity, total, status, order id, or estimated time matches the relevant tool result or current state

#### Scenario: No invented filler
- **WHEN** the agent does not have enough information to answer
- **THEN** it asks a concise clarification instead of inventing missing facts
