# menu-item-details-flow Specification

## Purpose
Defines requirements for the agent's menu browsing and item-detail conversation flow: reliable full-menu and category answers, item-name resolution before detail lookup, price/availability follow-up handling for the last discussed item, and short Ukrainian voice formatting grounded in fake API tool results.

## Requirements

### Requirement: Agent shows the full menu
The agent SHALL answer full-menu requests by calling the menu tool without a category and speaking only menu items and prices returned by fake API results.

#### Scenario: User asks to show menu
- **WHEN** the user says "покажи меню"
- **THEN** the agent calls the menu tool without `category`
- **AND** the agent answers in Ukrainian with returned item names and prices only

#### Scenario: Full menu answer is concise
- **WHEN** the agent answers a full-menu request
- **THEN** the answer is short enough for voice and does not include item ids, JSON, tables, Markdown, or invented descriptions

### Requirement: Agent shows category menus
The agent SHALL answer category menu requests for pizza, drinks, and desserts by calling the menu tool with the requested category and speaking only returned items and prices.

#### Scenario: User asks for pizza
- **WHEN** the user says "покажи піцу"
- **THEN** the agent calls the menu tool with a pizza category value accepted by fake API
- **AND** the agent answers with only returned pizza names and prices

#### Scenario: User asks for drinks
- **WHEN** the user says "покажи напої"
- **THEN** the agent calls the menu tool with a drinks category value accepted by fake API
- **AND** the agent answers with only returned drink names and prices

#### Scenario: User asks for desserts
- **WHEN** the user says "покажи десерти"
- **THEN** the agent calls the menu tool with a desserts category value accepted by fake API
- **AND** the agent answers with only returned dessert names and prices

#### Scenario: Unknown category
- **WHEN** the user asks for a category that returns no items
- **THEN** the agent briefly says in Ukrainian that it did not find that category and offers to show pizza, drinks, or desserts

### Requirement: Agent explains item composition
The agent SHALL answer composition questions by resolving the item name from fake API menu results and calling the item details tool with the resolved item id.

#### Scenario: User asks what is in Marharyta
- **WHEN** the user says "що входить у Маргариту?"
- **THEN** the agent resolves "Маргарита" to the fake API item id `pz1`
- **AND** the agent calls the item details tool with `item_id` `pz1`
- **AND** the agent answers with the returned description

#### Scenario: Item detail includes size when useful
- **WHEN** the item details tool returns a non-empty `size_cm`
- **THEN** the agent may include the returned size in the spoken answer without changing the value

#### Scenario: Unknown item composition
- **WHEN** the user asks what is in an item that cannot be resolved from fake API menu results
- **THEN** the agent asks a short Ukrainian clarification and does not invent ingredients

### Requirement: Agent answers item price questions
The agent SHALL answer price questions from fake API results for the explicitly named or most recently discussed unambiguous menu item.

#### Scenario: User asks price with item name
- **WHEN** the user asks how much "Маргарита" costs
- **THEN** the agent resolves "Маргарита" to the fake API item id `pz1`
- **AND** the agent answers with the returned price `189`

#### Scenario: User asks follow-up price
- **WHEN** the latest clearly discussed item is "Маргарита"
- **AND** the user says "скільки коштує?"
- **THEN** the agent answers with the fake API price for "Маргарита"

#### Scenario: Price context is missing
- **WHEN** the user says "скільки коштує?" and no unambiguous item is in context
- **THEN** the agent asks which item the user means before giving a price

### Requirement: Agent answers item availability questions
The agent SHALL answer availability questions from fake API results for the explicitly named or most recently discussed unambiguous menu item.

#### Scenario: User asks availability with item name
- **WHEN** the user asks whether "Маргарита" is available
- **THEN** the agent resolves "Маргарита" to the fake API item id `pz1`
- **AND** the agent answers using the returned `available` value

#### Scenario: User asks follow-up availability
- **WHEN** the latest clearly discussed item is "Маргарита"
- **AND** the user says "є в наявності?"
- **THEN** the agent answers using the fake API availability for "Маргарита"

#### Scenario: Unavailable item answer
- **WHEN** the user asks whether "Гавайська" is available
- **THEN** the agent resolves "Гавайська" to the fake API item id `pz4`
- **AND** the agent answers that it is currently unavailable because the returned `available` value is false

#### Scenario: Availability context is missing
- **WHEN** the user says "є в наявності?" and no unambiguous item is in context
- **THEN** the agent asks which item the user means before giving availability

### Requirement: Agent uses short Ukrainian voice formatting
The agent SHALL keep menu and item-detail responses short, natural for speech, in Ukrainian, and without Markdown.

#### Scenario: No Markdown in menu flow
- **WHEN** the agent answers any menu, category, item detail, price, or availability request
- **THEN** the response contains no Markdown bullets, headings, tables, code formatting, JSON, or link formatting

#### Scenario: Ukrainian voice style
- **WHEN** the agent answers any menu, category, item detail, price, or availability request
- **THEN** the response is in Ukrainian and uses short spoken phrasing

#### Scenario: Grounded values only
- **WHEN** the agent states a menu item, ingredient description, size, price, or availability
- **THEN** that value matches the latest fake API tool result used for the answer
