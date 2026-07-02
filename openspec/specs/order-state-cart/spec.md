# order-state-cart Specification

## Purpose
Defines requirements for the agent's session-scoped shopping cart: collecting, editing, and validating selected menu items and customer data, and blocking order creation until the cart and required fields are complete and freshly summarized.

## Requirements

### Requirement: Agent keeps a session cart
The agent SHALL maintain a cart for the active conversation containing selected available menu items and quantities.

#### Scenario: Cart starts empty
- **WHEN** a new agent conversation starts
- **THEN** the cart contains no items

#### Scenario: Add available item to cart
- **WHEN** the user asks to add "Маргарита" to the order
- **THEN** the agent resolves "Маргарита" through fake API menu data
- **AND** the agent stores item id `pz1`, returned name, returned unit price, and quantity `1` in the cart

#### Scenario: Cart state is preserved across turns
- **WHEN** the user adds an available item to the cart
- **AND** later asks what is in the cart during the same conversation
- **THEN** the agent answers with the stored cart item and quantity

### Requirement: Agent supports quantities
The agent SHALL support positive integer quantities for cart items.

#### Scenario: Add item with explicit quantity
- **WHEN** the user asks to add two "Маргарита" pizzas
- **THEN** the cart stores item id `pz1` with quantity `2`

#### Scenario: Repeated add increases quantity
- **WHEN** the cart already contains "Маргарита" with quantity `1`
- **AND** the user asks to add one more "Маргарита"
- **THEN** the cart stores "Маргарита" with quantity `2`

#### Scenario: Invalid quantity
- **WHEN** the user provides a zero, negative, or unclear quantity
- **THEN** the agent asks a short Ukrainian clarification and does not update the cart

### Requirement: Agent supports multiple cart items
The agent SHALL allow the cart to contain multiple different available menu items.

#### Scenario: Add multiple different items
- **WHEN** the user adds "Маргарита" and "Coca-Cola 0.5л"
- **THEN** the cart contains both item ids with their separate quantities and returned unit prices

#### Scenario: Cart summary includes multiple items
- **WHEN** the cart contains multiple different items
- **AND** the user asks what is in the cart
- **THEN** the agent gives a short Ukrainian summary with each returned item name, quantity, line price, and total

### Requirement: Agent changes cart item quantity
The agent SHALL let the user change the quantity of an existing cart item.

#### Scenario: Change existing item quantity
- **WHEN** the cart contains "Маргарита" with quantity `1`
- **AND** the user asks to make it two "Маргарита"
- **THEN** the cart stores "Маргарита" with quantity `2`

#### Scenario: Change missing item
- **WHEN** the user asks to change the quantity of an item that is not in the cart
- **THEN** the agent briefly says the item is not in the cart and does not add it unless the user confirms adding it

#### Scenario: Ambiguous change request
- **WHEN** the user asks to change a quantity but the item is not clear
- **THEN** the agent asks which cart item should be changed

### Requirement: Agent removes cart items
The agent SHALL let the user remove an item from the cart.

#### Scenario: Remove existing item
- **WHEN** the cart contains "Маргарита"
- **AND** the user asks to remove "Маргарита"
- **THEN** the cart no longer contains item id `pz1`

#### Scenario: Remove one of multiple items
- **WHEN** the cart contains "Маргарита" and "Coca-Cola 0.5л"
- **AND** the user asks to remove "Маргарита"
- **THEN** the cart still contains "Coca-Cola 0.5л"

#### Scenario: Remove missing item
- **WHEN** the user asks to remove an item that is not in the cart
- **THEN** the agent briefly says that item is not in the cart

#### Scenario: Ambiguous remove request
- **WHEN** the user asks to remove an item but the item is not clear
- **THEN** the agent asks which cart item should be removed

### Requirement: Agent blocks unavailable items
The agent SHALL NOT add unavailable menu items to the cart.

#### Scenario: Unavailable item is rejected
- **WHEN** the user asks to add "Гавайська"
- **THEN** the agent resolves "Гавайська" through fake API menu data
- **AND** the agent detects that returned `available` is false
- **AND** the agent does not add item id `pz4` to the cart

#### Scenario: Unavailable item response
- **WHEN** the user tries to add an unavailable item
- **THEN** the agent briefly says in Ukrainian that the item is currently unavailable and may offer to show available items

### Requirement: Agent blocks order creation without required data
The agent SHALL NOT call the create order tool unless the cart and all required customer data are present.

#### Scenario: Empty cart blocks order creation
- **WHEN** the user asks to place an order with an empty cart
- **THEN** the agent does not call the create order tool and asks what the user wants to add

#### Scenario: Missing customer name blocks order creation
- **WHEN** the cart has at least one available item
- **AND** the customer name is missing
- **THEN** the agent does not call the create order tool and asks for the customer name

#### Scenario: Missing phone blocks order creation
- **WHEN** the cart has at least one available item
- **AND** the phone is missing
- **THEN** the agent does not call the create order tool and asks for the phone

#### Scenario: Missing delivery address blocks order creation
- **WHEN** the cart has at least one available item
- **AND** the delivery address is missing
- **THEN** the agent does not call the create order tool and asks for the delivery address

#### Scenario: Complete required data allows confirmation step
- **WHEN** the cart has at least one available item
- **AND** customer name, phone, and delivery address are present
- **THEN** the agent summarizes the cart and customer data and asks for confirmation before any create order call

### Requirement: Agent creates orders from cart only after confirmation
The agent SHALL call the create order tool only after the user confirms a summary built from the current cart and required customer data.

#### Scenario: Confirmation pending
- **WHEN** the agent has summarized the cart and customer data
- **AND** the user has not confirmed
- **THEN** the agent does not call the create order tool

#### Scenario: Confirmed cart creates order
- **WHEN** the user confirms the summarized cart and required customer data
- **THEN** the agent calls the create order tool with cart item ids and quantities, customer name, phone, and delivery address

#### Scenario: Cart changes reset confirmation
- **WHEN** the user changes or removes a cart item after a summary was confirmed or requested
- **THEN** the agent requires a new summary and confirmation before calling the create order tool

### Requirement: Agent uses concise Ukrainian cart responses
The agent SHALL keep cart responses short, natural for voice, in Ukrainian, and without Markdown.

#### Scenario: Cart update response style
- **WHEN** the agent confirms an add, change, or remove action
- **THEN** the response is short, in Ukrainian, and contains no Markdown

#### Scenario: Cart summary values are grounded
- **WHEN** the agent summarizes the cart
- **THEN** item names, quantities, prices, and totals are derived from fake API tool results and cart state only
