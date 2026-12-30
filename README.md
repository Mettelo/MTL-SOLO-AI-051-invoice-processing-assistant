# MTL-IND-AI-001 — AI Invoice Processing Assistant

**Mettelo Individual Project** | Artificial Intelligence | Intermediate | 7–10 days | 1 participant

## Challenge
Incoming supplier invoices arrive in several layouts and image-quality conditions. Staff retype key fields into an invoice register before approval. Errors require manual correction and delay processing. The supervisor wants a small, auditable extraction prototype—not automatic payment approval.

Extract four invoice fields from scanned documents and flag uncertain or invalid values for human review.

## Business decision
Can the prototype reliably reduce manual transcription for the selected document sample, and which fields still need human review?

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

## Core deliverables
- Structured invoice register with reference, date, supplier, total, review flag and source ID.
- Reproducible extractor plus ground-truth comparison and error analysis.
- One-page accounts-payable handover explaining which fields can be trusted, which require review and why.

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
- [Individual contribution standard](CONTRIBUTIONS.md)
- [Submission guide](submission/SUBMISSION_GUIDE.md)
- [Final submission template](submission/FINAL_SUBMISSION.md)

## Individual submission
This repository is the challenge specification. Create your own delivery repository named `MTL-IND-AI-001-<your-handle>` (or equivalent), invite your designated Mettelo reviewer, follow the repository structure, complete the final submission template, tag `v1.0-mettelo-submission`, and submit its URL. Work independently and declare external or AI-assisted contributions. Do not submit credentials or large raw files.

## Scope boundary
No live finance systems, real invoices, payments, vendor validation, fine-tuning or paid API. Synthetic data does not prove real-invoice performance.

---
**Mettelo — Built for What’s Next**
