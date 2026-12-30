# Success outcomes and measurement contract

**Business decision:** Choose whether to retain manual entry, use OCR as an assisted draft, or run a supervised pilot for selected fields. Never recommend unattended posting.

**Tested scope:** 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.

| Metric | Formula / interpretation | Success target or reporting obligation |
|---|---|---|
| K1 — Normalised field accuracy | Correct populated truth fields / all populated truth fields, including abstentions as misses; show count by field. | Report baseline and improved; ≥85% overall is the proposed pilot target, not mandatory model achievement. |
| K2 — Complete-record accuracy | Documents with all applicable fields correctly extracted / evaluated documents. | Report both; no passing by omitting hard fields. |
| K3 — Review rate | Flagged documents / all evaluated documents; show error rate among unflagged documents. | Report both coverage and residual error; no invalid date or numeric parse accepted. |
| K4 — Field validity / traceability | Rows with source ID, valid parsed or explicit null fields and review status / all output rows. | 100% on test set. |

## Worked calculation (illustrative only)
If 72 of 80 populated truth fields match, K1=90%; 6 of 20 documents flagged =30% review rate. Missing truth is reported separately, while a known truth with blank prediction counts as a miss. These numbers are illustrative.

## Completion versus usefulness
Hard gates: source rights/provenance, required outputs, no fabricated results, test integrity, correct calculations, reproducibility and business recommendation. Proposed prototype performance targets (accuracy, coverage, forecast improvement) test a hypothesis; a miss requires a candid documented outcome, not a manipulated result. No claim of production performance or savings without measured evidence.

Record each K1–K4 in `outputs/metrics.csv` or equivalent with metric_id, scope, method, numerator, denominator, value, unit, target, status, evidence_path. Use blank/NA only where a ratio is undefined or a metric unsupported; state reason. Do not count unavailable data as zero.