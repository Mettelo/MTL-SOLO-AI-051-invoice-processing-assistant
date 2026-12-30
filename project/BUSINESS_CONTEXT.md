# Business Case Study — AI Invoice Processing Assistant

## Setting
Accounts payable supervisor at a fictional SME.

Incoming supplier invoices arrive in several layouts and image-quality conditions. Staff retype key fields into an invoice register before approval. Errors require manual correction and delay processing. The supervisor wants a small, auditable extraction prototype—not automatic payment approval.

The organisation and request are a realistic **fictional assignment**; do not represent it as a commissioned client engagement. The supplied dataset provenance is documented independently.

## Current challenge
Extract four invoice fields from scanned documents and flag uncertain or invalid values for human review.

## Stakeholder request
Can the prototype reliably reduce manual transcription for the selected document sample, and which fields still need human review?

## Evidence required
- Structured invoice register with reference, date, supplier, total, review flag and source ID.
- Reproducible extractor plus ground-truth comparison and error analysis.
- One-page accounts-payable handover explaining which fields can be trusted, which require review and why.

## Business value and constraints
The deliverable must make the stated decision or review possible using traceable evidence. Report measured outcomes of the prototype/analysis, not invented time savings, revenue, adoption or production impact. The stakeholder has asked for a small, single-person proof, not a transformation programme. No required paid tooling.

## Scope exclusions
No live finance systems, real invoices, payments, vendor validation, fine-tuning or paid API. Synthetic data does not prove real-invoice performance.
