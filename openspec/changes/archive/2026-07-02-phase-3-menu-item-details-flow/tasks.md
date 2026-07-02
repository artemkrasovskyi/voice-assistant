## 1. Prerequisites

- [x] 1.1 Confirm Phase 2 fake API tools are implemented and registered before applying Phase 3 behavior.
- [x] 1.2 Identify the current agent prompt and helper modules that control menu, detail, price, and availability responses.

## 2. Menu Flow Behavior

- [x] 2.1 Implement or tune handling for "покажи меню" so it calls the menu tool without a category.
- [x] 2.2 Implement or tune handling for "покажи піцу", "покажи напої", and "покажи десерти" so each calls the menu tool with the correct category.
- [x] 2.3 Format full-menu and category answers as concise Ukrainian speech with names and prices from tool results only.
- [x] 2.4 Add handling for unknown or empty categories with a short Ukrainian clarification.

## 3. Item Detail, Price, and Availability Flow

- [x] 3.1 Resolve spoken item names such as "Маргарита" through fake API menu results before calling item details.
- [x] 3.2 Implement "що входить у Маргариту?" using `get_item_details` for the resolved item id.
- [x] 3.3 Implement price answers for explicit item questions and follow-ups like "скільки коштує?" when a single item is in context.
- [x] 3.4 Implement availability answers for explicit item questions and follow-ups like "є в наявності?" when a single item is in context.
- [x] 3.5 Ask a short Ukrainian clarification when item, price, or availability context is missing or ambiguous.

## 4. Verification

- [x] 4.1 Add deterministic local checks for full menu, pizza, drinks, desserts, Маргарита details, price follow-up, availability follow-up, unavailable Гавайська, unknown item, and missing-context clarification.
- [x] 4.2 Verify responses contain no Markdown, JSON, item ids, invented menu items, invented prices, or invented availability values.
- [x] 4.3 Document manual voice checks for the exact user phrases in the Phase 3 spec.

## 5. Validation

- [x] 5.1 Run the local Phase 3 verification checks.
- [x] 5.2 Run `openspec validate --all --strict --no-interactive`.
