"""Select M01 core records and load their archived expression trees."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
with (root / "machine_run/cluster_records.csv").open(encoding="utf-8-sig", newline="") as f:
    ids = {r["formula_id"] for r in csv.DictReader(f)
           if r["is_core_formula"] == "1"
           and "M01" in {t[:3] for t in r["m01_m12_tags"].split(";") if t}}
with (root / "machine_run/formula_trees.jsonl").open(encoding="utf-8") as f:
    selected = [r for r in map(json.loads, f) if r["formula_id"] in ids]
assert len(ids) == len(selected) == 1035
print(f"M01 core records and joined trees: {len(selected):,}")
if selected:
    print(selected[0]["formula_id"], selected[0]["tree_preorder"])

# Filter primary and variant OCR outputs independently using the release audit.
with (root / "machine_run/ocr_artifact_audit.jsonl").open(encoding="utf-8") as f:
    artifacts = {r["formula_id"]: r for r in map(json.loads, f)}
exclude_primary = {k for k, r in artifacts.items() if r["exclude_primary_from_clean_ocr"]}
exclude_variant = {k for k, r in artifacts.items() if r["exclude_variant_from_clean_ocr"]}
assert len(artifacts) == 179
print(f"Literal-token audit: {len(artifacts)} records; "
      f"{len(exclude_primary)} primary and {len(exclude_variant)} variant outputs flagged")
