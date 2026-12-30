# Data Sources and Acquisition

**Start with [Download and access guide](DOWNLOAD_GUIDE.md).** It contains direct/alternative source links and the data readiness gate.


## Required dataset
**InvoiceOCR-Synth (synthetic invoice/receipt images with ground-truth labels)**

https://huggingface.co/datasets/alamgirqazi/invoice-ocr-synthetic

## Acquisition steps
Use the bounded streaming helper `python data/download_invoice_sample.py --count 60 --seed 42` (run from project root); see the download guide. Full Parquet shards are optional. The Parquet records include images, quality variants and 32 annotation fields. Filter invoice types if identifiable; inspect the label schema and document mapping. Select 60–120 distinct underlying documents (not variants of the same document across splits), with a fixed seed; record selected IDs and conditions.

1. Record publisher, exact selected dataset/file/version URL and date of access before processing.
2. Preserve the source file locally in `data/raw/`; inspect the original headers and source notes. For generated sample data retain version/seed/configuration. Record file size and SHA-256 where practical.
3. Record the fixed scope/subset, data grain, field mapping and actual rows retained. Save derived or cleaned records to `data/processed/`; use relative/configurable paths.
4. Complete the [source manifest](metadata/SOURCE_MANIFEST.md) and data dictionary. If the official download changes or necessary fields are unavailable, stop and report it before using an alternative; use only documented fallback options in the brief.

## Key fields and grain
Document/image identifier; image; quality/variant; invoice reference, invoice date, supplier name, total amount (map to actual annotation columns; distinguish invoice vs receipt; only choose fields confirmed populated).

## Licence and attribution
CC BY 4.0; credit alamgirqazi and the dataset DOI 10.57967/hf/9733; describe modifications. Source images are synthetic, not actual supplier records.

For CC BY 4.0 information see https://creativecommons.org/licenses/by/4.0/. For OGL see https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/. Record any asset-specific exception and keep upstream notices if redistribution is permitted. Source-link access is used by default: this specification does not mirror raw data, and does not give permission to redistribute files beyond their upstream licences. No personal/confidential data may be added; no re-identification. Keep business context clearly labelled as fictional.

## Data handling
Do not commit bulk source data, model weights, secrets or personal information. Record acquisition and transformation commands. Preserve source codes and note missingness, revisions, measurement definition, sampling and limitations. A small derived aggregate may be included if licence and privacy checks permit it.


## Source freeze and data quality checkpoint
Read [source register](SOURCE_REGISTER.md) before acquisition. Record exact URI/version, bytes/hash, file/member name, observed schema/rows and licence notices. Complete field mapping and freeze project scope before analysis. No raw files are bundled by this master.


## Practical first steps

Follow the [main README's dataset instructions](../README.md#2-start-here-get-the-data) and the [guided walkthrough](../project/GETTING_STARTED.md#milestone-1--first-working-session-3090-minutes-excluding-large-downloadsinstallation) for the exact publisher navigation, file selection and first inspection. Record observed source version before work. Provider-listed links may change; large downloads have not been executed as part of this specification update.
