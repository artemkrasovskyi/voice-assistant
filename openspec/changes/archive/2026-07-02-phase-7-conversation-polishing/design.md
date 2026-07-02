## Context

The agent now has specifications for tool use, menu browsing, cart state, checkout, and order status. Phase 7 applies a cross-flow conversation layer so those capabilities sound natural in a spoken Ukrainian restaurant interaction.

This phase does not change fake API behavior. It constrains how the agent speaks, how much information it gives in one turn, how it asks for missing fields, and how it reacts when the user interrupts or changes their mind.

## Goals / Non-Goals

**Goals:**

- Keep user-facing replies short, Ukrainian, natural for voice, and without Markdown.
- Avoid long enumerations by chunking menus, cart summaries, and status details.
- Ask only for the missing information needed for the current task.
- Handle interruptions by prioritizing the newest user intent.
- Handle changed decisions by updating state and invalidating affected confirmations.
- Preserve grounding: concise responses must still be based on tool results and current conversation state.

**Non-Goals:**

- No new menu, cart, checkout, or status business rules beyond conversational handling.
- No changes to `fake_api.py`.
- No multilingual mode; Ukrainian remains the required user-facing language.
- No UI or transcript formatting feature.

## Decisions

1. Centralize response style in the agent instructions and optional response helpers.

   Rationale: The style constraints apply to every flow. A central policy avoids repeating different wording rules across menu, cart, checkout, and status paths.

   Alternative considered: enforce style separately in each tool wrapper. Tools should return data, not user-facing prose.

2. Use progressive disclosure for long lists.

   Rationale: Voice users cannot easily process long lists. The agent should give a small useful subset and offer to continue when the result set is large.

   Alternative considered: always read the full menu or cart. That is complete but awkward for speech.

3. Ask only for the next missing field.

   Rationale: If the cart and phone are known but address is missing, asking again for cart or phone wastes turns and sounds unnatural.

   Alternative considered: repeat all required fields every time. That is safer but frustrating and redundant.

4. Treat interruptions as intent changes.

   Rationale: In voice, users commonly interrupt while the assistant is listing or confirming. The latest user utterance should take priority, and any stale confirmation or long response should be abandoned.

   Alternative considered: finish the previous scripted flow before handling the interruption. That creates poor turn-taking.

5. Invalidate confirmations when decisions change.

   Rationale: A confirmation applies to a specific cart/customer snapshot. If the user changes item, quantity, address, phone, name, or asks to cancel, the old confirmation must not be reused.

   Alternative considered: preserve confirmation after small changes. That risks submitting an unconfirmed order.

## Risks / Trade-offs

- Too-short answers omit useful context -> Mitigation: include the immediate answer and offer a short follow-up option when more detail exists.
- Chunked menu answer hides some items -> Mitigation: say that more items are available and ask if the user wants to hear more.
- Interruption detection depends on platform events -> Mitigation: implement both prompt-level behavior and deterministic state handling for new user intents that arrive mid-flow.
- Change-of-mind handling can conflict with confirmation flow -> Mitigation: always invalidate affected confirmation state after changes and require a fresh summary.
