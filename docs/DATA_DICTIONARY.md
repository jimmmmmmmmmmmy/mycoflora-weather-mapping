# Data Dictionary

This dictionary gives semantic definitions for key columns used in the manuscript analysis. Provenance columns with plural names, such as `excel_rows`, `source_block_ids`, and `source_traces`, are semicolon-joined or ` || `-joined summaries of source records contributing to an aggregated analysis unit.

The public Supplementary Data files are packaged in `data/`. See `DATA_S_README.md` and `DATA_S_DICTIONARY.md` in this directory for the stable Data S1–S16 labels, row counts, and release caveats. These machine-readable `Data S` files are distinct from the reader-facing supplementary workbook sheets labeled `Table S1` through `Table S6`.

## Allowed Values

| Column | Allowed values |
| --- | --- |
| `source_status` | `published_reproduced`, `prom_curated_unresolved` |
| `source_confidence` | `high`, `low` |
| `include_primary_analysis` | `yes`, `sensitivity_only` |
| `analysis_cohort` | `verified_source_primary`, `verified_source_pooled_sensitivity`, `low_confidence_curated_pooled_sensitivity` |
| `climate_window_type` | `annual_calendar`, `growing_season`, `pooled_2014_2015` |
| `response_axis_coverage.coverage_status` | `measured`, `true_zero`, `not_reported`, `structurally_absent` |
| `weather_association_results.test_status` | `ok`, `skipped_insufficient_variation_or_n`, `skipped_incomparable_response_axis` |

## Top-Level CSV Output Semantics

This table records the source-project semantics from which the released Data S files were derived. Exact released row counts and primary keys are summarized in `DATA_S_README.md` and `DATA_S_DICTIONARY.md`.

| Output | Producer | Key/grouping fields | Purpose and manuscript use | Main caveat |
| --- | --- | --- | --- | --- |
| `analysis_cohort_long.csv` | notebook 02 | `excel_row`, `fungal_code_standard` | Long analysis cohort used for profiles and figures. | Preserve row flags when filtering. |
| `analysis_cohort_wide.csv` | notebook 02 | `excel_row`, `source_block_id` | Wide source-flagged cohort used as analysis input. | Pooled and low-confidence rows are sensitivity-only. |
| `analysis_row_flags.csv` | notebook 02 | `excel_row` | Row-level inclusion, source-confidence, and climate-eligibility flags. | Row 174 remains low-confidence/sensitivity-only. |
| `association_analysis_units.csv` | notebook 06 | `analysis_unit_id` | Aggregated units for exploratory weather associations. | Units can share broad site-year weather vectors. |
| `association_design_sensitivity_summary.csv` | extension script | `analysis_run`, `feature`, `response_group` | Design/independence caveat table for successful tests. | Supports exploratory, not causal, claims. |
| `association_unique_effect_summary.csv` | extension script | `weather_source`, `climate_window_type`, `feature`, `response_group` | De-duplicates primary/full-curated association rows. | Unique effects are screening results only. |
| `cleaning_flags.csv` | phase 1 notebook | `excel_row` | Cleaning and standardization flag audit. | Audit support, not a manuscript result table. |
| `coordinate_format_audit.csv` | phase 1 notebook | `excel_row`, `site_id` | Coordinate parsing audit for weather joins. | Exact coordinate release still needs approval. |
| `extraction_block_summary.csv` | phase 1 notebook | `source_block_id` | Workbook extraction dataset inventory. | Publication-specific-dataset metadata must remain tied to raw workbook rows. |
| `fungal_code_standardization.csv` | phase 1 notebook | `fungal_code_raw`, `fungal_code_standard` | Raw-to-standard fungal code mapping audit. | Use with code key for biological names. |
| `fungal_column_missingness.csv` | phase 1 notebook | `source_block_id`, `fungal_code_raw` | Missingness summary for workbook fungal columns. | Missing can mean not reported, not biological zero. |
| `leave_one_analysis_unit_sensitivity.csv` | notebook 06 | association keys, `omitted_analysis_unit_id` | Omits one fungal-recovery profile at a time; used by the current leave-one-profile figure. | This is not a site-year-cluster omission. |
| `leave_one_site_year_sensitivity.csv` | notebook 06 | association keys, `omitted_site_year_key` | Omits every valid profile sharing the exact `site_id` and `year_raw` label. | A site-year may contain two 2009 assay-stage profiles, both of which are omitted together. |
| `leave_one_source_block_sensitivity.csv` | notebook 06 | primary association keys, omitted publication-specific dataset | Omits all valid profiles from one publication-specific dataset and recomputes Spearman rho. | Descriptive direction check only; no new p/q values. |
| `leave_one_source_paper_sensitivity.csv` | notebook 06 | primary association keys, omitted source paper | Omits all valid profiles assigned to one source paper and recomputes Spearman rho. | Reveals archive/source-study dependence; no new p/q values. |
| `site_year_averaged_association_sensitivity.csv` | notebook 06 | association keys | Recomputes primary Spearman effects after averaging valid responses to one value per site-year. | The primary analysis keeps assay stages distinct; averaging is sensitivity-only. |
| `manual_source_verification.csv` | phase 1 notebook | `manual_csv`, `expected_excel_row`, `fungal_code_raw` | PASS/FAIL reconciliation between manual CSVs and workbook cells. | Based on manual visual transcription. |
| `mycoflora_blocks_wide_clean.csv` | phase 1 notebook | `excel_row` | Cleaned wide workbook extraction before analysis filtering. | Not all rows are primary-analysis eligible. |
| `mycoflora_blocks_wide_raw.csv` | phase 1 notebook | `excel_row` | Raw parsed workbook blocks. | Extraction audit only; use clean tables downstream. |
| `mycoflora_long_clean.csv` | phase 1 notebook | `excel_row`, `fungal_code_standard` | Clean long fungal recovery records. | Does not by itself encode primary/sensitivity inclusion. |
| `mycoflora_profile_region_year_summary.csv` | extension script | `state`, `year_raw` | Region/year descriptive profile context. | Descriptive only; not association evidence. |
| `mycoflora_profile_summary.csv` | extension script | `analysis_unit_id` | Descriptive richness, dominance, and fungal profile labels. | Does not add association tests. |
| `parsed_data_audit_summary.csv` | phase 1 notebook | `audit_check` or summary row | High-level parsed workbook audit counts. | Summary only. |
| `response_axis_coverage.csv` | notebook 06 | `analysis_unit_id`, `response_group` | Coverage/comparability gate for response axes. | Skipped axes must not be silently recombined. |
| `response_axis_diagnostics.csv` | extension script | `response_group`, `climate_window_type` | Summarizes valid/skipped tests by response axis. | Composite axes remain conservative. |
| `response_axis_signature_strata.csv` | extension script | `response_group`, signature strata fields | Documents same-signature strata for skipped composites. | Strata are not promoted post hoc. |
| `sensitivity_only_climate_window_summary.csv` | notebook 06 | `analysis_run`, `climate_window_type` | Documents pooled/low-confidence unit entry by climate window. | Row 174 contributes to zero valid tests. |
| `source_date_support_audit.csv` | extension script | `source_block_id` | Date-support audit for weather-window feasibility. | Primary preharvest scans are no-go. |
| `source_first_audit_summary.csv` | phase 1 notebook | summary row/category | Source-first reconciliation summary. | Does not replace row-level evidence tables. |
| `source_first_exclusion_register.csv` | phase 1 notebook | `source_id` | Out-of-scope source content register. | Excluded content should not be used for recovery values. |
| `source_first_inventory_audit.csv` | phase 1 notebook | `source_id` | Inventory of source-bearing tables/figures. | Depends on local source artifact set. |
| `source_map_row_count_check.csv` | phase 1 notebook | `source_block_id` | Checks workbook/source-map row counts. | Row-count support only, not cell-value proof. |
| `source_records_missing_from_workbook.csv` | phase 1 notebook | source-first record identifiers | Source-first records not represented in workbook. | Empty/pass status should be checked after source-map edits. |
| `source_to_workbook_crosswalk.csv` | phase 1 notebook | source row/column identifiers and expected workbook row | Cell-level source-to-workbook reconciliation. | Manual transcription provenance remains important. |
| `source_trace_status.csv` | phase 1 notebook | source trace fields, `source_block_id` | Grouped source trace mapping status. | Exactly one grouped trace remains unresolved. |
| `source_workbook_value_mismatches.csv` | phase 1 notebook | source/workbook cell identifiers | Source/workbook value mismatch audit. | Empty/pass status is conditional on current manual CSVs. |
| `weather_association_results.csv` | notebook 06 | `analysis_run`, `climate_window_type`, `feature`, `response_group` | Exploratory association screening results. | Non-causal; use within-run BH q-values. |
| `weather_association_source_robustness.csv` | extension script | ranked effect, `feature`, `response_group` | Recomputes top NASA effects under Open-Meteo/Daymet features. | Source sensitivity is a caveat, not confirmation. |
| `weather_daily_all_sources.csv` | notebook 03 | `source`, `weather_request_id`, `date` | Combined daily weather records for primary/comparison sources. | Cached provider terms apply. |
| `weather_daily_daymet.csv` | extension script | `weather_request_id`, `date` | Daymet daily comparison data. | No-leap-day Daymet calendar is preserved. |
| `weather_daily_nasa_power.csv` | notebook 03 | `weather_request_id`, `date` | NASA POWER daily primary weather data. | Primary source, but source-general claims need robustness checks. |
| `weather_daily_open_meteo_era5.csv` | notebook 03 | `weather_request_id`, `date` | Open-Meteo ERA5 daily comparison data. | Comparison source only. |
| `weather_daymet_raw_manifest.csv` | extension script | `weather_request_id`, `response_path` | Daymet request/cache provenance and hashes. | Cache redistribution remains approval-dependent. |
| `weather_feature_qc.csv` | notebook 04 | `source`, `weather_request_id` | QC for NASA/Open-Meteo feature completeness. | Completeness does not resolve source disagreement. |
| `weather_feature_qc_daymet.csv` | extension script | `weather_request_id` | QC for Daymet feature completeness. | Daymet comparison only. |
| `weather_features_daymet.csv` | extension script | `weather_request_id` | Daymet aggregate features matching existing windows. | Not used to replace NASA primary features. |
| `weather_features_site_year.csv` | notebook 04 | `source`, `weather_request_id` | Aggregate NASA/Open-Meteo weather features for joins. | Broad windows only unless source dates support more. |
| `weather_hot_day_features.csv` | extension script | `source`, `weather_request_id` | Descriptive hot-day threshold summaries. | Not added to association test grid. |
| `weather_raw_manifest.csv` | notebook 03 | `source`, `weather_request_id`, `response_path` | NASA/Open-Meteo request/cache provenance and hashes. | Cache redistribution remains approval-dependent. |
| `weather_request_plan.csv` | notebook 03 | `weather_request_id` | Site/year/window request plan for weather APIs. | Pooled `2014-2015` has only pooled-window requests. |
| `weather_source_comparison.csv` | notebook 04 | `weather_request_id`, `metric` | NASA vs Open-Meteo feature comparison. | Differences constrain weather-general claims. |
| `weather_source_comparison_daymet.csv` | extension script | `weather_request_id`, `metric` | NASA vs Daymet feature comparison. | Differences constrain weather-general claims. |
| `weather_source_difference_summary.csv` | notebook 04 | `metric` | Summarizes Open-Meteo minus NASA differences. | Use as manuscript caveat. |
| `weather_source_difference_summary_daymet.csv` | extension script | `metric` | Summarizes Daymet minus NASA differences. | Use as manuscript caveat. |
| `weather_source_extension_decision.csv` | extension script | `source` | Documents Daymet/PRISM/gridMET/NOAA extension decisions. | NASA POWER remains primary. |
| `weather_source_selection_table.csv` | notebook 03 | `source` | Weather-source selection rationale. | Alternative sources are not replacement primary analyses. |
| `workbook_records_not_confirmed_in_source.csv` | phase 1 notebook | `excel_row`, `fungal_code_raw` | Workbook cell values lacking source confirmation. | Row 174 remains unresolved. |
| `year_site_row_counts.csv` | phase 1 notebook | `year_raw`, `site_id` | Workbook row-count summary by year/site. | Descriptive audit only. |

## `analysis_cohort_wide.csv`

| Column | Meaning |
| --- | --- |
| `year` | Numeric year when a single year is supported; blank for pooled `2014-2015`. |
| `year_raw` | Original year label from the workbook, preserving pooled labels. |
| `site_id` | Stable site key built from county/city and state/territory/country. |
| `state`, `county_city` | Workbook geography fields after cleaning. |
| `sample`, `treatment`, `field_type`, `assay_stage`, `row_granularity` | Workbook/source row descriptors used to avoid over-interpreting repeated rows. |
| `latitude_decimal`, `longitude_decimal` | Parsed coordinates used for weather requests. |
| `source_trace`, `source_file_or_link`, `table_or_figure` | Source document/table provenance. |
| `source_block_id` | Stable publication-specific dataset identifier matching the source map. |
| `excel_row` | Original workbook row number. |
| fungal code columns, such as `FT`, `CL`, `Alt`, `FIESCO` | Recovery percentage values, blank when not reported in the workbook/publication-specific dataset. |
| `source_status` | Whether the row is reproduced from published source material or unresolved curated material. |
| `source_confidence` | High/low confidence source classification. |
| `include_primary_analysis` | Primary inclusion flag; sensitivity-only rows are excluded from primary tests. |
| `analysis_exclusion_reason` | Reason a row is excluded from primary analysis, when applicable. |
| `eligible_single_year_climate` | True only when a row can be joined to ordinary annual and seasonal site-year climate windows. |
| `eligible_pooled_climate_sensitivity` | True only when a row belongs to the pooled `2014-2015` sensitivity window. |
| `analysis_cohort` | Cohort label used downstream for primary vs sensitivity analyses. |

## `weather_features_site_year.csv`

| Column | Meaning |
| --- | --- |
| `source` | Weather source; current primary analysis uses `NASA_POWER`, with `OPEN_METEO_ERA5` retained for comparison. |
| `weather_request_id` | Stable request key for a site/year/window. |
| `site_id`, `year_raw`, `resolved_year_window` | Join keys and resolved year/window labels. |
| `climate_window_type` | Calendar, seasonal proxy, or pooled sensitivity window. |
| `window_start_date`, `window_end_date`, `window_assumption` | Date interval and rationale used for feature aggregation. |
| `excel_rows`, `source_block_ids`, `source_statuses`, `source_confidences` | Provenance for workbook rows represented by the weather request. |
| `state`, `county_city`, `latitude_decimal`, `longitude_decimal` | Site metadata used for point weather requests. |
| `coverage_days_expected`, `coverage_days_observed`, `coverage_pct` | Weather data completeness for the source/window. |
| `temp_mean_c`, `temp_min_c`, `temp_max_c` | Aggregated temperature features in Celsius. |
| `precipitation_sum_mm`, `wet_days_1mm`, `heavy_rain_days_25mm` | Aggregated precipitation and wet-day features. |
| `relative_humidity_mean_pct`, `vpd_proxy_mean_kpa` | Comparable analyzed humidity and VPD-proxy features. The VPD proxy is recomputed from daily mean temperature and relative humidity for every product. |
| `vpd_source_diagnostic_mean_kpa`, `vpd_source_diagnostic_definition` | Product-specific diagnostic only: unavailable for NASA POWER, mean daily maximum VPD for Open-Meteo, and vapor-pressure-derived midpoint-temperature VPD for Daymet. Values are not comparable definitions and are not used in association tests. |
| `shortwave_sum_mj_m2`, `shortwave_mean_mj_m2_day` | Solar radiation summaries. |
| `gdd_base10c_sum` | Growing degree day sum using base 10 C. |

## Weather Source/QC Tables

### `weather_source_selection_table.csv`

| Column | Meaning |
| --- | --- |
| `source`, `role`, `selection_decision` | Candidate weather source, intended use, and whether it is selected, documented only, or deferred. |
| `endpoint_url`, `docs_url`, `date_accessed` | API and documentation provenance used for the source decision. |
| `spatial_resolution`, `temporal_coverage`, `variables` | Source coverage and variable notes used to judge fit for the first-pass workflow. |
| `coordinate_method`, `missing_data_handling` | How point locations and missing values would be handled. |
| `puerto_rico_support`, `mexico_support` | Whether the source supports non-CONUS sites needed by this package. |
| `selection_rationale` | Human-readable rationale for primary or deferred status. |

### `weather_feature_qc.csv`

| Column | Meaning |
| --- | --- |
| `source`, `weather_request_id`, `site_id`, `year_raw`, `resolved_year_window`, `climate_window_type` | Weather source and request/window identity. |
| `window_start_date`, `window_end_date`, `window_assumption` | Exact aggregation dates and the assumption behind the window. |
| provenance columns | Workbook/source rows, publication-specific datasets, confidence, row granularity, assay-stage, and table/figure context represented by the request. |
| `coverage_days_expected`, `coverage_days_observed`, `coverage_pct`, `coverage_status` | Completeness checks for the source/window. |
| `missingness_json` | Per-variable missingness fractions within the window. |
| `units` | Compact unit note for QC feature families. |

### `weather_source_comparison.csv`

| Column | Meaning |
| --- | --- |
| request/window identity columns | Same request, site, year, and climate-window keys used in `weather_features_site_year.csv`. |
| `metric` | Aggregated weather feature being compared between NASA POWER and Open-Meteo ERA5. |
| `nasa_power_value`, `open_meteo_era5_value` | Source-specific metric values. |
| `open_meteo_minus_nasa` | Signed Open-Meteo ERA5 minus NASA POWER difference. |
| `comparison_status` | `ok` when both source values exist, otherwise `missing_one_or_both_sources`. |

### `weather_source_difference_summary.csv`

| Column | Meaning |
| --- | --- |
| `metric`, `n_ok_pairs` | Weather metric and number of source-comparable site/window pairs. |
| `mean_signed_open_meteo_minus_nasa`, `median_signed_open_meteo_minus_nasa` | Signed central tendency of Open-Meteo minus NASA differences. |
| `mean_abs_open_meteo_minus_nasa`, `median_abs_open_meteo_minus_nasa`, `max_abs_open_meteo_minus_nasa` | Absolute-difference summary for manuscript caveats. |
| `largest_difference_*` | Site/window/value fields for the largest absolute source difference for that metric. |

## `association_analysis_units.csv`

| Column | Meaning |
| --- | --- |
| `analysis_unit_id` | Unique key for an aggregated association unit. |
| `site_id`, `year_raw`, `source_block_id`, `assay_stage`, `row_granularity`, `analysis_cohort` | Components of the analysis unit identity. |
| response columns, such as `ALT`, `CL`, `FT`, `FIESC_axis`, `total_Fusarium_index` | Aggregated response values used for exploratory association tests. |
| `<response>_rows_with_any_code` | Number of workbook rows in the unit with at least one member code present. |
| `<response>_coverage_statuses` | Coverage statuses seen across workbook rows contributing to the unit. |
| `<response>_coverage_signatures` | Member fungal code signatures observed for the response group. |
| `<response>_rows_measured_or_true_zero` | Count of rows with comparable measured or true-zero response coverage. |
| `<response>_rows_not_reported` | Count of rows where a response was expected elsewhere in the publication-specific dataset but missing for the row. |
| `<response>_rows_structurally_absent` | Count of rows where no member code appears anywhere in the publication-specific dataset. |
| `<response>_rows_true_zero` | Count of rows with reported member code(s) summing to zero. |
| `n_workbook_rows_aggregated` | Number of original workbook rows collapsed into the analysis unit. |
| `excel_rows`, `source_block_ids`, `source_traces` | Source provenance for the unit. |
| `coordinate_values` | Latitude/longitude pair used by the weather join. |

## `weather_association_results.csv`

| Column | Meaning |
| --- | --- |
| `analysis_run` | `verified_source_primary` or `full_curated_sensitivity`. |
| `weather_source` | Weather source used for the test; current association tests use `NASA_POWER`. |
| `climate_window_type` | Climate window for the tested weather feature. |
| `feature` | Weather feature tested against a response group. |
| `response_group` | Fungal response axis tested. |
| `analysis_unit_ids` | Canonically ordered profile identifiers entering the test; membership is part of both seed identity and the exact input fingerprint. |
| `n_analysis_units`, `n_sites`, `n_year_raw` | Sample-size diagnostics after coverage filtering. |
| `low_confidence_units` | Count of low-confidence analysis units in the test set. |
| `response_axis_comparable` | True only when response coverage is measured/true-zero and multi-code signatures are comparable. |
| `response_axis_comparability_note` | Explanation when a response axis is skipped or accepted. |
| `response_coverage_statuses`, `response_coverage_signatures` | Coverage states and code signatures included in the test set. |
| `test_type`, `test_status` | Test method and whether it ran. |
| `spearman_rho`, `permutation_extreme_count`, `n_permutations`, `p_permutation` | Spearman effect estimate and the two-sided permutation result. Successful tests use 9,999 permutations and `(extreme_count + 1) / (n_permutations + 1)`. |
| `p_permutation_mc_ci_low`, `p_permutation_mc_ci_high` | Exact 95% binomial Monte Carlo interval for the permutation exceedance probability; not a biological confidence interval. |
| `bootstrap_ci_low`, `bootstrap_ci_high`, `n_bootstrap_target_valid`, `n_bootstrap_attempted`, `n_bootstrap_valid`, `n_bootstrap_invalid`, `bootstrap_ci_method` | Paired-profile 95% percentile interval and resampling-accounting fields. Each successful test contains exactly 4,999 valid bootstrap statistics. |
| `resampling_seed_schema_version`, `resampling_seed_key`, `resampling_rng_algorithm` | Frozen value-independent effect identity and explicit PCG64 implementation. |
| `resampling_input_fingerprint`, `resampling_input_fingerprint_schema_version` | Separate SHA-256 fingerprint of the ordered IDs and exact binary64 predictor/response values. |
| `p_permutation_adjusted_bh_by_analysis_run` | BH-adjusted value over exactly 80 successful verified-source primary NASA POWER annual/growing tests; the matching full-curated value is copied only after input-fingerprint identity checks. |
| `p_permutation_adjusted_bh_mc_ci_low`, `p_permutation_adjusted_bh_mc_ci_high` | BH transforms of the 80 lower and upper raw Monte Carlo endpoints, used only as a selection-boundary diagnostic. |
| `selected_primary_q_le_0_10`, `selection_monte_carlo_boundary_sensitive` | Frozen exploratory membership and whether the adjusted Monte Carlo interval crosses the *q* = 0.10 selection boundary. |
| `p_adjustment_scope` | Exact primary-family or copied-value description. |
| provenance columns | Site, source, coordinates, workbook row, table/figure, and source trace summaries for tested units. |

### `primary_inference_freeze.json`

Complete generated attestation for the corrected v2 freeze: the exact statistical policy, all 80 primary effect results, the 23 selected effect keys, the selected-key SHA-256, and the one Monte Carlo boundary-sensitive key. Ordinary execution verifies its policy and key lists against the immutable `07_templates/inference_freeze_v2_selected_effects.json` authority; it cannot update that template.

## Omission and Site-Year-Averaging Sensitivities

`leave_one_analysis_unit_sensitivity.csv` and `leave_one_site_year_sensitivity.csv` are deliberately separate. The former removes one `analysis_unit_id`; the latter groups on the exact string pair `site_id` + `year_raw` and removes every valid profile in that group. A pooled label such as `2014-2015` remains one opaque label and is never split into invented years.

| Site-year omission column | Meaning |
| --- | --- |
| `omitted_site_year_key` | Exact `site_id|year_raw` group omitted from the successful test. |
| `omitted_year_kind` | `single_year` or `pooled_year_label`; no successful current test uses the pooled label. |
| `omitted_n_analysis_units`, `omitted_analysis_unit_ids` | Count and IDs of all profiles jointly omitted. |
| `full_n_analysis_units`, `full_n_site_years` | Analysis-unit and distinct-site-year counts before omission. |
| `tested_n_analysis_units`, `tested_n_site_years` | Counts after omitting the site-year group. |
| `full_spearman_rho`, `leave_one_site_year_spearman_rho`, `delta_rho` | Full and recomputed effects and their difference. |
| `direction_status` | Whether the recomputed effect retained or reversed the full-effect direction. |
| `omitted_*`, `tested_*` provenance columns | Source, workbook-row, assay-stage, and trace summaries for omitted and retained profiles. |

`site_year_averaged_association_sensitivity.csv` contains one row for each successful primary broad-window effect. Valid response profiles sharing a site and year are averaged arithmetically, while the invariant weather predictor is retained once. This combines early-soft-dough and harvest-maturity profiles at seven South Texas 2009 site-years for *Alternaria* spp., *C. lunata*, and clean seed; *F. thapsinum* has no site-year with both stages valid. The primary analysis retains assay-stage-specific profiles.

`leave_one_source_block_sensitivity.csv` and `leave_one_source_paper_sensitivity.csv` evaluate dependence on the archive's provenance structure for all 80 successful primary effects. Source-paper groups are canonical publications rather than local-file identities, so multiple publication-specific datasets or local artifacts from one publication are omitted together. The publication-specific-dataset table has 820 effect–dataset rows; the source-paper table has 420 effect–paper rows. `selected_primary_q_le_0_10` identifies the 23 associations in the frozen exploratory primary set, without reselecting them after omission. For that subset, all 275 publication-specific-dataset omissions retained direction. Nine of 138 source-paper omissions reversed direction, all after deleting Prom et al. (2015): 4 of 12 *Alternaria* spp., 4 of 7 *C. lunata*, and 1 of 4 *F. thapsinum* associations, with 11–13 profiles remaining. These tables recompute Spearman rho and record post-omission sample size and provenance; they do not generate new permutation *p* values, bootstrap confidence intervals, or BH-adjusted *q* values.

| Source-omission field family | Meaning |
| --- | --- |
| primary association keys and `selected_primary_q_le_0_10` | Identity of the original primary effect and whether its original BH-adjusted *q* value was ≤ 0.10. |
| omitted publication-specific dataset/paper fields | Provenance label and all analysis units removed together. |
| full and tested n/ID fields | Analysis-unit counts and identifiers before and after omission. |
| full, leave-out, and delta rho fields | Original Spearman effect, recomputed effect, and their difference. |
| `direction_status` | Whether the post-omission estimate retained or reversed the original direction. |
<!-- POST_NOTEBOOK_EXTENSION_DICTIONARY_START -->

## Post-Notebook Extension Outputs

### `weather_source_extension_decision.csv`

| Column | Meaning |
| --- | --- |
| `source` | Candidate or comparison weather source being reassessed. |
| `extension_decision` | Whether the source was fetched, deferred, or rejected for this compact manuscript. |
| `coverage_assessment`, `reproducibility_assessment` | Geography, API, and analysis-package fit. |
| `manuscript_use`, `decision_rationale` | Manuscript-facing use and reason for the decision. |
| `docs_url`, `date_accessed` | Source documentation provenance. |

### Daymet Weather Extension Tables

`weather_daymet_raw_manifest.csv`, `weather_daily_daymet.csv`, `weather_features_daymet.csv`, `weather_feature_qc_daymet.csv`, `weather_source_comparison_daymet.csv`, and `weather_source_difference_summary_daymet.csv` mirror the NASA/Open-Meteo structure where possible. Daymet `srad` is converted from W/m2 to MJ/m2/day using returned day length, relative humidity/VPD diagnostics are derived from Daymet vapor pressure, and Daymet yday values are mapped to standard dates while preserving its 365-day convention: leap years include February 29 and omit December 31.

### `weather_hot_day_features.csv`

Descriptive hot-day summaries generated from NASA POWER, Open-Meteo ERA5, and Daymet daily `temp_max_c` values for the same annual, seasonal proxy, and pooled windows already used by the package. Threshold columns use `hot_days_ge_32c`, `hot_days_ge_35c`, and `hot_days_ge_38c`, with matching fractions and hot-day mean maximum-temperature summaries. These features are not added to the primary association test grid.

### `weather_association_source_robustness.csv`

Recomputes Spearman ρ for *q* <= 0.10 NASA POWER annual or seasonal effects after substituting Open-Meteo ERA5 and Daymet feature values for the same fungal-recovery summaries and response values. The table labels whether each effect preserves direction and whether maximum |Δρ| exceeds the descriptive 0.25 magnitude-sensitivity flag. The flag is not an inferential threshold. This is a weather-product sensitivity check, not confirmatory evidence.

### `association_unique_effect_summary.csv`

Summarizes successful association rows by weather source, climate window, feature, and response group. Use this table to report association effects separately from paired main-analysis and inclusion-criterion sensitivity rows.

### `association_design_sensitivity_summary.csv`

One row per successful association test summarizing distinct site-year weather summaries, publication-specific datasets, summary-type classes, assay-stage classes, and whether multiple fungal-recovery summaries share a broad site-year weather summary. This table keeps statistical-independence caveats explicit.

### Predictor Redundancy Diagnostics

`predictor_redundancy_matrix.csv` is the 20 x 20 Spearman correlation matrix for the 10 weather summaries crossed with annual and seasonal windows. It uses the 28 distinct NASA POWER site-year weather vectors represented by the 35 primary fungal-recovery profiles, so repeated response profiles do not reweight this predictor-only analysis. `predictor_redundancy_clusters.csv` labels graph-connected components at |ρ| >= 0.70; membership can arise through a chain, so not every pair within a component necessarily meets the threshold. `predictor_redundancy_pca_summary.csv` reports eigenvalue-based effective dimensionality on the same 28-vector basis. `predictor_redundancy_basis_sensitivity.csv` compares group membership and annual-versus-seasonal same-feature correlations with the 35-profile-weighted basis.

### `response_axis_diagnostics.csv`

| Column | Meaning |
| --- | --- |
| `response_group`, `climate_window_type` | Fungal axis and climate window summarized. |
| `candidate_tests`, `valid_tests` | Number of attempted and successful association tests. |
| `skipped_incomparable_response_axis`, `skipped_insufficient_variation_or_n` | Skip counts by conservative guardrail. |
| `dominant_failure_reason`, `dominant_failure_detail` | Main reason the axis/window fails or remains interpretable. |
| `manuscript_figure_status`, `new_test_decision` | Manuscript-facing interpretability decision. |

### `response_axis_signature_strata.csv`

Summarizes same-signature strata for skipped multi-code response groups. Strata that are technically large enough are still not promoted to association tests because they would redefine the biological axis and should be pre-specified as restricted exploratory work.

### `source_date_support_audit.csv`

| Column | Meaning |
| --- | --- |
| `source_block_id`, `excel_rows` | Publication-specific dataset and workbook rows covered. |
| `date_type`, `date_value`, `date_support_status` | Source-documented date precision. |
| `source_evidence` | Local source-paper evidence used for the date decision. |
| `usable_for_window_scan`, `window_scan_decision` | Whether the block can support date-anchored weather scans. |

### `mycoflora_profile_summary.csv`

One descriptive row per `association_analysis_units.csv` fungal-recovery summary. Richness and dominance fields are derived only from fungal codes reported in the source-traced workbook rows for that summary. `CLEAN` is kept separate from fungal-code dominance through excluding-clean and including-clean fields. The table is descriptive and non-causal.

### `mycoflora_profile_region_year_summary.csv`

State/year summaries of fungal profile richness, dominant-code labels, clean-seed percentages, and major fungal-axis medians. This table is for manuscript context and does not alter association test eligibility.

### Manuscript figure triplets

`figures/predictor_redundancy_heatmap.{png,svg}` visualizes the 20-cell NASA POWER weather-summary correlation matrix. `figures/weather_association_top_effects.{png,svg}` ranks the strongest NASA POWER annual or seasonal associations by adjusted permutation *p* value and absolute Spearman rho. The y-axis labels include n, BH-adjusted *q*, weather-product sensitivity status across Open-Meteo ERA5/Daymet substitutions, and the count of profiles sharing broad site-year weather summaries. `figures/leave_one_sensitivity_top_effects.{png,svg}` summarizes one-profile (one-analysis-unit) omission sensitivity for all primary NASA POWER associations with *q* <= 0.10.

### `schema_appendix.md`

Generated audit appendix listing every current top-level CSV output, row count, and column list. Use it as the full-schema companion to this key-column dictionary.
<!-- POST_NOTEBOOK_EXTENSION_DICTIONARY_END -->
