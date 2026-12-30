# Implementation and output contract

`src/extract.py` or equivalent, `outputs/invoice_register.csv` — runnable baseline and improved extractor, structured register and error handling.

`outputs/invoice_register.csv`: document_id, method, invoice_reference, invoice_date_iso, supplier_name, total_amount, currency_if_known, review_required, review_reason; null for unknown. `evaluation/field_results.csv`: document_id, quality, field, truth, raw_prediction, normalised_prediction, match, review_required. Do not include labels in model inputs.

Record exact runnable commands or report refresh instructions, tested versions, inputs, method, output lineage and any deviations. All paths refer to the participant's delivery repository.