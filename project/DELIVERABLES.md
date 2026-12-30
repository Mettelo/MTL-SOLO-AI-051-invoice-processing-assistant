# Required Deliverables — D1–D6

## Mandatory data readiness gate (part of acquisition/discovery deliverable)

Before analysis, include the actual file name(s), source URL/edition, access date, byte size/hash, field mapping, five-row/cell inspection and scope/filter counts in `data/metadata/SOURCE_MANIFEST.md`. Demonstrate the approved source was opened and the required fields exist. Follow [download and access guide](../data/DOWNLOAD_GUIDE.md). If blocked, log the URL, problem and attempted equivalent route and obtain reviewer approval before using a different dataset. No screenshot-only deliverable or fabricated result.


Every output must have an executable or editable artefact where relevant, evidence of the result, date and status. Equivalent formats/paths are accepted only with an explicit mapping in the final evidence index. This is a solo assignment; do not add enterprise or team-sized requirements. No completed values in this master are claimed.

| ID | Required output and minimum contents | Requirement / gate |
|---|---|---|
| D1 | `config/split_manifest.csv`, `docs/01-discovery/requirements.md` — frozen IDs, normalisation and sponsor decision. | R1, AC1 |
| D2 | `src/extract.py` or equivalent, `outputs/invoice_register.csv` — runnable baseline and improved extractor, structured register and error handling. | R2–R3, AC2 |
| D3 | `evaluation/field_results.csv`, `outputs/metrics.csv` — raw/normalised outputs, per-field accuracy, document accuracy, review rate, error examples. | R3–R4, AC3 |
| D4 | `docs/03-validation/test_results.csv` — T1–T5 and five independent field-level checks. | R4, AC4 |
| D5 | `docs/04-handover/recommendation.md` + runbook — 3 error cases, go/rework/pilot judgement, actual measured outcomes. | R5, AC5 |
| D6 | `submission/FINAL_SUBMISSION.md` and `CONTRIBUTIONS.md` — final commit/tag, all D/AC/T/K evidence, setup commands, reviewer access and assistance declaration. | AC6 |

## D1 — Discovery and source freeze
Before implementing, record the problem, R1–R5, decision, exact source/file/version, licence/credit, rights exceptions, scope, grain, data types, missing/suppressed rules, original SHA-256 and count/period, selected fields and predeclared metric or evaluation rules. Provide a source manifest and explain deviations. Do not use undocumented alternative data.

## D2 — Core implementation
`src/extract.py` or equivalent, `outputs/invoice_register.csv` — runnable baseline and improved extractor, structured register and error handling.

`outputs/invoice_register.csv`: document_id, method, invoice_reference, invoice_date_iso, supplier_name, total_amount, currency_if_known, review_required, review_reason; null for unknown. `evaluation/field_results.csv`: document_id, quality, field, truth, raw_prediction, normalised_prediction, match, review_required. Do not include labels in model inputs.

Document actual commands, exact dependency versions, configuration and critical implementation decisions. Keep raw data unchanged. The deliverable must work on normal local equipment and not require paid infrastructure. Include open/refresh instructions for reports.

## D3 — Measurable outputs
`evaluation/field_results.csv`, `outputs/metrics.csv` — raw/normalised outputs, per-field accuracy, document accuracy, review rate, error examples.

| Metric | Formula / interpretation | Success target or reporting obligation |
|---|---|---|
| K1 — Normalised field accuracy | Correct populated truth fields / all populated truth fields, including abstentions as misses; show count by field. | Report baseline and improved; ≥85% overall is the proposed pilot target, not mandatory model achievement. |
| K2 — Complete-record accuracy | Documents with all applicable fields correctly extracted / evaluated documents. | Report both; no passing by omitting hard fields. |
| K3 — Review rate | Flagged documents / all evaluated documents; show error rate among unflagged documents. | Report both coverage and residual error; no invalid date or numeric parse accepted. |
| K4 — Field validity / traceability | Rows with source ID, valid parsed or explicit null fields and review status / all output rows. | 100% on test set. |

Every reported metric must include observed result, unit, scope, denominator where applicable, source/implementation evidence and target status. A screenshot without data lineage and a file with no observed output are insufficient.

## D4 — Validation
Execute T1–T5 in [acceptance criteria](ACCEPTANCE_CRITERIA.md). Use `docs/03-validation/test_results.csv`; fill actual observations, evidence path, status, defect and retest. Include the independent reconciliation specified by the project. Illustrative fixture: If 72 of 80 populated truth fields match, K1=90%; 6 of 20 documents flagged =30% review rate. Missing truth is reported separately, while a known truth with blank prediction counts as a miss. These numbers are illustrative.

## D5 — Sponsor handover
Provide a one-page recommendation (approximately 300–500 words) and runbook: 3 concrete findings with numbers/denominators or verified outputs, decision (Choose whether to retain manual entry, use OCR as an assisted draft, or run a supervised pilot for selected fields. Never recommend unattended posting.), at least 2 next steps, at least 1 risk/unknown preventing a stronger claim, and actual target achievement/miss. If a target fails, recommend rework or retaining the existing process. Optional 3–5 minute walkthrough; not a prerequisite.

## D6 — Submission
Complete the final template with Git commit/tag, exact artefact paths, evidence for each D/AC/T/K identifier, cost, actual contribution and any external/AI assistance. Mettelo reviewer access required. No forced perfection or invented results.
