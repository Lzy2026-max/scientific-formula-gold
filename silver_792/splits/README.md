# Silver eligibility sets and held-out partition

The eligibility files and the held-out files serve different purposes.

| File | Records | Meaning |
| --- | ---: | --- |
| `silver_train_351.jsonl` | 351 | All records eligible for training. |
| `silver_eval_325.jsonl` | 325 | All evaluation-reference records; a subset of the training-eligible set. |
| `silver_train_heldout_283.jsonl` | 283 | Training side of the disjoint partition. |
| `silver_test_heldout_68.jsonl` | 68 | Test side of the disjoint partition, drawn only from evaluation-eligible records. |

Use the 283/68 pair for a ready-made train/test experiment. The 351/325 pair is not a disjoint split and must not be presented as one.

The supplied deterministic, book-stratified split targets approximately 20% of evaluation-reference records per book and keeps `tree_duplicate_group` assignments whole. There are no shared formula IDs or duplicate-tree groups between the held-out training and test files. Their union is exactly the 351-record training-eligible pool. All 26 training-only records remain on the training side.

The union spans 20 books. Training spans 19 books and test spans 20; books are shared across the boundary, so this is not a held-out-book evaluation. Gold and Silver have no common formula IDs, but generic formula trees can recur across the sets. Apply further tree, page or book grouping if the intended generalization claim requires it.

`split_manifest.json` records the split method, memberships, per-book counts and checks. These files retain the same per-record evidence and quality semantics as the Silver master. Silver membership and the legacy `m_labels_status = "defect"` do not establish a machine fault. Read final notes for confirmed, corrected or unresolved diagnoses.
