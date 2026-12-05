# Formula trees from textbooks and monographs

This dataset organizes formulas from 30 textbooks and monographs as expression trees and overlapping M01–M12 structural labels. The labels describe variable separation, variable overlap, function nesting and normalized subtree shapes. Formula identifiers connect the machine outputs to source locations, human verification and error diagnoses.

| Directory | Contents |
| --- | --- |
| `machine_run/` | 31,482 formula records, 30,067 parsed trees and their structural index. |
| `gold_411/` | 411 accepted source-page-reviewed records and paired machine outputs. |
| `silver_792/` | 792 diagnostic records, reference-quality fields and split files. |
| `core_review_2289/` | Final review outcomes for all 2,289 machine-core records, a synchronized workbook and stage counts. |
| `code_and_validation/` | Validation scripts, archived results and instructions for the separate frozen code asset. |
| `screenshots/` | Five cropped source examples used to resolve diagnostic inconsistencies; `manifest.csv` supplies locators and hashes. |
| `figures/` | Three manuscript figures and distribution source counts; Figure 1/2 in PNG and SVG, Figure 3 as the original-resolution PNG. |
| `localization/` | Field, filename and signature crosswalks; bilingual-review coverage. |

## Start here

Download `textbook_formula_trees_v1.0.1.zip` from the GitHub Release assets and extract the complete archive. Open a terminal in the extracted directory and run `python reuse_example.py`. The example selects 1,035 M01 core records and joins them to their full trees. It requires the `machine_run/` files included in the archive. `source_catalog.csv` connects source identifiers to canonical book names and archived PDF fingerprints. Source PDFs are not distributed.

Silver contains 325 evaluation-reference records and 26 additional training-only records. The 351/325 eligibility files overlap. For a disjoint experiment use `silver_train_heldout_283.jsonl` and `silver_test_heldout_68.jsonl`. The remaining 109 `tree_distorted` and 332 `engine_gap` records support diagnosis.

`defect_locus` records the diagnostic category. Some label-review cases conclude that the machine labels are correct; read the final note and adjudication. The legacy `m_labels_status = "defect"` means that a structural pattern is present, rather than that the machine is faulty. The schemas define these fields.

## Release identity

The machine output comes from frozen run `ebook30_ocrseed_v2_seed2026081001`. The dataset record is https://doi.org/10.5281/zenodo.24425239. This is package revision 1.0.1, prepared to replace the files in that existing record. `release_statistics.json` contains the reconciled totals; `release_notes/finalization_changes.jsonl` records the changes to final review fields. Original reviewer identities, signatures and dates remain attributed to their original review. English evidence has undergone AI-assisted bilingual editing against the archived Chinese text.

The immutable executable source is supplied separately as `ocrseed_v2_code.tar.gz`. See `code_and_validation/README.md` for the recorded environment and commands. Verify release files with `SHA256SUMS.txt`; fingerprints in original run manifests identify historical artifacts.

Dataset curation, annotations and documentation are covered by CC BY 4.0 under `LICENSE`. Source expressions and screenshots retain their source attribution. Code is covered by MIT under `code_and_validation/LICENSE`.

## English release and consistency corrections

Review prose and selected display vocabulary were initially translated from Chinese with Argos Translate 1.9, then edited against the Chinese records with AI assistance. The original Chinese evidence is retained by the curator; this deposit distributes the English evidence and translation crosswalks. Original human signatures identify the source-page reviews, not the translation editing.

English punctuation is normalized across structural display fields and their signature crosswalks. `localization/controlled_vocabulary_crosswalk.csv` defines six Gold review-batch codes and five Silver review-method categories. Numeric suffixes in batch codes identify the original batches, not current subgroup counts. Source identifiers, mathematical tree strings and frozen OCR text retain their recorded values. Historical `before` values in correction logs preserve their original spelling and punctuation.

The Silver tree extract is a paired view: `tree_preorder`, `parse_mode` and `fidelity_status` come from the frozen machine tree; `tree_preorder_final` comes from the curated Silver tree. The 84 parse-mode corrections restore agreement with the frozen records. Unmatched terminal backslashes were removed from 23 Gold and two Silver curated transcriptions; the changes are logged in `release_notes/finalization_changes.jsonl`.

`machine_run/ocr_artifact_audit.jsonl` flags 179 records containing the literal `[object Object]` or a bracketed variant in at least one OCR output. Of these, 177 contain `[[object Object]]`; ten had a frozen OCR quality status of `passed`. Join this audit by `formula_id` and apply `exclude_primary_from_clean_ocr` or `exclude_variant_from_clean_ocr` to the corresponding OCR field. The audit preserves the frozen text and quality status. It does not establish the origin of the literal. None of the 179 records belongs to Gold or Silver.

`machine_run/merge_summary.json` now reports post-index core primary counts matching `class_counts.csv`; its original pre-index placeholder is retained explicitly as provenance. Absolute paths in archived run metadata refer to the original processing hosts. They are not download locations or required local paths.
