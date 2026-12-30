# AI Invoice Processing Assistant

**MTL-SOLO-AI-051 · Mettelo Solo Project · Artificial Intelligence · Intermediate · 7–10 days · One participant**

## 1. What you are building

Incoming supplier invoices arrive in several layouts and image-quality conditions. Staff retype key fields into an invoice register before approval. Errors require manual correction and delay processing. The supervisor wants a small, auditable extraction prototype—not automatic payment approval.

Your task: **Extract four invoice fields from scanned documents and flag uncertain or invalid values for human review.**

**Who needs your work?** Accounts payable supervisor at a fictional SME. At the end, your evidence should help them answer: Can the prototype reliably reduce manual transcription for the selected document sample, and which fields still need human review?

This is a bounded, simulated professional assignment using published data. You are not expected to build a production system, and you do not need a team or a paid service.

## 2. Start here: get the data

**Download first:** [Data download and access guide](data/DOWNLOAD_GUIDE.md) — direct file links, alternate publisher routes, exact file choices, large-file handling and first data check.

- [Direct labels only (JSON)](https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic/resolve/main/ground_truth_released.json?download=true)
- [Direct image shard 1 (Parquet)](https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic/resolve/main/data/train-00000-of-00002.parquet?download=true)
- [Direct image shard 2 (Parquet)](https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic/resolve/main/data/train-00001-of-00002.parquet?download=true)

**Use the [bounded streaming helper](data/download_invoice_sample.py) instead of downloading both large Parquet shards.** Install `datasets huggingface_hub pillow pyarrow`, then run `python data/download_invoice_sample.py --count 60 --seed 42` from the repository root. The labels-only file cannot be used for OCR by itself.



**Dataset:** [InvoiceOCR-Synth (synthetic invoice/receipt images with ground-truth labels)](https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic).

1. Open the [download and access guide](data/DOWNLOAD_GUIDE.md) and run the bounded streaming helper, or use the direct Parquet links if a full download is practical.
2. Open a clean PNG and its JSONL annotation; inspect the actual fields and source revision. The script selects 60 eligible distinct invoice IDs and five paired quality variants; it does not perform OCR.
3. Retain at least 20 held-out underlying IDs, with variants grouped together; freeze split before analysis. Record the source revision and acquired count.

**What to look for:** Document/image identifier; image; quality/variant; invoice reference, invoice date, supplier name, total amount (map to actual annotation columns; distinguish invoice vs receipt; only choose fields confirmed populated).

**Data scope:** 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.

**Licence and attribution:** CC BY 4.0; credit alamgirqazi and the dataset DOI 10.57967/hf/9733; describe modifications. Source images are synthetic, not actual supplier records. Record the exact file, version, acquisition date, licence, hash where applicable and original source in your source manifest. Keep raw files locally; do not automatically publish them. See the [data guide](data/README.md) and [source register](data/SOURCE_REGISTER.md).

## 3. Questions your work must answer

1. Which of invoice reference, invoice date, supplier name and total amount are extracted accurately?
2. Does an improved extraction rule outperform the simple OCR baseline on the same unseen invoices?
3. Which documents must still be reviewed by a person, and how often is an unflagged record incorrect?

These questions guide the analysis or build; the final recommendation should answer each with measured evidence, not assumed results.

## 4. How to complete the project

| Stage | What to do |
|---|---|
| 1. Inspect the data | Open 15 development images and compare with their annotations. Map actual label keys to the four required fields; document missing labels and formats. |
| 2. Create a baseline | Install a local OCR engine; extract text and use simple rules to populate a register. Save the original OCR text separately. |
| 3. Improve and validate | Try layout-aware or field-specific rules; normalise date and money formats, flag unreadable or invalid values, and never supply invented values. |
| 4. Evaluate | Freeze the test IDs before tuning. Score field accuracy, whole-record accuracy and review rate; compare the same documents, then test five paired quality variants where available. |
| 5. Recommend | Show three actual failure examples and decide whether assisted drafting is justified, or manual entry should remain. |

**First checkpoint:** You can see an invoice image, its ground-truth record, and the four candidate labels; your manifest distinguishes underlying documents from variants.

**Tools:** Python with `datasets`, pandas and a locally installed OCR engine; check it with `tesseract --version` if using Tesseract. The Python package alone does not install the OCR executable. If you are new to the tools, start with the [guided walkthrough](project/GETTING_STARTED.md), which includes setup, checkpoints and troubleshooting. Learn the relevant concepts using [Hugging Face datasets quickstart](https://huggingface.co/docs/datasets/quickstart) · [Tesseract documentation](https://tesseract-ocr.github.io/tessdoc/).

## 5. What you must submit

- **D1:** `config/split_manifest.csv`, `docs/01-discovery/requirements.md` — frozen IDs, normalisation and sponsor decision.
- **D2:** `src/extract.py` or equivalent, `outputs/invoice_register.csv` — runnable baseline and improved extractor, structured register and error handling.
- **D3:** `evaluation/field_results.csv`, `outputs/metrics.csv` — raw/normalised outputs, per-field accuracy, document accuracy, review rate, error examples.
- **D4:** `docs/03-validation/test_results.csv` — T1–T5 and five independent field-level checks.
- **D5:** `docs/04-handover/recommendation.md` + runbook — 3 error cases, go/rework/pilot judgement, actual measured outcomes.
- **D6:** `submission/FINAL_SUBMISSION.md` and `CONTRIBUTIONS.md` — final commit/tag, evidence links, run instructions and assistance disclosure.

The [deliverables guide](project/DELIVERABLES.md) specifies the contents and evidence required for each deliverable. An editable report or runnable code is required where specified; screenshots alone are not enough.

## 6. How you know you have finished

- Test split contains no duplicate underlying documents or variants shared with development.
- Predicted fields are compared with the published ground truth; no forced guesses for missing fields.
- At least 20 distinct held-out invoices evaluated; report per-field and complete-record accuracy with denominators.
- Invalid amounts/dates trigger review and all records trace back to the document ID.
- All five specified validation tests have recorded results (pass, fail or blocked with evidence).
- All required metrics have measured values and denominators, and the recommendation follows the evidence.
- Another person can reproduce the work from your instructions.

**Metrics to report:** Normalised field accuracy; Complete-record accuracy; Review rate; Field validity / traceability. See [success metrics and targets](project/SUCCESS_METRICS.md) for exact formulas and proposed decision thresholds. A model that misses a proposed target can still be a good submission if evidence is honest and the decision is justified; do not invent results.

**Illustrative example (not actual data):** If 72 of 80 populated truth fields match, K1=90%; 6 of 20 documents flagged =30% review rate. Missing truth is reported separately, while a known truth with blank prediction counts as a miss. These numbers are illustrative.

## 7. Where to find the detailed instructions

| Read when | Document |
|---|---|
| Before you begin | [Guided walkthrough](project/GETTING_STARTED.md) • [Business case study](project/BUSINESS_CONTEXT.md) |
| Planning your work | [Project brief](project/PROJECT_BRIEF.md) • [Requirements and traceability](project/REQUIREMENTS_TRACEABILITY.md) • [Repository structure](project/REPOSITORY_STRUCTURE.md) |
| Building | [Local build guide](project/LOCAL_BUILD_GUIDE.md) • [Deliverables](project/DELIVERABLES.md) |
| Testing your work | [Success metrics](project/SUCCESS_METRICS.md) • [Acceptance criteria](project/ACCEPTANCE_CRITERIA.md) |
| Before submitting | [Assessment rubric](project/ASSESSMENT_RUBRIC.md) • [Submission guide](submission/SUBMISSION_GUIDE.md) |

## 8. Submit your own work

This is the master challenge repository. Create your own delivery repository named `MTL-SOLO-AI-051-<your-handle>` (or equivalent), follow the repository structure, invite your designated Mettelo reviewer, complete the [final submission template](submission/FINAL_SUBMISSION.md), tag `v1.0-mettelo-submission` and submit its URL. Follow the [solo contribution standard](CONTRIBUTIONS.md); declare assistance and do not commit credentials, environments or large raw files.

**Scope boundary:** No live finance systems, real invoices, payments, vendor validation, fine-tuning or paid API. Synthetic data does not prove real-invoice performance.

---
**Mettelo — Built for What’s Next**
