## Context

The agent has separate flows for menu, cart, checkout, order status, and conversation polish. Phase 8 adds a resilience layer so simple invalid input and tool failures do not break the dialogue or corrupt state.

The fake API already returns structured failure dictionaries for some expected cases, such as unknown items and unknown orders. Tool exceptions are different: they should be caught at the agent/tool boundary and converted into short user-facing recovery responses while preserving current conversation state.

## Goals / Non-Goals

**Goals:**

- Recover gracefully from unknown categories, unknown dishes, unavailable items, empty required checkout fields, invalid order ids, and tool exceptions.
- Preserve cart and checkout state when recoverable errors occur.
- Avoid calling downstream tools when input is clearly missing or invalid.
- Keep all error responses short, Ukrainian, natural for voice, and without Markdown.
- Continue to ground all factual data in fake API tool results.

**Non-Goals:**

- No new fake API endpoints or persistence.
- No fuzzy matching beyond deterministic safe matching already defined in earlier phases.
- No retry backoff framework; a single friendly retry prompt is enough for this sandbox phase.
- No logging/monitoring product integration, though implementation may log exceptions locally.

## Decisions

1. Separate validation errors from tool failures.

   Rationale: Unknown category, empty phone/address, and invalid order id can be handled before a tool call. Unknown item/order and unavailable item can come from fake API data. Tool exceptions should be caught separately so the assistant does not expose stack traces.

   Alternative considered: let every failure fall through to the model. That can produce invented recovery text and unstable behavior.

2. Preserve state after recoverable errors.

   Rationale: If the user asks for the menu during checkout, enters an empty address, or a status lookup fails, the cart and collected checkout data should not be lost.

   Alternative considered: reset state on error. That is simple but frustrating in voice conversations.

3. Use short recovery prompts.

   Rationale: Error handling should keep the dialogue moving. The assistant should explain the issue briefly and ask only for the missing or corrected information.

   Alternative considered: provide detailed troubleshooting. That is not appropriate for a restaurant voice agent.

4. Treat repeated menu requests during ordering as a temporary side path.

   Rationale: Users often ask to hear the menu again while building an order. The agent should answer the menu request and then allow the user to continue the existing order without clearing cart or checkout data.

   Alternative considered: consider a menu request as cancellation. That would surprise users and lose state.

## Risks / Trade-offs

- Tool exceptions hide useful developer detail -> Mitigation: log the exception for developers while giving the user a simple recovery response.
- Unknown dish might be a speech recognition variant -> Mitigation: ask a concise clarification and optionally offer known nearby/category options only when grounded in menu results.
- Empty field detection may reject unusual but valid values -> Mitigation: only treat blank or whitespace-only phone/address as empty in this phase.
- Menu request during checkout can distract from checkout -> Mitigation: preserve state and resume by asking the next missing checkout/cart question after the menu answer when appropriate.
