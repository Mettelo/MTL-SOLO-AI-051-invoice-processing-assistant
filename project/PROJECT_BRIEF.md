# Project Brief — MTL-SOLO-AI-051

## 1. Business context
Incoming supplier invoices arrive in several layouts and image-quality conditions. Staff retype key fields into an invoice register before approval. Errors require manual correction and delay processing. The supervisor wants a small, auditable extraction prototype—not automatic payment approval.

## 2. Problem statement
Extract four invoice fields from scanned documents and flag uncertain or invalid values for human review.

## 3. Primary user and decision
Accounts payable supervisor at a fictional SME.

Can the prototype reliably reduce manual transcription for the selected document sample, and which fields still need human review?

## 4. Commissioned scope and decision
Choose whether to retain manual entry, use OCR as an assisted draft, or run a supervised pilot for selected fields. Never recommend unattended posting.

**Required boundary:** 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.

## 5. Data scope and grain
InvoiceOCR-Synth (synthetic invoice/receipt images with ground-truth labels) — [source](https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic).

Use the dataset card Files tab or `datasets.load_dataset("alamgirqazi/invoice-ocr-synthetic", split="train")`. The Parquet records include images, quality variants and 32 annotation fields. Filter invoice types if identifiable; inspect the label schema and document mapping. Select 60–120 distinct underlying documents (not variants of the same document across splits), with a fixed seed; record selected IDs and conditions.

Document/image identifier; image; quality/variant; invoice reference, invoice date, supplier name, total amount (map to actual annotation columns; distinguish invoice vs receipt; only choose fields confirmed populated).

## 6. Prioritised requirements (R1–R5, all MUST)
- R1 Freeze document IDs, source version and separate split lists; group all quality variants by underlying document.
- R2 Run a local OCR + simple extraction baseline and one improved method (e.g. layout-aware/structured extraction), using identical test documents.
- R3 Return structured fields and a manual-review flag; preserve raw OCR/prediction separately; reject invalid dates/amounts and unknown fields.
- R4 Compare raw baseline and improved outputs on ground-truth fields using a frozen normalisation policy; report failures rather than hiding them.
- R5 Present a 1-page recommendation with measured field quality, review effort proxy and 3 examples.

## 7. Required work
### 1. Work package 1
Profile 15 documents and identify the exact annotation keys that correspond to reference, date, supplier and total. Define normalisation rules (dates, decimal amounts, whitespace, missing values).

### 2. Work package 2
Build a local OCR baseline using Tesseract/PaddleOCR or another free local engine. Extract the four fields with documented rules or lightweight locally runnable AI; output a structured JSON/CSV register.

### 3. Work package 3
Split by underlying document ID or template group to prevent quality-variant leakage; keep at least 20 distinct documents as untouched test cases. Use quality variants for robustness testing when available.

### 4. Work package 4
Validate date/amount formats, abstain on missing or ambiguous fields, and mark records needing human review. Never initiate payments or infer missing numbers.

### 5. Work package 5
Score exact/normalised field match, complete-record accuracy and review rate; compare baseline vs improved extraction, give examples of errors and make a go/no-go recommendation.

## 8. Technology and delivery constraints
Python, pandas, Hugging Face datasets, Tesseract or another local OCR engine, optional small local model. Use free/local tooling for the core. Record versions and local setup instructions, keep raw inputs unchanged, make configuration portable and limit data to the specified scope. Explain any deviations before interpreting results.

## 9. Out of scope
No live finance systems, real invoices, payments, vendor validation, fine-tuning or paid API. Synthetic data does not prove real-invoice performance.

## 10. Definition of success
- Test split contains no duplicate underlying documents or variants shared with development.
- Predicted fields are compared with the published ground truth; no forced guesses for missing fields.
- At least 20 distinct held-out invoices evaluated; report per-field and complete-record accuracy with denominators.
- Invalid amounts/dates trigger review and all records trace back to the document ID.
A new reviewer can follow your instructions to obtain the same permitted data/subset, reproduce the evidence and understand its relevance to the decision. See [acceptance criteria](ACCEPTANCE_CRITERIA.md).

## 11. Artefact / output contract
`outputs/invoice_register.csv`: document_id, method, invoice_reference, invoice_date_iso, supplier_name, total_amount, currency_if_known, review_required, review_reason; null for unknown. `evaluation/field_results.csv`: document_id, quality, field, truth, raw_prediction, normalised_prediction, match, review_required. Do not include labels in model inputs.

## 12. Decision metrics and assurance
| Metric | Formula / interpretation | Success target or reporting obligation |
|---|---|---|
| K1 — Normalised field accuracy | Correct populated truth fields / all populated truth fields, including abstentions as misses; show count by field. | Report baseline and improved; ≥85% overall is the proposed pilot target, not mandatory model achievement. |
| K2 — Complete-record accuracy | Documents with all applicable fields correctly extracted / evaluated documents. | Report both; no passing by omitting hard fields. |
| K3 — Review rate | Flagged documents / all evaluated documents; show error rate among unflagged documents. | Report both coverage and residual error; no invalid date or numeric parse accepted. |
| K4 — Field validity / traceability | Rows with source ID, valid parsed or explicit null fields and review status / all output rows. | 100% on test set. |

Use NOT RUN, PASS, FAIL or BLOCKED. Acceptance gates must pass; model/pilot performance targets are evaluation hypotheses, not guaranteed results. A low score can still demonstrate excellent professional work if the evaluation is rigorous and recommendation is to retain baseline or rework. Never mark a check passed without observed evidence.

See [tests](ACCEPTANCE_CRITERIA.md), [rubric](ASSESSMENT_RUBRIC.md) and [traceability](REQUIREMENTS_TRACEABILITY.md).

## 13. Suggested timeline
Days 1–2: source and discovery; days 3–5: implementation; days 6–8: validation and analysis; remaining time: documentation and submission. Keep total effort within 7–10 days.
