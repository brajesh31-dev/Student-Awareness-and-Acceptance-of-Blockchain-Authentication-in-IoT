# Original research source organization

The original archive has five files. All five have been reopened and their sizes and SHA-256 hashes recorded in [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json). The archive CRC check passed. JASP metadata identifies version 0.18.3, archive version 5, and an internal SQLite database, so the JASP file is treated as participant-level material.

## Organized local layout

```text
private-study/
  research/
    manuscript.docx
    instrument/questionnaire.docx
    jasp/analysis.jasp
    results/statistical_report.pdf
  data/private/Survey Data.csv
  SOURCE_MANIFEST.json
```

Use the original Student.zip with the repository helper:

```sh
python scripts/organize_source.py /path/to/Student.zip /path/to/private-study
```

The destination must be a new directory. The helper validates the archive and every file before writing, preserves original bytes and does not extract arbitrary paths. Open the manuscript and questionnaire in Word, the report in a PDF viewer and the JASP project using its original version where practical. Run the local Python analyses using data/private/Survey Data.csv.

## Publication boundary

The original source organization is complete locally. Only the source manifest, independently written documentation and group-level statistics are public. The original manuscript and survey instrument retain their applicable attribution and copyright conditions; the CSV and JASP database retain their privacy and consent requirements. No authorization to publish the five original documents and data files has been established. See [source governance](../docs/SOURCE_AND_DATA_GOVERNANCE.md).

A checksum verifies byte integrity, not authorship, consent or statistical validity.
