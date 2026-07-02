## Why

After tools are available, the next risk is conversational stability: common menu questions must reliably call the right tool, resolve item names, and answer with the right amount of detail for voice. Phase 3 focuses on the menu and item-details flow so users can ask natural Ukrainian questions without the agent inventing data or producing long formatted output.

## What Changes

- Add stable menu flows for "покажи меню" and category requests for pizza, drinks, and desserts.
- Add item-name resolution for questions like "що входить у Маргариту?" using fake API results.
- Add follow-up handling for price and availability questions such as "скільки коштує?" and "є в наявності?".
- Require short Ukrainian voice-friendly answers without Markdown for all menu and item-detail responses.
- Add verification scenarios for menu, category, item composition, price, availability, unknown item, and ambiguous follow-up cases.

## Capabilities

### New Capabilities

- `menu-item-details-flow`: Conversation behavior for stable menu browsing, item detail lookup, price answers, availability answers, and concise Ukrainian voice output grounded in fake API tool results.

### Modified Capabilities

- None.

## Impact

- Affected code: agent prompt/instructions, any menu-response helpers, any item-name resolution helpers, and local/manual verification scripts for menu flows.
- Affected APIs: uses the fake API tools from Phase 2; `fake_api.py` menu data remains unchanged.
- Dependencies: Phase 3 assumes Phase 2 function-calling tools are implemented and registered.
