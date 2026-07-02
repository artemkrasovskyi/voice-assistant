## Why

The final phase should prove the assignment works end to end without adding unnecessary complexity. Phase 10 defines a small QA gate that checks the required menu, details, order creation, status, voice smoke, formatting, and tool-timing behavior.

## What Changes

- Add a final QA checklist or script set for menu behavior.
- Add final checks for item details behavior.
- Add final checks for create-order behavior and confirmation timing.
- Add final checks for order status behavior.
- Add a manual voice smoke test.
- Verify user-facing responses contain no Markdown.
- Verify tools are called only at the correct moment and with grounded arguments.

## Capabilities

### New Capabilities

- `final-qa`: Final acceptance checks for the pizza voice agent against the assignment requirements, including deterministic local checks and a manual voice smoke checklist.

### Modified Capabilities

- None.

## Impact

- Affected files: verification scripts, README/demo checklist, and any lightweight QA documentation.
- Affected runtime: no new feature behavior is intended unless QA exposes a defect that must be fixed.
- Dependencies: assumes previous menu, cart, checkout, order-status, error-handling, and README phases are implemented or ready to verify.
