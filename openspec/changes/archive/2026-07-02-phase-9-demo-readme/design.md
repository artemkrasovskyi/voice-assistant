## Context

The repository README currently documents setup and early phase checks, but Phase 9 should make it easy for a reviewer to run and evaluate the finished pizza voice agent. The documentation needs to be concise, accurate, and organized around what a reviewer needs first: prerequisites, environment, install, run, demo scripts, supported commands, architecture, and limitations.

## Goals / Non-Goals

**Goals:**

- Make the README usable as a quick review guide from a clean checkout.
- Document all required environment variables for LiveKit and OpenAI Realtime.
- Provide install, verification, and run commands that match the project.
- Provide demo scenarios covering menu, cart, checkout, order status, error handling, and conversation polish.
- List supported Ukrainian user utterances/commands.
- Explain the architecture in a short section.
- Explain mock API limitations honestly.

**Non-Goals:**

- No new runtime features.
- No generated screenshots or marketing page.
- No full LiveKit account provisioning guide beyond linking what credentials are required.
- No exhaustive internal implementation reference.

## Decisions

1. Put quick start before phase history.

   Rationale: Reviewers need the fastest path to run and verify. Phase history is secondary and can remain later or be summarized.

   Alternative considered: keep chronological phase sections first. That is useful for development context but slower for review.

2. Separate local script verification from LiveKit voice demo.

   Rationale: Some reviewers can run local deterministic checks without credentials, while voice demo needs LiveKit/OpenAI credentials. The README should make that distinction explicit.

   Alternative considered: document only the full voice demo. That makes the project harder to evaluate without external credentials.

3. List supported commands as user-facing Ukrainian examples.

   Rationale: The agent speaks Ukrainian and reviewers need concrete utterances to try, not internal function names.

   Alternative considered: list tool names only. Tool names help architecture but do not guide demo testing.

4. Document mock API limitations near the demo.

   Rationale: Reviewers should know that menu/orders are in-memory and fixed, so they do not expect production persistence, payment, or real delivery status.

   Alternative considered: bury limitations in source comments. That is easy to miss.

## Risks / Trade-offs

- README drifts from code -> Mitigation: Phase 9 tasks include verifying commands and env names against current files.
- Too much README detail -> Mitigation: keep reviewer quick start concise and move long phase history lower or shorten it.
- Demo scenarios become stale -> Mitigation: tie scenarios to supported commands and fake API fixtures such as `ORD-101`, `ORD-102`, and unavailable "Гавайська".
