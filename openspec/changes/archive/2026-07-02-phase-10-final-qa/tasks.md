## 1. QA Inventory

- [x] 1.1 Review existing verification scripts and map them to menu, details, cart, checkout, create-order, and status coverage.
- [x] 1.2 Identify the smallest missing checks needed to satisfy the Phase 10 spec.
- [x] 1.3 Avoid introducing a new heavy test framework unless existing scripts cannot cover the requirement.

## 2. Deterministic Local QA

- [x] 2.1 Add or update a final QA command or script that runs menu checks for full menu, pizza, drinks, desserts, and unknown category.
- [x] 2.2 Add or update details checks for "Маргарита" and unknown dish behavior.
- [x] 2.3 Add or update create-order checks for success, required-field blocking, confirmation gate, and unavailable item blocking.
- [x] 2.4 Add or update status checks for `ORD-101`, `ORD-102`, unknown valid order id, and malformed order id.
- [x] 2.5 Add checks that representative user-facing responses contain no Markdown, JSON, raw tool names, or internal field names.
- [x] 2.6 Add tool timing checks that verify `get_menu`, `get_item_details`, `get_order_status`, and `create_order` are called only at the expected moments.

## 3. Voice Smoke QA

- [x] 3.1 Document or update a manual voice smoke checklist in README or a QA note.
- [x] 3.2 Include smoke prompts for menu, item details, cart/order checkout, and order status.
- [x] 3.3 Include expected voice style: Ukrainian, short replies, and no Markdown.
- [x] 3.4 Include expected tool timing checks for voice smoke, especially that `create_order` happens only after confirmation.

## 4. Final Verification

- [x] 4.1 Run all documented local verification commands.
- [x] 4.2 Run the final QA command or checklist.
- [x] 4.3 Run `openspec validate --all --strict --no-interactive`.
- [x] 4.4 Record any manual voice smoke limitations if LiveKit/OpenAI credentials are unavailable.
