## Context

Phase 2 defines the fake API tool integration. Phase 3 assumes those tools exist and focuses on the agent's menu conversation behavior: users ask short natural Ukrainian questions, sometimes with a category, sometimes with an item name, and sometimes as follow-ups such as "скільки коштує?" or "є в наявності?".

The source of truth remains `fake_api.py`. The menu currently includes three categories (`pizza`, `drinks`, `desserts`) with Ukrainian aliases supported by `get_menu`, and item details are available only by item id through `get_item_details`.

## Goals / Non-Goals

**Goals:**

- Make "покажи меню" return a concise full-menu answer grounded in `get_menu`.
- Make "покажи піцу / напої / десерти" return concise category answers grounded in `get_menu(category)`.
- Resolve item-name questions such as "що входить у Маргариту?" to a menu item id, then call `get_item_details`.
- Answer price and availability questions from the currently discussed item when context is clear.
- Ask a short clarification when price or availability context is missing or ambiguous.
- Keep all responses short, spoken Ukrainian, and free of Markdown.

**Non-Goals:**

- No menu data changes.
- No fuzzy matching beyond names and aliases already present in fake API results unless implementation can keep it deterministic and grounded.
- No ordering flow changes; order creation remains Phase 2/other phase behavior.
- No persistence of conversation state outside the running agent session.

## Decisions

1. Resolve item names through menu data before details lookup.

   Rationale: `get_item_details` requires an item id, while users naturally say item names. The agent should first obtain or reuse menu data, match the spoken item name to a returned menu entry, and only then request details by id.

   Alternative considered: call details with a guessed id. This is brittle and can invent mappings.

2. Track the last clearly discussed menu item within the conversation.

   Rationale: Follow-ups like "скільки коштує?" and "є в наявності?" often omit the item name. The agent needs a small conversational memory of the latest unambiguous item so it can answer naturally without re-asking.

   Alternative considered: always ask the user to repeat the item. That is safe but produces a poor voice flow.

3. Prefer concise summaries over exhaustive structured output.

   Rationale: Voice users need short answers. Full menu and category answers may list item names with prices, but should avoid Markdown bullets, tables, ids, JSON, or long descriptions unless asked for details.

   Alternative considered: read every field from tool results. That is grounded but too verbose for voice.

4. Ask clarification when an item cannot be resolved.

   Rationale: The agent must not invent details, prices, or availability. If the item name is missing, unknown, or ambiguous, the correct behavior is a short Ukrainian clarification.

   Alternative considered: answer from model memory. This violates the grounding requirement.

## Risks / Trade-offs

- Ambiguous spoken item names -> Mitigation: ask which item the user means and offer grounded names from menu results.
- Long full-menu response -> Mitigation: keep each item compact as name plus price and availability only when useful.
- Follow-up uses stale context -> Mitigation: only use the last clearly discussed item; otherwise ask a clarification.
- Tool integration from Phase 2 is not implemented yet -> Mitigation: keep Phase 3 artifacts separate and list Phase 2 as a prerequisite in implementation tasks.
