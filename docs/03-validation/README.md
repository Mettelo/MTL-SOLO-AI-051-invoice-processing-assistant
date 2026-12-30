# Validation and assurance

Run all tests in [acceptance criteria](../../project/ACCEPTANCE_CRITERIA.md), complete `test_results.csv` with actual results, and attach independently calculated evidence. Record evaluator, timestamp, environment, defects and retests. Do not convert NOT RUN to PASS without proof.

| Test ID | Procedure | Expected observable result |
|---|---|---|
| T1 Split integrity | Intersect underlying IDs between train/dev and test. | Zero overlap; each evaluated source maps to one group. |
| T2 Invalid values | Fixture `2026-02-30`, `ABC` amount and missing invoice ref. | Null/invalid with explicit reason and review=true; no forced values. |
| T3 Ground-truth check | Manually compare 5 held-out field values against labels and originals. | Independent comparison agrees with reported matches; disagreements documented. |
| T4 Robustness | Compare two available quality variants of at least 5 same-document IDs, outside primary count. | Report per-variant accuracy without counting duplicates as independent; if absent mark blocked with evidence. |
| T5 Clean rerun | Run extraction and scoring from frozen test manifest. | Same test IDs and deterministic metrics; model variation documented. |

Report K1–K4 per [success metrics](../../project/SUCCESS_METRICS.md).