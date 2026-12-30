# Data and resource register

**S1:** InvoiceOCR-Synth (synthetic invoice/receipt images with ground-truth labels)

**Publisher landing page:** https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic

**Verified resource locator / file instructions:** https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic/tree/main — Parquet/files tab; DOI 10.57967/hf/9733; inspect annotation columns. CC BY 4.0 source card. 2,814 image variants reported by viewer, not 2,814 distinct invoices.

**Published rights/attribution:** CC BY 4.0; credit alamgirqazi and the dataset DOI 10.57967/hf/9733; describe modifications. Source images are synthetic, not actual supplier records.

**Required input / bounded scope:** 60–120 unique documents, one canonical image per underlying document per primary evaluation, ≥20 held-out documents, at least 15 development profiles; 4 fields (reference/date/supplier/total), provided the annotation schema supports them. Variants are a separate paired robustness study.

Use the dataset card Files tab or `datasets.load_dataset("alamgirqazi/invoice-ocr-synthetic", split="train")`. The Parquet records include images, quality variants and 32 annotation fields. Filter invoice types if identifiable; inspect the label schema and document mapping. Select 60–120 distinct underlying documents (not variants of the same document across splits), with a fixed seed; record selected IDs and conditions.

## Acquisition control
Master documentation records publisher/resource information, not validation of local bytes. Participant must record resolved file URL or repository revision, actual file size, SHA-256 (archive and extracted member(s) where applicable), retrieval UTC date, encoding/schema, row count, dates, license notice, credit, source selection, and any conflicting terms in [source manifest](metadata/SOURCE_MANIFEST.md). Generated datasets require seed/version and generated file hashes. Use the actual verified upstream terms; do not redistribute if unclear. Third-party licence does not imply endorsement. Raw files should remain local or sourced directly; do not bundle without file-specific licence review.

## Change control
Unexpected source schema, changed bytes or licensing uncertainty: stop, document source/version change and affected outputs; use only stated fallback or obtain approval. No unsupported datasets. Test fixtures may be authored for logic checks and must be labelled; never represent them as observed source rows.

No paid data source is required. Internet may be needed for initial download. Exact source files, permissions and local execution are not yet certified by this register.