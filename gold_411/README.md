# Gold reference records

Gold contains 411 accepted records with unique `formula_id` values, 399 distinct formula trees, 18 source textbooks and 340 book-page locations. Each record links an author-reviewed transcription, the accepted formula structure and human M labels to the frozen machine output.

| File | Use |
| --- | --- |
| `gold_records.jsonl` | Human transcription, accepted tree and labels, quality judgments and review evidence. |
| `machine_formula_records.jsonl` | Paired frozen machine records joined by `formula_id`. |
| `machine_formula_trees.jsonl` | Paired machine trees, analysis targets and labels. |
| `schema.json`, `provenance.json`, `SHA256SUMS.txt` | Field definitions, provenance and integrity checks. |

For transcription evaluation use `human_transcription_latex`. For accepted formula-tree reference use `machine_tree_preorder`, reviewed as faithful to the page in these accepted records. For pattern prediction use `human_m_labels`. `machine_analysis_target_preorder` records the engine's chosen analysis subtree; do not treat that selection alone as an independently adjudicated optimum.

Gold records have accepted machine structures and labels. `gold_accepted` and `frozen_version_review_outcome` identify accepted outcomes. Where these IDs also occur in the core review, the final core fields follow the accepted Gold adjudication; initial judgments remain historical.

No `formula_id` is shared with Silver. Three generic tree forms occur in both sets at different source locations. Record-ID separation is therefore insufficient for strict formula-level leakage isolation; group by tree when that is required.

The archived parser recheck reports agreement on all 411 trees, analysis targets, machine-label sets and human-label sets. This recomputes parsing and rules from archived OCR text. It is neither an OCR rerun nor independent verification of the author review. See `../code_and_validation/README.md`.

Use `formula_id` to join records across files. Locate the reviewed source using `source_file`, the source-PDF SHA-256 where supplied, the 1-based PDF page, the candidate number and `bbox_200dpi_px` (`x0,y0,x1,y1` at 200 dpi). Gold and Silver use `pdf_page_1based`; the core review uses `pdf_page`. A locator identifies a source location; it is not itself independent verification of the transcription or verdict.

Data license is CC BY 4.0. See `../LICENSE`.

## Canonical review batches and transcription cleanup

`review_cohort` uses the six codes declared in `schema.json`. Original batch categories and previous English aliases are mapped in `../localization/controlled_vocabulary_crosswalk.csv`. Numeric suffixes identify source batches, not present subgroup counts. The cleanup removes one unmatched terminal backslash from each of 23 curated transcriptions and synchronizes the matching core-review transcription. Frozen OCR text, trees and labels are unchanged; record-level changes are logged in `../release_notes/finalization_changes.jsonl`.
