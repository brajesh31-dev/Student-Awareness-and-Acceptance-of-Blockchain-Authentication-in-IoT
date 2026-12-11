# Troubleshooting

| Symptom | Recommended action |
| --- | --- |
| Unexpected survey header | Compare all 37 unique column names with the data dictionary; preserve source bytes. |
| Invalid Likert response | Inspect the authorized local record; do not replace it with fabricated data. |
| Stored score mismatch | Verify item mapping and composite calculation before any documented correction. |
| Undefined alpha or Pearson | Check constant values; null is intentional. |
| Rank-deficient regression | Review construct overlap and model specification; do not delete records to obtain significance. |
| Too many invalid bootstrap samples | Report the failure and assess model stability. |
| Module not found | Activate a Python 3.11 environment and install requirements.txt. |
| Existing output or dist | Choose a new output filename or remove only the generated build directory. |
| Dashboard data not loading | Build the site and serve dist over HTTP instead of opening index.html directly. |
| Pages configuration error | Enable GitHub Actions as Pages source and check deployment permissions. |

For other bugs, use a synthetic example and sanitized logs. Do not post the original survey CSV or JASP database. See SUPPORT.md and SECURITY.md.
