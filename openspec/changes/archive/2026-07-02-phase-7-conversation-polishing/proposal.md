## Why

The agent can handle the core restaurant tasks, but voice quality depends on concise, natural turn-taking across every flow. Phase 7 defines the conversation polish rules that make the assistant sound natural in Ukrainian, avoid overloading the user, and recover cleanly from interruptions or changed decisions.

## What Changes

- Enforce short Ukrainian voice replies across menu, cart, checkout, and status flows.
- Prohibit Markdown, JSON, tables, headings, and tool/internal formatting in user-facing speech.
- Limit how many menu or cart items are listed in one turn unless the user explicitly asks for more.
- Ask only for missing information instead of repeating already collected data.
- Handle interruptions by stopping the current path and responding to the newest user intent.
- Handle changed decisions by updating conversation state and requiring any affected confirmation to be repeated.

## Capabilities

### New Capabilities

- `conversation-polishing`: Cross-flow voice conversation behavior for concise Ukrainian replies, no Markdown, limited enumeration, minimal clarification, interruption handling, and change-of-mind recovery.

### Modified Capabilities

- None.

## Impact

- Affected code: agent prompt/instructions, response formatting helpers, dialogue state handling, interruption/change-of-mind routing, and verification scripts.
- Affected APIs: no fake API changes; existing tool-grounding rules remain unchanged.
- Dependencies: Phase 7 assumes prior menu, cart, checkout, and order-status flows exist or are being implemented.
