# Discovery and requirements

Extract four invoice fields from scanned documents and flag uncertain or invalid values for human review.

Choose whether to retain manual entry, use OCR as an assisted draft, or run a supervised pilot for selected fields. Never recommend unattended posting.

Record source freeze, exact fields and data grain, declared scope: 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.

- R1 Freeze document IDs, source version and separate split lists; group all quality variants by underlying document.
- R2 Run a local OCR + simple extraction baseline and one improved method (e.g. layout-aware/structured extraction), using identical test documents.
- R3 Return structured fields and a manual-review flag; preserve raw OCR/prediction separately; reject invalid dates/amounts and unknown fields.
- R4 Compare raw baseline and improved outputs on ground-truth fields using a frozen normalisation policy; report failures rather than hiding them.
- R5 Present a 1-page recommendation with measured field quality, review effort proxy and 3 examples.

Deliver D1 with source manifest, requirements and documented assumptions before model or implementation selection.