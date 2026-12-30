# Business Case Study — AI Invoice Processing Assistant

## Simulated commission
Accounts payable supervisor at a fictional SME.

Incoming supplier invoices arrive in several layouts and image-quality conditions. Staff retype key fields into an invoice register before approval. Errors require manual correction and delay processing. The supervisor wants a small, auditable extraction prototype—not automatic payment approval.

**Problem:** Extract four invoice fields from scanned documents and flag uncertain or invalid values for human review.

**Sponsor decision:** Choose whether to retain manual entry, use OCR as an assisted draft, or run a supervised pilot for selected fields. Never recommend unattended posting.

## How the finished work will be used
The sponsor needs evidence to decide, not a generic dashboard, model or prototype demonstration. The project must produce 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. variants are a separate paired robustness study. The reviewer should be able to trace a reported figure or recommendation to an artefact and specific observed data. The case is fictional; the source data is separately identified as public or synthetic by its provider.

## Stakeholder needs and decision boundaries
| Stakeholder (simulated role) | Need | Evidence / guardrail |
|---|---|---|
| Primary user | Clear answer to commissioned problem | D3 outputs and K1–K4 with units, scope and denominators |
| Delivery practitioner (solo participant) | Manageable reproducible workflow | D1–D2 frozen inputs, model/data/code and documented choices |
| Operational sponsor | Actionable evidence and uncertainty | D5 recommendation, one next step and one condition preventing roll-out |
| Mettelo reviewer | Verify quality without relying on screenshots | D4 executed tests and D6 final-commit evidence index |

## Scenario / interpretation example
If 72 of 80 populated truth fields match, K1=90%; 6 of 20 documents flagged =30% review rate. Missing truth is reported separately, while a known truth with blank prediction counts as a miss. These numbers are illustrative.

Illustrative values are not findings and must not enter production data or final results. Use the existing source dataset for analysis; lightweight test fixtures are permitted only to test logic and must be labelled.

## Scope and limits
60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.

No live finance systems, real invoices, payments, vendor validation, fine-tuning or paid API. Synthetic data does not prove real-invoice performance.

No invented client value, financial benefits, deployed impact or business testimonials. State what remains unknown and what evidence would be needed next.