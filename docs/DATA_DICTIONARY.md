# Data dictionary

The supplied CSV has 37 named fields. The following schema is case-sensitive.

| Field | Type | Description |
| --- | --- | --- |
| Age | Category | Age group; inconsistent separator encoding |
| Gender | Category | Self-reported gender category |
| Level of Study | Category | Education level |
| Academic Program | Category | Academic discipline |
| Year of Study | Category | Year group |
| Blockchain Knowledge | Category | Prior knowledge, Yes/No |
| Understanding of IoT | Ordered category | Very Poor, Poor, Fair, Good, Very Good |
| SA1–SA5 | Integer 1–5 | Awareness items |
| PEU1–PEU5 | Integer 1–5 | Ease-of-use items |
| PSB1–PSB5 | Integer 1–5 | Security-benefit items |
| PU1–PU5 | Integer 1–5 | Usefulness items |
| ACC1–ACC5 | Integer 1–5 | Acceptance items |
| SA, PEU, PSB, PU, ACC | Decimal 1–5 | Mean of the associated five items |

The questionnaire defines 1 as strongly disagree, 2 disagree, 3 neutral, 4 agree, and 5 strongly agree. All five stored score columns match their item means in the provided CSV. No reverse scoring has been inferred.

## Normalization

For a derived local analysis copy only, map 18?21 to 18-21, 22?25 to 22-25 and 26?30 to 26-30. Preserve original raw data. Do not silently merge other categories or infer missing demographic labels. Validation should reject invalid item ranges, missing fields and inconsistent stored scores.

## Privacy

Individual responses and combinations of demographic variables may permit re-identification. Public reporting should use aggregate construct results and appropriately grouped demographic summaries; avoid small cells and fine-grained cross-tabulations. Synthetic fixtures must be labeled as such.
