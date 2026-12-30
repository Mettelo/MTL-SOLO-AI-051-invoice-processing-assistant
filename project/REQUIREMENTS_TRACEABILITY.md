# Requirements traceability

| Requirement (MUST) | Deliverable | Acceptance gate | Domain test / evidence |
|---|---|---|---|
| R1 Freeze document IDs, source version and separate split lists; group all quality variants by underlying document. | D1 | AC1 | T1 plus observed result |
| R2 Run a local OCR + simple extraction baseline and one improved method (e.g. layout-aware/structured extraction), using identical test documents. | D2 | AC2 | T2 plus observed result |
| R3 Return structured fields and a manual-review flag; preserve raw OCR/prediction separately; reject invalid dates/amounts and unknown fields. | D2 | AC2 | T3 plus observed result |
| R4 Compare raw baseline and improved outputs on ground-truth fields using a frozen normalisation policy; report failures rather than hiding them. | D3 | AC3 | T4 plus observed result |
| R5 Present a 1-page recommendation with measured field quality, review effort proxy and 3 examples. | D5 | AC5 | T5 plus observed result |

D4 must include all T1–T5 executed evidence, D6 indexes final commit and reviewer access. Add any approved deviation and affected metrics, artefacts and tests.