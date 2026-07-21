# Mycoflora Weather Mapping

This repository is the sanitized public-input reproducibility package for the manuscript **“Weather-associated fungal recovery patterns in a georeferenced sorghum seed mycoflora archive.”**

The package contains structured Supplementary Data S1–S16 and a standard-library Python validator. From the released inputs, the validator independently recomputes the primary Spearman correlations, permutation *P* values, Benjamini–Hochberg *q* values, selection flags, and the principal sensitivity summaries reported in the manuscript.

The validated numerical record contains:

- 37 fungal-recovery profiles;
- 80 valid primary tests and 23 exploratory selections;
- 20 selected effects after excluding the two Prom (2004) experimental treatment-pooled profiles (18 retained, 5 lost, and 2 new relative to the primary set);
- 21 selected effects in the one-response-per-site-year analysis; and
- two primary effects that cross above *q* = 0.10 at the site-year level.

Data S14 is the **Prom (2004) experimental-profile-exclusion** analysis. It is not labeled a natural-infection-only analysis. Data S16 is a separate, secondary sterile-water control-arm reconstruction and does not redefine the primary design.

## Quick validation

The validator uses only the Python standard library. Python 3.11.5 is the declared reference environment.

```bash
python scripts/public_release_validate.py --verify-checksums
python -m unittest discover -s tests -v
```

To save a local report:

```bash
python scripts/public_release_validate.py \
  --verify-checksums \
  --report verification/local_validation.json
```

## Repository contents

- `data/`: machine-readable Supplementary Data S1–S16.
- `docs/`: Data S guide and data dictionaries.
- `scripts/public_release_validate.py`: independent public-input validator.
- `tests/`: release-contract test.
- `verification/`: declared scope and fresh validation record.
- `environment.yml`: reference Python environment.
- `CHECKSUMS.sha256` and `PUBLIC_RELEASE_MANIFEST.json`: exact released-file inventory and hashes.

## Reproducibility boundary

This public-input package does not include or redistribute the restricted raw workbook, source-paper files, manual source-table transcriptions, private correspondence, or raw weather-provider caches. It therefore validates the structured release inputs and manuscript-level numerical record, but it does not reproduce original workbook ingestion, source-paper extraction, or weather acquisition from those excluded materials.

The released derivative data retain scientific provenance fields, site identifiers, and coordinates needed to audit the site-year analysis. The underlying publications and weather products should be cited independently when their information is used.

## Supplementary material

The journal submission provides the reader-facing Supplementary Tables S1–S6 and Figs. S1–S2 as a separate e-Xtra workbook. The CSV files here are the code-facing Supplementary Data S1–S16 described in the manuscript.

## Citation and reuse

Citation metadata are in `CITATION.cff`. No archival DOI has been assigned at the time of manuscript submission. See `LICENSE.md`, `NOTICE.md`, and `PUBLIC_RELEASE_SCOPE.md` for the current reuse and exclusion terms.
