# MTL-SOLO-AI-051 — AI Invoice Processing Assistant

**Mettelo Solo Project** | Artificial Intelligence | Intermediate | 7–10 days | 1 participant

## Challenge
Incoming supplier invoices arrive in several layouts and image-quality conditions. Staff retype key fields into an invoice register before approval. Errors require manual correction and delay processing. The supervisor wants a small, auditable extraction prototype—not automatic payment approval.

Extract four invoice fields from scanned documents and flag uncertain or invalid values for human review.

## Business decision
Can the prototype reliably reduce manual transcription for the selected document sample, and which fields still need human review?

## Commissioned decision and success outcomes
Choose whether to retain manual entry, use OCR as an assisted draft, or run a supervised pilot for selected fields. Never recommend unattended posting.

**Bounded delivery:** 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.

| Metric | Formula / interpretation | Success target or reporting obligation |
|---|---|---|
| K1 — Normalised field accuracy | Correct populated truth fields / all populated truth fields, including abstentions as misses; show count by field. | Report baseline and improved; ≥85% overall is the proposed pilot target, not mandatory model achievement. |
| K2 — Complete-record accuracy | Documents with all applicable fields correctly extracted / evaluated documents. | Report both; no passing by omitting hard fields. |
| K3 — Review rate | Flagged documents / all evaluated documents; show error rate among unflagged documents. | Report both coverage and residual error; no invalid date or numeric parse accepted. |
| K4 — Field validity / traceability | Rows with source ID, valid parsed or explicit null fields and review status / all output rows. | 100% on test set. |

These are assignment-level evidence requirements and illustrative pilot targets, not promised performance. The success of the submission is shown by reproducible results, executed checks and a justified decision even if a prototype does not exceed its target.

## Core objectives
1. Profile 15 documents and identify the exact annotation keys that correspond to reference, date, supplier and total. Define normalisation rules (dates, decimal amounts, whitespace, missing values).
2. Build a local OCR baseline using Tesseract/PaddleOCR or another free local engine. Extract the four fields with documented rules or lightweight locally runnable AI; output a structured JSON/CSV register.
3. Split by underlying document ID or template group to prevent quality-variant leakage; keep at least 20 distinct documents as untouched test cases. Use quality variants for robustness testing when available.
4. Validate date/amount formats, abstain on missing or ambiguous fields, and mark records needing human review. Never initiate payments or infer missing numbers.
5. Score exact/normalised field match, complete-record accuracy and review rate; compare baseline vs improved extraction, give examples of errors and make a go/no-go recommendation.

## Official / published dataset
[InvoiceOCR-Synth (synthetic invoice/receipt images with ground-truth labels)](https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic)

CC BY 4.0; credit alamgirqazi and the dataset DOI 10.57967/hf/9733; describe modifications. Source images are synthetic, not actual supplier records.

Raw data is sourced from the provider using the acquisition instructions, not bundled in this specification repo. Use the specified manageable subset. Source metadata must be captured before analysis.

## Required artefacts (D1–D6)
- **D1:** `config/split_manifest.csv`, `docs/01-discovery/requirements.md` — frozen IDs, normalisation and sponsor decision.
- **D2:** `src/extract.py` or equivalent, `outputs/invoice_register.csv` — runnable baseline and improved extractor, structured register and error handling.
- **D3:** `evaluation/field_results.csv`, `outputs/metrics.csv` — raw/normalised outputs, per-field accuracy, document accuracy, review rate, error examples.
- **D4:** `docs/03-validation/test_results.csv` — T1–T5 and five independent field-level checks.
- **D5:** `docs/04-handover/recommendation.md` + runbook — 3 error cases, go/rework/pilot judgement, actual measured outcomes.
- **D6:** `submission/FINAL_SUBMISSION.md` and `CONTRIBUTIONS.md` — final commit/tag, all D/AC/T/K evidence, setup commands, reviewer access and assistance declaration.

See [deliverable evidence requirements](project/DELIVERABLES.md).

## Recommended stack
Python, pandas, Hugging Face datasets, Tesseract or another local OCR engine, optional small local model.

The core solution must be achievable without a required paid API, cloud subscription or production deployment. A local/free equivalent is acceptable. Timebox optional extensions; do not expand the scope.

## Start here
- [Business case study](project/BUSINESS_CONTEXT.md)
- [Project brief](project/PROJECT_BRIEF.md)
- [Required deliverables](project/DELIVERABLES.md)
- [Acceptance criteria](project/ACCEPTANCE_CRITERIA.md)
- [Repository structure](project/REPOSITORY_STRUCTURE.md)
- [Data acquisition and source licence](data/README.md)
- [Solo contribution standard](CONTRIBUTIONS.md)
- [Submission guide](submission/SUBMISSION_GUIDE.md)
- [Final submission template](submission/FINAL_SUBMISSION.md)

- [Requirements and traceability](project/REQUIREMENTS_TRACEABILITY.md)
- [Success metrics](project/SUCCESS_METRICS.md)
- [Assessment rubric](project/ASSESSMENT_RUBRIC.md)
- [Local build guide](project/LOCAL_BUILD_GUIDE.md)
- [Data source register](data/SOURCE_REGISTER.md)

## Repository identity

Catalogue ID: `MTL-SOLO-AI-051`. Intended canonical repository name: `MTL-SOLO-AI-051-invoice-processing-assistant`. Until the GitHub repository is renamed, its current URL remains valid.

## Solo submission
This repository is the challenge specification. Create your own delivery repository named `MTL-SOLO-AI-051-<your-handle>` (or equivalent), invite your designated Mettelo reviewer, follow the repository structure, complete the final submission template, tag `v1.0-mettelo-submission`, and submit its URL. Work independently and declare external or AI-assisted contributions. Do not submit credentials or large raw files.

## Scope boundary
No live finance systems, real invoices, payments, vendor validation, fine-tuning or paid API. Synthetic data does not prove real-invoice performance.

---
**Mettelo — Built for What’s Next**
