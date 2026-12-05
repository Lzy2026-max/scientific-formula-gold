# Core-layer review records

This collection contains the 2,289 unique formula records marked core-eligible by frozen run `ebook30_ocrseed_v2_seed2026081001`. They span 26 books and 1,576 book-page pairs. Frozen machine core eligibility defines the review frame; it does not assert that every reviewed record is valid after human adjudication.

The core review contains all 411 Gold IDs and 736 Silver IDs. The other 56 Silver IDs are outside the frozen core layer. The author's existing signed evidence and later item-level corrections are preserved with their attribution.

## Current outcomes and history

`failure_stage` is the final first failing stage for this release. `initial_failure_stage` preserves the initial judgment. Where Gold has an accepted adjudication for the same formula ID, current core outcome fields follow that authority. Historical notes can describe an earlier disagreement without overriding the current final fields.

Final stage counts are:

| Final first failing stage | Records |
| --- | ---: |
| `candidate identification` | 565 |
| `none` | 488 |
| `formula tree` | 539 |
| `OCR` | 223 |
| `region completeness` | 400 |
| `duplicate` | 3 |
| `target scope` | 26 |
| `M-labels` | 45 |

Each record is counted once at its earliest final failing stage. Consult `phase_distribution.csv` and `provenance.json` for the release's aggregate displays. Do not add overlapping downstream diagnoses to these mutually exclusive first-stage counts.

Among records whose final first failing stage is `none`, 485 are within dataset scope. Use `failure_stage == "none"` together with `dataset_included == true` when counting these records.

Dataset scope and machine fault are separate judgments. An otherwise error-free table constant or figure annotation can remain outside the target dataset. Read `dataset_included` and `scope_ruling` as well as the final failure stage.

| Task | File or fields | Reference |
| --- | --- | --- |
| Inspect final stage counts | `core_review_2289.jsonl`, `failure_stage` | Final release disposition; preserve the dataset-scope distinction. |
| Inspect review history | `initial_failure_stage`, `stage_changed_after_item_review`, `review_note_en` | Historical diagnosis and supplied reasoning; not an alternative final verdict. |
| Compare frozen machine output | `machine_ocr_latex`, `machine_tree_preorder`, `machine_analysis_target`, `machine_m_labels` | Paired outputs for the same `formula_id`. |
| Inspect the tabular review | `core_review_2289.xlsx` | Workbook representation of review fields and statistics. |
| Group records by source | `book_name`, `source_file`, `pdf_page`, `bbox_200dpi_px` | Use canonical `book_name`; `book_title_as_recorded` can retain PDF metadata rather than a title. |

Use `formula_id` to join records across files. Locate the reviewed source using `source_file`, the source-PDF SHA-256 where supplied, the 1-based PDF page, the candidate number and `bbox_200dpi_px` (`x0,y0,x1,y1` at 200 dpi). Gold and Silver use `pdf_page_1based`; the core review uses `pdf_page`. A locator identifies a source location; it is not itself independent verification of the transcription or verdict.

Data license is CC BY 4.0. See `../LICENSE`.

## English evidence and release synchronization

The distributed evidence notes are English translations edited against the author-supplied Chinese review records. The Chinese originals are retained by the curator, rather than distributed in this deposit. `review_pool` and `item_review` in the workbook are synchronized with the JSONL master. Transcription cleanup and English punctuation changes are recorded in `../release_notes/finalization_changes.jsonl`. Frozen machine fields retain their original values.
