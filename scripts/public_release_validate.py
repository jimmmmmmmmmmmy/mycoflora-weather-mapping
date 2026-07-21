from __future__ import annotations

"""Validate the sanitized public-input reproducibility package.

This module deliberately uses only the Python standard library.  It validates
the supplied Data S files and recomputes the published selection-set summary;
it does not ingest the restricted source workbook or source publications.
"""

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
from typing import Any


DATA_S_FILENAMES = tuple(
    f"Data_S{index}_{suffix}.csv"
    for index, suffix in (
        (1, "analysis_units"),
        (2, "weather_features_site_year"),
        (3, "weather_association_results"),
        (4, "predictor_redundancy_matrix"),
        (5, "predictor_redundancy_clusters"),
        (6, "leave_one_analysis_unit_sensitivity"),
        (7, "weather_association_source_robustness"),
        (8, "source_date_support_audit"),
        (9, "analysis_cohort_long"),
        (10, "leave_one_site_year_sensitivity"),
        (11, "site_year_averaged_association_sensitivity"),
        (12, "leave_one_source_block_sensitivity"),
        (13, "leave_one_source_paper_sensitivity"),
        (14, "prom_2004_excluded_association_sensitivity"),
        (15, "site_year_level_association_sensitivity"),
        (16, "prom_2004_control_arm_association_sensitivity"),
    )
)
EFFECT_KEY = ("weather_source", "climate_window_type", "feature", "response_group")
GENERATED_REPORT_PATHS = {
    "verification/local_validation.json",
    "verification/fresh_sandbox_validation.json",
}


def candidate_root(anchor: Path | None = None) -> Path:
    return (anchor or Path(__file__)).resolve().parents[1]


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def truth(value: str) -> bool:
    return value.strip().lower() == "true"


def integral_count(value: str, field: str) -> int:
    """Accept integer-valued CSV serializations such as ``0`` or ``0.0``."""
    numeric = float(value)
    if not numeric.is_integer():
        raise ValueError(f"{field} must be integral, found {value!r}")
    return int(numeric)


def effect_keys(rows: list[dict[str, str]]) -> set[tuple[str, ...]]:
    return {tuple(row[field] for field in EFFECT_KEY) for row in rows}


def bh_adjust(p_values: list[float]) -> list[float]:
    if not p_values or any(not 0.0 <= value <= 1.0 for value in p_values):
        raise ValueError("BH input must be a nonempty vector in [0, 1]")
    count = len(p_values)
    order = sorted(range(count), key=lambda index: (p_values[index], index))
    adjusted_ranked = [0.0] * count
    running = 1.0
    for rank_index in range(count - 1, -1, -1):
        original_index = order[rank_index]
        candidate = p_values[original_index] * count / (rank_index + 1)
        running = min(running, candidate, 1.0)
        adjusted_ranked[original_index] = running
    return adjusted_ranked


def average_ranks(values: list[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda index: (values[index], index))
    ranks = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start + 1
        while end < len(order) and values[order[end]] == values[order[start]]:
            end += 1
        average = ((start + 1) + end) / 2.0
        for position in range(start, end):
            ranks[order[position]] = average
        start = end
    return ranks


def spearman_rho(x: list[float], y: list[float]) -> float:
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("Spearman inputs must be paired and nontrivial")
    x_rank = average_ranks(x)
    y_rank = average_ranks(y)
    x_mean = sum(x_rank) / len(x_rank)
    y_mean = sum(y_rank) / len(y_rank)
    numerator = sum((a - x_mean) * (b - y_mean) for a, b in zip(x_rank, y_rank))
    denominator = math.sqrt(
        sum((a - x_mean) ** 2 for a in x_rank)
        * sum((b - y_mean) ** 2 for b in y_rank)
    )
    if denominator == 0.0:
        raise ValueError("Spearman input has no variation")
    return numerator / denominator


def validate_resampling_family(
    rows: list[dict[str, str]],
    *,
    q_field: str,
    selected_field: str,
) -> None:
    observed_p: list[float] = []
    for row in rows:
        extreme = integral_count(
            row["permutation_extreme_count"], "permutation_extreme_count"
        )
        permutations = integral_count(row["n_permutations"], "n_permutations")
        recomputed_p = (extreme + 1) / (permutations + 1)
        if abs(recomputed_p - float(row["p_permutation"])) > 5e-12:
            raise ValueError("stored permutation p does not match its exceedance count")
        observed_p.append(recomputed_p)
    adjusted = bh_adjust(observed_p)
    for row, recomputed_q in zip(rows, adjusted):
        if abs(recomputed_q - float(row[q_field])) > 5e-10:
            raise ValueError(f"stored {q_field} does not match independent BH recomputation")
        if truth(row[selected_field]) != (recomputed_q <= 0.10):
            raise ValueError(f"stored {selected_field} is not derived from q <= 0.10")


def validate_primary_rhos(
    units: list[dict[str, str]],
    weather: list[dict[str, str]],
    primary_rows: list[dict[str, str]],
) -> None:
    unit_map = {row["analysis_unit_id"]: row for row in units}
    weather_map: dict[tuple[str, str, str, str], dict[str, str]] = {}
    for row in weather:
        key = (row["source"], row["site_id"], row["year_raw"], row["climate_window_type"])
        if key in weather_map:
            raise ValueError(f"duplicate weather feature key: {key}")
        weather_map[key] = row
    for result in primary_rows:
        identifiers = [value for value in result["analysis_unit_ids"].split(";") if value]
        if len(identifiers) != int(result["n_analysis_units"]):
            raise ValueError("primary analysis-unit identifier count is stale")
        x: list[float] = []
        y: list[float] = []
        for identifier in identifiers:
            unit = unit_map.get(identifier)
            if unit is None:
                raise ValueError(f"primary result references unknown analysis unit: {identifier}")
            weather_key = (
                result["weather_source"],
                unit["site_id"],
                unit["year_raw"],
                result["climate_window_type"],
            )
            feature_row = weather_map.get(weather_key)
            if feature_row is None:
                raise ValueError(f"primary result references missing weather key: {weather_key}")
            x.append(float(feature_row[result["feature"]]))
            y.append(float(unit[result["response_group"]]))
        recomputed = spearman_rho(x, y)
        if abs(recomputed - float(result["spearman_rho"])) > 5e-10:
            raise ValueError("stored primary Spearman rho does not match structured inputs")


def verify_checksums(root: Path) -> dict[str, Any]:
    checksum_path = root / "CHECKSUMS.sha256"
    records: list[dict[str, str]] = []
    for raw in checksum_path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        digest, relative = raw.split("  ", 1)
        candidate = (root / relative).resolve()
        if root not in candidate.parents or not candidate.is_file():
            raise ValueError(f"checksum path is invalid: {relative}")
        observed = sha256_file(candidate)
        if observed != digest:
            raise ValueError(f"checksum mismatch for {relative}")
        records.append({"path": relative, "sha256": observed})
    if not records:
        raise ValueError("CHECKSUMS.sha256 is empty")
    checksum_names = {record["path"] for record in records}
    actual_names = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and path.name != "CHECKSUMS.sha256"
        and path.relative_to(root).as_posix() not in GENERATED_REPORT_PATHS
        and "__pycache__" not in path.parts
        and path.suffix != ".pyc"
    }
    if checksum_names != actual_names:
        raise ValueError("checksum member set differs from the delivered candidate file set")

    manifest_path = root / "PUBLIC_RELEASE_MANIFEST.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest_records = manifest.get("files", [])
    manifest_names = {str(record["path"]) for record in manifest_records}
    expected_manifest_names = actual_names - {"PUBLIC_RELEASE_MANIFEST.json"}
    if manifest_names != expected_manifest_names:
        raise ValueError("PUBLIC_RELEASE_MANIFEST file set is stale")
    for record in manifest_records:
        path = root / str(record["path"])
        if record.get("sha256") != sha256_file(path) or int(record.get("bytes", -1)) != path.stat().st_size:
            raise ValueError(f"PUBLIC_RELEASE_MANIFEST record is stale: {record['path']}")
    return {
        "checked_files": len(records),
        "manifest_records": len(manifest_records),
        "exact_member_set": True,
        "status": "pass",
    }


def validate_public_inputs(root: Path, *, check_checksums: bool) -> dict[str, Any]:
    data_dir = root / "data"
    missing = [filename for filename in DATA_S_FILENAMES if not (data_dir / filename).is_file()]
    if missing:
        raise ValueError(f"missing required Data S files: {missing}")

    units = read_csv(data_dir / DATA_S_FILENAMES[0])
    weather = read_csv(data_dir / DATA_S_FILENAMES[1])
    primary = read_csv(data_dir / DATA_S_FILENAMES[2])
    prom_2004_excluded = read_csv(data_dir / DATA_S_FILENAMES[13])
    site_year = read_csv(data_dir / DATA_S_FILENAMES[14])
    control = read_csv(data_dir / DATA_S_FILENAMES[15])
    if len(units) != 37 or len(weather) != 114 or len(primary) != 350:
        raise ValueError("public input row counts do not match the documented release")
    if len(prom_2004_excluded) != 80 or len(site_year) != 80 or len(control) != 80:
        raise ValueError("complete sensitivity families must each contain 80 tests")

    primary_ok = [
        row for row in primary
        if row["analysis_run"] == "verified_source_primary" and row["test_status"] == "ok"
    ]
    primary_selected = [row for row in primary_ok if truth(row["selected_primary_q_le_0_10"])]
    prom_2004_excluded_selected = [
        row for row in prom_2004_excluded if truth(row["selected_q_le_0_10"])
    ]
    site_selected = [row for row in site_year if truth(row["selected_q_le_0_10"])]
    if len(primary_ok) != 80 or len(primary_selected) != 23:
        raise ValueError("primary public-input family is not the documented 80-test/23-effect result")
    if len(prom_2004_excluded_selected) != 20 or len(site_selected) != 21:
        raise ValueError("sensitivity selected-effect counts are not the documented 20 and 21")

    validate_primary_rhos(units, weather, primary_ok)
    validate_resampling_family(
        primary_ok,
        q_field="p_permutation_adjusted_bh_by_analysis_run",
        selected_field="selected_primary_q_le_0_10",
    )
    validate_resampling_family(
        prom_2004_excluded,
        q_field="p_permutation_adjusted_bh",
        selected_field="selected_q_le_0_10",
    )
    validate_resampling_family(
        site_year,
        q_field="p_permutation_adjusted_bh",
        selected_field="selected_q_le_0_10",
    )
    validate_resampling_family(
        control,
        q_field="p_permutation_adjusted_bh",
        selected_field="selected_q_le_0_10",
    )

    primary_keys = effect_keys(primary_selected)
    prom_2004_excluded_keys = effect_keys(prom_2004_excluded_selected)
    retained = primary_keys & prom_2004_excluded_keys
    lost = primary_keys - prom_2004_excluded_keys
    new = prom_2004_excluded_keys - primary_keys
    if (len(retained), len(lost), len(new)) != (18, 5, 2):
        raise ValueError("Prom (2004)-excluded sensitivity does not reproduce the 18/5/2 overlap")

    site_map = {tuple(row[field] for field in EFFECT_KEY): row for row in site_year}
    crossing = [
        key for key in primary_keys
        if key in site_map and float(site_map[key]["p_permutation_adjusted_bh"]) > 0.10
    ]
    expected_crossing = {
        ("NASA_POWER", "growing_season", "temp_mean_c", "ALT"),
        ("NASA_POWER", "growing_season", "temp_mean_c", "CL"),
    }
    if set(crossing) != expected_crossing:
        raise ValueError("site-year q>0.10 crossings do not match the two documented seasonal-temperature effects")
    if any("does not redefine the primary analysis" not in row["sensitivity_definition"] for row in control):
        raise ValueError("control-arm reconstruction must remain explicitly secondary")
    if any(
        "does not classify all retained source records as natural infection"
        not in row["sensitivity_definition"]
        for row in prom_2004_excluded
    ):
        raise ValueError("Prom (2004)-excluded sensitivity must not be labeled natural-infection-only")

    report: dict[str, Any] = {
        "schema_version": 1,
        "scope": "sanitized_public_input_validation",
        "data_s_files": len(DATA_S_FILENAMES),
        "row_counts": {
            "analysis_units": len(units),
            "weather_features": len(weather),
            "primary_results": len(primary),
            "prom_2004_excluded": len(prom_2004_excluded),
            "site_year_level": len(site_year),
            "sterile_water_control_arm": len(control),
        },
        "selected_effect_counts": {
            "primary": len(primary_selected),
            "prom_2004_excluded": len(prom_2004_excluded_selected),
            "site_year_level": len(site_selected),
            "prom_2004_excluded_overlap": {"retained": len(retained), "lost": len(lost), "new": len(new)},
        },
        "site_year_q_crossings": [
            {field: value for field, value in zip(EFFECT_KEY, key)}
            for key in sorted(crossing)
        ],
        "public_mode_boundary": (
            "Primary Spearman statistics, permutation p values, BH q values, selection flags, "
            "and release summaries were independently recomputed from supplied structured Data S inputs. "
            "Raw-workbook ingestion, source-paper extraction, and source-PDF redistribution are outside this public-input mode."
        ),
    }
    if check_checksums:
        report["checksums"] = verify_checksums(root)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate the sanitized mycoflora public-input release package.")
    parser.add_argument("--verify-checksums", action="store_true", help="Verify CHECKSUMS.sha256 before reporting success.")
    parser.add_argument("--report", type=Path, help="Write the machine-readable validation report to this candidate-relative path.")
    args = parser.parse_args()
    root = candidate_root()
    report = validate_public_inputs(root, check_checksums=args.verify_checksums)
    if args.report:
        destination = (root / args.report).resolve()
        if root not in destination.parents:
            raise ValueError("--report must remain inside the candidate")
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
