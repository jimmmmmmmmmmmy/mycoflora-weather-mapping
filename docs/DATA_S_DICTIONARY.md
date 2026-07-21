# Data S Dictionary

This dictionary records the purpose and primary keys for the labeled `Data S` files. Exhaustive column inventories for the original top-level outputs are in `outputs/schema_appendix.md`; semantic definitions for recurring columns are in `outputs/data_dictionary.md`.

| Label | File | Primary keys or grouping fields | Notes |
| --- | --- | --- | --- |
| Data S1 | `Data_S1_analysis_units.csv` | `analysis_unit_id`; site/year/source fields | One row per fungal-recovery summary used as an analysis unit. Includes source confidence, primary/sensitivity inclusion, row granularity, response values, and source traces. |
| Data S2 | `Data_S2_weather_features_site_year.csv` | `source`, `weather_request_id`, `climate_window_type` | Weather summaries from NASA POWER and comparison sources. Seasonal proxy windows are site-year context and should not be interpreted as exact crop-stage exposure. |
| Data S3 | `Data_S3_weather_association_results.csv` | `analysis_run`, `weather_source`, `climate_window_type`, `feature`, `response_group` | Full Spearman association-test results, including skipped rows, 9,999-permutation counts and Monte Carlo diagnostics, 4,999-valid-resample paired-profile bootstrap intervals, seed/input fingerprints, and frozen primary-80 BH q values. |
| Data S4 | `Data_S4_predictor_redundancy_matrix.csv` | `feature_window` | Weather-summary correlation matrix used to group correlated annual and seasonal weather summaries. |
| Data S5 | `Data_S5_predictor_redundancy_clusters.csv` | `basis`, `feature_window` | Weather-predictor cluster labels and cluster membership. The grouping threshold is abs(Spearman rho) >= 0.70. |
| Data S6 | `Data_S6_leave_one_analysis_unit_sensitivity.csv` | association-test keys plus `omitted_analysis_unit_id` | Recomputes rho after omitting each analysis unit in turn. This is a diagnostic sensitivity table, not an independent confirmatory analysis. |
| Data S7 | `Data_S7_weather_association_source_robustness.csv` | `effect_rank_by_primary_q`; weather feature/response keys | Recomputes q <= 0.10 NASA POWER associations with Open-Meteo ERA5 and Daymet feature values. Directional agreement supports sensitivity interpretation only. |
| Data S8 | `Data_S8_source_date_support_audit.csv` | `source_block_id`, `excel_rows` | Records whether source dates support narrower weather-window scans and separates published-source evidence from author/curator confirmation. For block_015, the 2025 assignment is `author_confirmed;curator_confirmed`; it is not explicitly recoverable from the paper and has no exact sampling date. |
| Data S9 | `Data_S9_analysis_cohort_long.csv` | `year_raw`, `site_id`, `source_block_id`, `excel_row`, `fungal_code_standard` | Long fungal-recovery table used for figures and descriptive profiles. Preserve source flags when filtering. |
| Data S10 | `Data_S10_leave_one_site_year_sensitivity.csv` | association-test keys plus `omitted_site_year_key` | Omits all valid analysis units sharing the exact `site_id` and `year_raw`; two valid 2009 assay-stage profiles are removed jointly where applicable. |
| Data S11 | `Data_S11_site_year_averaged_association_sensitivity.csv` | primary association-test keys | Averages valid responses within exact site/year before recomputing Spearman rho. Paired 2009 assay stages affect *Alternaria* spp., *C. lunata*, and clean seed; *F. thapsinum* has no valid paired stage. It reports directional effect sensitivity, not new p/q values. |
| Data S12 | `Data_S12_leave_one_source_block_sensitivity.csv` | primary association-test keys plus omitted publication-specific dataset | Omits all valid profiles from one publication-specific dataset and recomputes rho. It covers all 80 successful primary effects and flags the 23 effects in the corrected freeze; it does not recompute p/q values. |
| Data S13 | `Data_S13_leave_one_source_paper_sensitivity.csv` | primary association-test keys plus omitted source paper | Omits all valid profiles assigned to one source paper and recomputes rho. It documents source-study dependence and does not recompute p/q values. |
| Data S14 | `Data_S14_prom_2004_excluded_association_sensitivity.csv` | weather/response keys, `analysis_run` | Full deterministic 9,999-permutation, 4,999-valid-bootstrap, and 80-test BH sensitivity after excluding both Prom (2004) experimental treatment-pooled profiles; this exclusion does not classify all retained records as natural infection. |
| Data S15 | `Data_S15_site_year_level_association_sensitivity.csv` | weather/response keys, `analysis_run` | One response per exact site/year with repeated valid profiles averaged; it includes full deterministic permutation P, bootstrap CI, and BH q values. |
| Data S16 | `Data_S16_prom_2004_control_arm_association_sensitivity.csv` | weather/response keys, `analysis_run` | Secondary sterile-water control-arm reconstruction using only the reported Prom (2004) control rows; it does not redefine the primary design. |

Important caveats:

- `source_confidence=low` and `include_primary_analysis=sensitivity_only` rows must not be silently promoted into primary analyses.
- Pooled `2014-2015` rows are preserved as pooled records and are not split into single calendar years.
- Association results are exploratory, source-sensitive, and non-causal.
- The code-facing value `climate_window_type = growing_season` denotes the seasonal site-year proxy window and should not be read as measured crop-stage exposure.
- Seasonal site-year summaries do not represent exact flowering, grain-fill, or harvest exposure unless confirmed by source metadata.
- Data S10 and S11 are distinct checks: omission removes a site-year group, whereas averaging collapses valid response profiles to one site-year value. The primary analysis retains assay-stage-specific profiles.
- Data S12 and S13 are descriptive dependence checks, not alternative significance analyses. Across the 23 frozen exploratory associations, publication-specific-dataset omission produced 0 reversals in 275 checks; source-paper omission produced 9 reversals in 138 checks, all after removing Prom et al. (2015), with 11–13 profiles remaining.
- Data S14 and S15 are the two complete inferential sensitivity families. They use a separate deterministic resampling identity and BH adjustment within each 80-test sensitivity family; neither can change the frozen primary 23-effect reporting set.
- `scripts/sync_data_s.py` is the only supported alias-generation path; Data S files should not be edited independently of their canonical source outputs.
