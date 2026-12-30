# Validation tests

Implement or document checks with expected results, actual results and evidence paths:
- Test split contains no duplicate underlying documents or variants shared with development.
- Predicted fields are compared with the published ground truth; no forced guesses for missing fields.
- At least 20 distinct held-out invoices evaluated; report per-field and complete-record accuracy with denominators.
- Invalid amounts/dates trigger review and all records trace back to the document ID.