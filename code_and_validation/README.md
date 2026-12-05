# Frozen code and validation instructions

The executable source is the separate immutable release asset `ocrseed_v2_code.tar.gz`. Its SHA-256 is:

```text
32beb164ede63db063ec22f23210b85472a106ab1ebbec6f63a0243385de72e8  ocrseed_v2_code.tar.gz
```

The frozen `formula_engine.py` SHA-256 is `a62c10495e8f8e7304990579dbd2de12222324439cb748e7e4f5475bbf41dda9`. Preserve the tarball unchanged. These English instructions identify the recorded run and supersede generic examples inside the immutable code README, Those generic examples are not the recorded environment or seed.

## Recorded Linux environment

| Component | Recorded value |
| --- | --- |
| Operating system | Ubuntu 22.04 |
| Python, initial and cross-host runs | 3.10.8 |
| PyTorch | 2.1.2+cu118 |
| torchvision | 0.16.2+cu118 |
| CUDA build | 11.8 |
| pix2tex | 0.1.4 |
| NumPy | 1.26.4 |
| Pillow | 10.3.0 |
| PyMuPDF | 1.28.2 |
| GPU | NVIDIA GeForce RTX 4090, 24 GB, one per host |
| GPU workers per host | 3 |
| Seed | 2026081001 |
| Archived Gold parser-recheck Python | 3.14.6 |

`runtime_addendum.json` supplies the recorded runtime, weight identity and acquisition information. The two pix2tex checkpoint files are `weights.pth` and `image_resizer.pth` under the package's `model/checkpoints/` directory; they are not redistributed. The recorded combined weight SHA-256 is `4122e5a082abd2070018c7234b7ea101e0e04d1073c456e5761468a04af5dd76`. The implementation sorts checkpoint paths, then hashes each basename followed by that file's ASCII hex SHA-256. A lower-bound dependency declaration in the old source is not an environment lock; use the recorded versions when reconstructing this run.

## Full image-to-OCR run

This workflow requires a local directory containing the matching 30 source PDFs. These PDFs are not distributed and are not release assets. Archive-only analysis and the Gold parser recheck below do not require them. Screenshots are the only form of source-page image evidence intended for distribution; a screenshot collection is not a replacement for the complete PDF inputs expected by this wrapper.

Extract the immutable tarball and run from its `code/` directory with the recorded environment active:

```sh
tar -xzf /path/to/ocrseed_v2_code.tar.gz -C /path/to/extracted
cd /path/to/extracted/code
GPU_IDS=0,0,0 bash run_ebook30.sh full /path/to/pdfs /path/to/results 2026081001
```

`GPU_IDS=0,0,0` assigns three worker slots to the same physical GPU 0, matching the recorded per-host arrangement. The `full` wrapper checks inputs, builds the candidate index and produces prefilter audit samples. It then asks the operator to inspect those samples and type `APPROVE` before GPU workers start. This interactive step is part of the frozen wrapper.

Monitor and finalize with the same result parent and seed:

```sh
bash run_ebook30.sh monitor /path/to/results 2026081001
bash run_ebook30.sh finalize /path/to/results 2026081001
```

The run directory is `/path/to/results/ebook30_ocrseed_v2_seed2026081001`. Finalize after all shards complete; the wrapper performs completion checks and writes merged official outputs and its run archive.

## Gold parser and rule recomputation

From the extracted data-release root containing `gold_411/` and `code_and_validation/`, point to the scripts directory in the separately extracted immutable code:

```sh
python -I code_and_validation/gold_parser_recheck.py --gold gold_411/gold_records.jsonl --engine-dir /path/to/extracted/code/common/formula_kb_production/scripts --out-dir gold_recheck_output
```

The script parses archived OCR strings. It does not run image OCR or independently check source pages. It writes a new JSON summary and CSV comparison to `gold_recheck_output/`. The archived `gold_parser_recheck.json` and `.csv` report matches on all 411 Gold trees, analysis targets, machine-label sets and human-label sets using Python 3.14.6. This archived result must be distinguished from a user's newly generated result.

`compare_two_runs.py` compares designated fields from two full-run outputs. Read its field list before interpreting repeatability. The archived comparison refers to the original frozen machine files; release-specific data/documentation checksums have a separate scope.

Code license is MIT under `LICENSE`. Data license is CC BY 4.0 under `../LICENSE`. The [dataset record](https://doi.org/10.5281/zenodo.24425239) remains the DOI for this file update.
