# NightLab — How far can an 8 GB GPU go?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25188623.svg)](https://doi.org/10.5281/zenodo.25188623)

**Research Report v1.0 · 14 December 2026 · Tom Goossens**

Independent observational research on local language-model inference using an RTX 3060 Ti (8 GB VRAM), Ryzen 7 5700X3D, and 32 GB DDR4 RAM. This is the first public edition, not peer-reviewed research or a universal engine leaderboard.

## Findings

- Matched 9B short counting requests: 54.64 → 64.27 decode tokens/s at configured GPU caps of 120 → 140 W (+17.62%; two requests each, all exact).
- A 32,768-token retrieval configuration processed 30,555 reported prompt tokens and returned the exact expected answer in 21.703 seconds (including prefill, excluding model startup).
- InferSSD produced the exact counting answer with the recorded 72.398 GiB Flash-Next file set, at 516.77 seconds including preflight/startup. This demonstrates feasibility on one synthetic task, not interactive performance or general model quality.
- An experimental KT-kernel/PyTorch GGUF forward path improved reciprocal median warm-token timing by 6.21×. Full-model numerical parity remains unverified. It is not a validated production inference result.
- Three historical 16K reasoning-budget profiles show a rise from 6 to 9 original PASS grades out of 16 tasks; five results per profile require review. Median recorded elapsed time increases from 0.604 to 12.788 seconds. This is an observational comparison of archived configurations.

## Read and explore

- [Hugging Face benchmark dataset](https://huggingface.co/datasets/tripax/nightlab-local-inference-benchmarks)
- [LinkedIn research announcement](https://www.linkedin.com/feed/update/urn:li:activity:7538204993581907968/)

- [Online interactive dashboard](https://upgraz.github.io/nightlab-local-inference/NightLab-Dashboard.html)
- [Zenodo publication](https://doi.org/10.5281/zenodo.25188623)

- [Full report (PDF)](NightLab-Research-Report-v1.0.pdf)
- [Offline dashboard](NightLab-Dashboard.html) — download and open locally, no network required.
- [Data documentation](DATASET.md)
- [Public SQLite database](data/NightLab-Public.sqlite) and CSV tables in `data/`.
- `reproducibility/check_metrics.py` recalculates selected published metrics from the distributed CSV files using Python's standard library.
- `SHA256SUMS.txt` checks file integrity.

## Evidence and limits

The private consolidated snapshot had 123,533 evidence rows and 3,818 observation rows. Source-member hash and row-index deduplication yields 1,746 observations (1,669 distinct literal payloads). These are not independent physical trials. Regrades, overlapping summaries and different representations remain possible. A historical audit verified 532,576 key/payload matches across 17 previously skipped exports with no unresolved pairs; this verifies archive coverage, not trial independence. Names follow archived local labels; exact upstream identities and per-run software versions are not all established. Power caps are not measured energy. No claims of universal engine superiority or fully reproducible upstream runtime are made.

No private database, original prompts/answers, raw logs, source model weights, executables or proprietary third-party code are included. Published tables are scalar extracts from project evidence. The report's numerical results can be recalculated from those tables; replicating the physical experiment requires further version/configuration verification.

## Citation

Goossens, T. (2026). *NightLab: How far can an 8 GB GPU go? A study of local AI inference on consumer hardware*, v1.0, 14 December 2026. [10.5281/zenodo.25188623](https://doi.org/10.5281/zenodo.25188623).

Copyright and licensing: the author-owned report, benchmark data and documentation are licensed under CC BY 4.0; the original dashboard code and numerical checking script under MIT. See [LICENSE.md](LICENSE.md). Third-party rights remain unaffected.
