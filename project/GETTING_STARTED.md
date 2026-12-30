# Getting started — AI Invoice Processing Assistant

This guide is designed for a participant who has completed a course or bootcamp and is starting their first independently delivered professional project. It provides a path, not a completed solution.

## Before you start

- Read the [main README](../README.md) and [business case](BUSINESS_CONTEXT.md).
- Basic prerequisites: familiarity with files, Git/GitHub, and the tools named below. It is fine to learn one unfamiliar tool during the assignment.
- Create your own delivery repository; preserve the specification and document the master commit you used. Keep data local and never publish secrets.
- Python with `datasets`, pandas and a locally installed OCR engine; check it with `tesseract --version` if using Tesseract. The Python package alone does not install the OCR executable.
- For Python work, create an isolated environment (`python -m venv .venv`); activate it on your OS, install the packages your chosen method requires and record tested versions in `requirements.txt` or equivalent. For GUI tools, record product/version and save an editable project file.
- Learning references: [Hugging Face datasets quickstart](https://huggingface.co/docs/datasets/quickstart) · [Tesseract documentation](https://tesseract-ocr.github.io/tessdoc/).

## Milestone 1 — First working session (30–90 minutes, excluding large downloads/installation)

1. Open [InvoiceOCR-Synth](https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic). Read the dataset card, then select **Files and versions** to locate the data, or use the Python approach below.
2. Install `datasets` and use:
   ```python
   from datasets import load_dataset
   ds = load_dataset("alamgirqazi/invoice-ocr-synthetic", split="train")
   print(ds.column_names)
   print(ds.features)
   print(ds[0]["file_name"], ds[0]["quality"])
   ```
3. Examine available document types and labels; select invoice records, preferably clean images first. Group quality variants by underlying document ID (inspect `file_name` and confirm the grouping rather than assuming every image is independent). Keep 60–120 unique documents, at least 20 reserved for testing. Record IDs and source revision.

1. Confirm your file can be opened (or queried) and inspect the first few rows or records.
2. Write down the field names, units, source date, data grain and apparent quality issues. Record source provenance in the [data source documentation](../data/README.md).
3. Confirm your first checkpoint: **You can see an invoice image, its ground-truth record, and the four candidate labels; your manifest distinguishes underlying documents from variants.** If this fails, resolve it before building.

## Milestone 2 — Decide the scope and success measures (day 1–2)

Write `docs/01-discovery/requirements.md` in your own repository. In plain language, record the decision, stakeholder, scope, inputs, outputs and how you will verify them.

- Decision: Choose whether to retain manual entry, use OCR as an assisted draft, or run a supervised pilot for selected fields. Never recommend unattended posting.
- Bounded scope: 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.
- Required questions:
  - Which of invoice reference, invoice date, supplier name and total amount are extracted accurately?
  - Does an improved extraction rule outperform the simple OCR baseline on the same unseen invoices?
  - Which documents must still be reviewed by a person, and how often is an unflagged record incorrect?
- Record KPI definitions before analysis, using [success metrics](SUCCESS_METRICS.md). Freeze sample/split choices before scoring where applicable.

## Milestone 3 — Build and investigate (days 2–5, extend within timebox if needed)

### Step 1: Inspect the data
Open 15 development images and compare with their annotations. Map actual label keys to the four required fields; document missing labels and formats.

### Step 2: Create a baseline
Install a local OCR engine; extract text and use simple rules to populate a register. Save the original OCR text separately.

### Step 3: Improve and validate
Try layout-aware or field-specific rules; normalise date and money formats, flag unreadable or invalid values, and never supply invented values.

Save reproducible code, queries or editable report files and intermediate evidence. Keep a short log of decisions and issues; don't copy an existing fully completed solution.

## Milestone 4 — Validate the result (days 5–7)

Freeze the test IDs before tuning. Score field accuracy, whole-record accuracy and review rate; compare the same documents, then test five paired quality variants where available.

Run and record these project-specific checks:

- **T1 Split integrity:** Intersect underlying IDs between train/dev and test. Expected: Zero overlap; each evaluated source maps to one group.
- **T2 Invalid values:** Fixture `2026-02-30`, `ABC` amount and missing invoice ref. Expected: Null/invalid with explicit reason and review=true; no forced values.
- **T3 Ground-truth check:** Manually compare 5 held-out field values against labels and originals. Expected: Independent comparison agrees with reported matches; disagreements documented.
- **T4 Robustness:** Compare two available quality variants of at least 5 same-document IDs, outside primary count. Expected: Report per-variant accuracy without counting duplicates as independent; if absent mark blocked with evidence.
- **T5 Clean rerun:** Run extraction and scoring from frozen test manifest. Expected: Same test IDs and deterministic metrics; model variation documented.

A failure is a finding, not something to hide. Record exact observations, remediation and retest or mark the check blocked with an explanation. Keep source facts, fixtures and assumptions visibly separate.

## Milestone 5 — Communicate and submit (final days)

Show three actual failure examples and decide whether assisted drafting is justified, or manual entry should remain.

- D1: `config/split_manifest.csv`, `docs/01-discovery/requirements.md` — frozen IDs, normalisation and sponsor decision.
- D2: `src/extract.py` or equivalent, `outputs/invoice_register.csv` — runnable baseline and improved extractor, structured register and error handling.
- D3: `evaluation/field_results.csv`, `outputs/metrics.csv` — raw/normalised outputs, per-field accuracy, document accuracy, review rate, error examples.
- D4: `docs/03-validation/test_results.csv` — T1–T5 and five independent field-level checks.
- D5: `docs/04-handover/recommendation.md` + runbook — 3 error cases, go/rework/pilot judgement, actual measured outcomes.
- D6: complete the final submission and contribution record, with reviewer access.

Re-run from your documented setup, confirm links open, and apply the [assessment rubric](ASSESSMENT_RUBRIC.md). Submit following the [submission guide](../submission/SUBMISSION_GUIDE.md).

## Common difficulties

If labels differ, map the real keys rather than inventing column names. If a variant shares a document ID, keep it in the same split. If the dataset does not support a field, document and flag the gap before evaluation.

If a publisher changes a download, document the original link, observed change and approved alternative before continuing. The source links are provider pointers, not a guarantee that every environment can download or restore the data. Do not manufacture missing source records.

## Worked interpretation (illustrative, not project output)

If 72 of 80 populated truth fields match, K1=90%; 6 of 20 documents flagged =30% review rate. Missing truth is reported separately, while a known truth with blank prediction counts as a miss. These numbers are illustrative.

Your submission should contain your own observed values and a clear decision based on them.
