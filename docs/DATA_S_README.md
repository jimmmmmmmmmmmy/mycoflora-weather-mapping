# Supplementary Data Files

This directory documents the machine-readable `Data S` files for the Plant Disease submission. These files are distinct from the reader-facing supplementary workbook containing `Table S1` through `Table S6`.

`Table S` files are formatted for manuscript readers. `Data S` files keep code-facing column names and full provenance fields so the analysis can be reproduced and audited.

| Label | File | Rows | Source output | Purpose |
| --- | --- | ---: | --- | --- |
| Data S1 | `Data_S1_analysis_units.csv` | 37 | `outputs/association_analysis_units.csv` | Aggregated fungal-recovery analysis units and source provenance. |
| Data S2 | `Data_S2_weather_features_site_year.csv` | 114 | `outputs/weather_features_site_year.csv` | Annual, seasonal proxy, and pooled weather summaries by site-year/window. |
| Data S3 | `Data_S3_weather_association_results.csv` | 350 | `outputs/weather_association_results.csv` | Full association-test table, including successful and skipped tests. |
| Data S4 | `Data_S4_predictor_redundancy_matrix.csv` | 20 | `outputs/predictor_redundancy_matrix.csv` | Spearman correlation matrix for the 20 NASA POWER weather summary cells. |
| Data S5 | `Data_S5_predictor_redundancy_clusters.csv` | 20 | `outputs/predictor_redundancy_clusters.csv` | Correlated weather-summary cluster labels at abs(rho) >= 0.70. |
| Data S6 | `Data_S6_leave_one_analysis_unit_sensitivity.csv` | 4560 | `outputs/leave_one_analysis_unit_sensitivity.csv` | One-analysis-unit omission diagnostics for directional sensitivity. |
| Data S7 | `Data_S7_weather_association_source_robustness.csv` | 23 | `outputs/weather_association_source_robustness.csv` | NASA POWER, Open-Meteo ERA5, and Daymet weather-product sensitivity for the frozen exploratory q <= 0.10 NASA POWER set. |
| Data S8 | `Data_S8_source_date_support_audit.csv` | 15 | `outputs/source_date_support_audit.csv` | Source date support, weather-window feasibility, and author/curator provenance status; the 2025 assignment is author-confirmed and curator-confirmed, while its exact sampling date remains absent from the published paper. |
| Data S9 | `Data_S9_analysis_cohort_long.csv` | 1290 | `outputs/analysis_cohort_long.csv` | Long fungal-recovery cohort used by figures and profile summaries. |
| Data S10 | `Data_S10_leave_one_site_year_sensitivity.csv` | 3720 | `outputs/leave_one_site_year_sensitivity.csv` | True site-year omission diagnostics; all valid profiles sharing a site/year are removed together. |
| Data S11 | `Data_S11_site_year_averaged_association_sensitivity.csv` | 80 | `outputs/site_year_averaged_association_sensitivity.csv` | Primary effect estimates recomputed after averaging valid responses to one value per site-year. |
| Data S12 | `Data_S12_leave_one_source_block_sensitivity.csv` | 820 | `outputs/leave_one_source_block_sensitivity.csv` | Descriptive publication-specific-dataset dependence check for all successful primary effects; all profiles from one dataset are omitted together. |
| Data S13 | `Data_S13_leave_one_source_paper_sensitivity.csv` | 420 | `outputs/leave_one_source_paper_sensitivity.csv` | Descriptive source-paper dependence check for all successful primary effects; all profiles assigned to one paper are omitted together. |
| Data S14 | `Data_S14_prom_2004_excluded_association_sensitivity.csv` | 80 | `outputs/prom_2004_excluded_association_sensitivity.csv` | Full permutation, bootstrap-CI, and BH sensitivity after excluding both treatment-pooled Prom (2004) profiles; this exclusion does not classify all retained records as natural infection. |
| Data S15 | `Data_S15_site_year_level_association_sensitivity.csv` | 80 | `outputs/site_year_level_association_sensitivity.csv` | Full permutation, bootstrap-CI, and BH sensitivity using one response per exact site-year. |
| Data S16 | `Data_S16_prom_2004_control_arm_association_sensitivity.csv` | 80 | `outputs/prom_2004_control_arm_association_sensitivity.csv` | Secondary Prom (2004) sterile-water control-arm reconstruction from reported source-table rows; it does not replace the exclusion sensitivity or the primary analysis. |

Generation path: run the validated project workflow. `scripts/sync_data_s.py` then copies each canonical source output byte-for-byte to its stable `Data S` filename and writes `outputs/data_s/manifest.json`; `scripts/validate_outputs.py` fails if any alias is stale.

Release status: this is the sanitized public-input data package linked from the manuscript. The restricted raw workbook, source publications, manual transcriptions, and private correspondence are not included.
