# Local build and reproducibility guide

## Recommended workflow
Use the Hugging Face Files tab, freeze the dataset revision and underlying document grouping before extraction. Use `python -m venv .venv`, install tested OCR packages and local OCR backend, capture executable/version, and export select images to local raw storage; preserve original Parquet bytes if obtained. Run baseline, improved extraction and evaluation as separately documented commands. CPU-local OCR is sufficient; an LLM is optional, not required.

## A practical two-week schedule
Day 1–2: verify source terms, record source freeze, profile and approve fixed scope. Day 3–5: implement R2–R3 and verify core artefact. Day 6–8: evaluate/validate T1–T5, reconcile K1–K4; remaining days: fix critical defects, clean rerun and complete sponsor recommendation. No new infrastructure requirements.

## Participant run contract
Record OS, local hardware where relevant, Python/runtime and exact dependency versions after testing (do not fabricate version pins). In your delivery README document exact commands or GUI steps for source acquire/restore, setup, transform/train/load, produce outputs, test/reconcile and reproduce/refresh. If script-based, include a command that runs the core task from the approved input/config and a separate evaluation/check command. Free equivalents allowed if all evidence reproduced.

## Output contract
`outputs/invoice_register.csv`: document_id, method, invoice_reference, invoice_date_iso, supplier_name, total_amount, currency_if_known, review_required, review_reason; null for unknown. `evaluation/field_results.csv`: document_id, quality, field, truth, raw_prediction, normalised_prediction, match, review_required. Do not include labels in model inputs.

## Recovery
Missing input or incompatible schema: fail visibly, record error, recheck source and approved fallback. Do not overwrite raw files. Fix calculation/validation defects and rerun affected output. For model projects do not tune on held-out results; if changes follow review, declare post-test revision and new evaluation as appropriate. Record runtime actually observed, not promised service levels.