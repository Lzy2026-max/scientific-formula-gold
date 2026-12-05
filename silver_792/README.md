# Silver diagnostic records

Silver contains 792 records from an error-enriched review pool spanning 22 textbooks and 617 book-page locations. Records link reviewed transcriptions and trees to frozen machine outputs and the author's diagnostic and adjudication notes. Some label-review cases accept the machine label set; the final adjudication records this outcome.

| `final_status` | `tree_verdict` | Records | Permitted reference use |
| --- | --- | ---: | --- |
| `usable` | `faithful` | 325 | Training and evaluation reference. |
| `train_only` | `faithful_source_merged` | 26 | Training only; source adjacency or merging limits evaluation use. |
| `tree_distorted` | `broken` | 109 | Diagnostic study; exclude the final tree and labels from reference targets. |
| `engine_gap` | `excluded_engine_gap` | 332 | Diagnostic study of unsupported constructs; exclude from reference targets. |

There are 351 training-eligible and 325 evaluation-reference records. `usable_for_eval` is a target-quality flag, not a held-out assignment. Every evaluation-eligible record is also training-eligible. The separate `splits/` files provide a disjoint 283/68 training/test partition.

| Task | File or fields | Interpretation |
| --- | --- | --- |
| Train on eligible targets | `silver_records.jsonl`, `usable_for_train == true` | Use `latex`, `tree_preorder` and `m_labels`; retain the `train_only` distinction. |
| Evaluate on eligible reference trees | `usable_for_eval == true` | Use the held-out partition when fitting and testing on this collection. |
| Study structural loss | `loss_kinds`, `engine_gap_kind`, `tree_verdict` | Diagnose final tree limitations; these are distinct from the original machine diagnosis. |
| Inspect a recorded diagnosis | `defect_locus`, `machine_record_note`, `m_label_adjudication` | Read the final note to distinguish a confirmed fault, a correction and unresolved disagreement. |
| Inspect paired outputs | `machine_formula_records.jsonl`, `machine_formula_trees.jsonl` | Join by `formula_id` to the same frozen machine record. |

## Diagnostic categories and labels

`defect_locus` records a diagnostic category, not proof that a machine fault was confirmed. Category totals are:

| Recorded diagnostic category | Records |
| --- | ---: |
| `Formula tree` | 551 |
| `OCR` | 166 |
| `M labels` | 75 |

`machine_record_note` records the diagnosis of the original machine output. It may preserve a historical suspicion or a later correction. The published final tree state is given by `tree_verdict`, `final_status`, `latex` and `tree_preorder`; adjudication notes state the outcome and remaining uncertainty. Do not infer a current tree error solely from an earlier note or the category name.

M01–M12 are structural-pattern labels, not an error taxonomy. A matched pattern does not by itself establish a machine error. The legacy value `m_labels_status = "defect"` means that at least one M structural pattern is present; it does not mean that the machine is faulty. `no_defect` denotes an empty structural-pattern label set on a faithful tree, not a blanket machine-correctness judgment. Read label sets together with the final review evidence and quality fields.

`m_labels_origin` distinguishes the recorded label-adjudication route. `tree_verdict_basis` distinguishes the verification stage. An empty label set must be interpreted alongside its tree quality and review evidence.

## Splits and provenance

Eleven duplicate-tree groups comprise 24 records. `tree_duplicate_group` marks them for grouping or deduplication. The held-out split keeps groups whole, with no formula-ID or duplicate-group overlap between its training and test files. Its union covers 20 books; training covers 19 and test covers 20. This is not a held-out-book benchmark.

No formula IDs are shared with Gold, but three generic tree forms occur at different Gold and Silver source locations. For stricter cross-set leakage control, group by final tree as appropriate to the task.

Use `formula_id` to join records across files. Locate the reviewed source using `source_file`, the source-PDF SHA-256 where supplied, the 1-based PDF page, the candidate number and `bbox_200dpi_px` (`x0,y0,x1,y1` at 200 dpi). Gold and Silver use `pdf_page_1based`; the core review uses `pdf_page`. A locator identifies a source location; it is not itself independent verification of the transcription or verdict.

This is a selected diagnostic collection, not a random sample. Category and quality counts describe these records only. Schema, provenance and checksums are supplied in `schema.json`, `provenance.json` and `SHA256SUMS.txt`.

Data license is CC BY 4.0. See `../LICENSE`.

## Frozen extract columns and canonical vocabulary

In `machine_formula_trees.jsonl`, `tree_preorder` and `parse_mode` match the frozen machine tree with the same `formula_id`. `fidelity_status` is the frozen `tree_fidelity_status`; `tree_preorder_final` is the curated `tree_preorder` from `silver_records.jsonl`. The latter is not an additional frozen machine result. The master Silver `parse_mode` describes the retained curated structure and need not equal the frozen machine parse mode.

`review_method` uses five canonical English categories declared in `schema.json`. `source_title_en` has one canonical title per source identifier. The crosswalk is in `../localization/controlled_vocabulary_crosswalk.csv`. Two curated transcriptions had an unmatched terminal backslash removed; their matching `latex` fields and all eligibility/holdout copies were synchronized. Split memberships, trees and labels are unchanged.

`m_labels_status` is a deprecated legacy field: `defect` denotes pattern presence, not a machine error. Use `m_labels` together with `tree_verdict`, `final_status` and the recorded adjudication when selecting structural references.
