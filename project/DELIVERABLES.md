# Required Deliverables

## D1 — Source assessment and problem framing
Complete `docs/01-discovery/README.md` with the problem, stakeholder decision, source provenance, grain, selected scope, field mapping, baseline/metrics and assumptions. Record source snapshot and licence in `data/metadata/SOURCE_MANIFEST.md`.

## D2 — Core implementation
- **D2.1:** Structured invoice register with reference, date, supplier, total, review flag and source ID.
- **D2.2:** Reproducible extractor plus ground-truth comparison and error analysis.
- **D2.3:** One-page accounts-payable handover explaining which fields can be trusted, which require review and why.

Implementation files go in `src/`, `analysis/` or `outputs/` as appropriate. Preserve reproducible setup/run instructions and configuration in `docs/02-implementation/README.md`. Do not provide screenshots alone where executable code or an editable BI file is relevant.

## D3 — Testing, validation and evidence
- Test split contains no duplicate underlying documents or variants shared with development.
- Predicted fields are compared with the published ground truth; no forced guesses for missing fields.
- At least 20 distinct held-out invoices evaluated; report per-field and complete-record accuracy with denominators.
- Invalid amounts/dates trigger review and all records trace back to the document ID.

Place test code or validation queries in `tests/` where appropriate. Document checks, expected vs actual results, pass/fail status, evidence links and limitations in `docs/03-validation/README.md`. Never fabricate results.

## D4 — Handover and decision recommendation
Summarise the answer to: Can the prototype reliably reduce manual transcription for the selected document sample, and which fields still need human review?

Provide a concise decision-focused handover in `docs/04-handover/README.md`: 2–3 supported findings, actions/next questions, known risks, setup and reproducibility instructions. For BI include the native report file if shareable and screenshots/export; for engineering and AI include runnable code and evaluation outputs.

## D5 — Final individual submission
Complete `submission/FINAL_SUBMISSION.md`, record meaningful Git history and tag the delivered version. Submit the repository URL with reviewer access.
