## Context

The project now has implementation phases for tools, menu/details, cart, checkout, status, conversation polish, error handling, and reviewer documentation. Phase 10 is the final QA phase: it should prove the assignment requirements are satisfied with a compact set of deterministic local checks plus one manual voice smoke test.

The goal is not to introduce a heavy test framework or new runtime behavior. The QA should reuse existing verification scripts and add only small, targeted checks where coverage is missing.

## Goals / Non-Goals

**Goals:**

- Verify menu and category behavior.
- Verify item details behavior.
- Verify create-order behavior, including required fields and confirmation timing.
- Verify order status behavior.
- Verify voice smoke flow in LiveKit.
- Verify user-facing responses are Ukrainian, short, and without Markdown.
- Verify tools are invoked at the correct moment with grounded arguments.

**Non-Goals:**

- No new product behavior.
- No broad refactor or framework migration.
- No full automated LiveKit/OpenAI end-to-end test unless credentials and a stable test room are available.
- No production-grade CI pipeline beyond simple local commands.

## Decisions

1. Prefer deterministic local QA for business logic and tool timing.

   Rationale: Local scripts can verify fake API grounding, cart/checkout state, and create-order gating without LiveKit or OpenAI credentials.

   Alternative considered: rely only on manual voice testing. That is too easy to miss regressions.

2. Keep voice QA as a documented smoke test.

   Rationale: LiveKit/OpenAI voice behavior depends on external credentials and network. A manual smoke checklist is enough for this sandbox assignment.

   Alternative considered: automate full voice QA. That adds complexity beyond the assignment.

3. Validate tool timing with instrumentation or test doubles.

   Rationale: The key risk is not just tool output, but calling tools too early or skipping required tools. Tests should assert when `get_menu`, `get_item_details`, `create_order`, and `get_order_status` are expected or forbidden.

   Alternative considered: infer timing from final responses. That is weaker and can miss incorrect internal behavior.

4. Keep QA commands reviewer-friendly.

   Rationale: Reviewers should run a small number of documented commands and understand what passed.

   Alternative considered: many phase-specific scripts with unclear ordering. That makes final verification harder.

## Risks / Trade-offs

- Local checks do not prove Realtime model behavior -> Mitigation: pair them with a manual voice smoke test.
- Tool timing is hard to observe in live model runs -> Mitigation: use deterministic helper-level checks or test doubles where possible.
- QA script can grow into a parallel implementation -> Mitigation: keep assertions focused on public helpers/tools and documented scenarios.
