# NightLab public scalar dataset — v1.0

The dataset includes 1,746 source-deduplicated historical observations. The CSV and SQLite representations carry identical scalar tables; they are not additive. Missing values are deliberately blank/NULL, not zero. Rows may describe planned or stopped tests; do not treat them as completed runs. The primary evidence key in observations is `(member_sha256, row_no)`. `payload_sha256` identifies the literal archived JSON representation. Hash matches are provenance aids and do not prove physical-run identity.

## Tables

| File / SQLite table | Scope |
|---|---|
| observations | Source-deduplicated scalar observations with archive/member identifiers, local labels, grade, configured context, timing and token counts where available. |
| grade_inventory | Counts of original rubric labels by engine label; not universal pass rates. |
| r14_matched_requests | Ten matched short counting requests. |
| r14_matched_speed | Means and exact-answer counts for five profiles. |
| r10_selected_examples | Selected historical engine observations; metrics differ. |
| r10_placement_retrieval_requests | Seven exact-answer requests, with reported prompt occupancy and prefill/decode intervals. |
| historical_long_context | Thirteen original JSONL long-context observations, excluding duplicated CSV summaries. |
| historical_reasoning_requests | 48 original JSONL records: three profiles with the same 16 task identifiers. |
| historical_reasoning_summary | Original grades and median recorded elapsed/decode metrics. |
| inferssd_native_evidence | Recorded file sizes, host budgets, wall intervals and native counters. |
| r21_experimental_kt | Seven experimental warm-timing profiles, including correctness-verification flags. |
| guard_profile_summary | Sample extrema, across the entire recorded guard interval. |

## Fields and metric interpretation

`context`: configured capacity, not actual prompt size. `configured_power_limit_w`: requested GPU cap, not actual power draw. `recorded_decode_tps`, `engine_predicted_tps` and `recorded_api_tps`: source metrics kept separate; not interchangeable. `recorded_elapsed_s` and `request_seconds`: different source-defined timing intervals; missing values are expected. `original_grade`: archival rubric, not a standardized benchmark label. `first_visible_token_s`: where recorded, delay to visible output. `reasoning_tokens`: present only when explicitly available. `native_decode_positions` and `native_*_read_bytes`: internal counters, not a measured physical SSD transfer rate. `reciprocal_warm_tokens_per_s`: reciprocal of median warm token time, not aggregate throughput. `min_free_ram_mib`, `min_free_vram_mib`: sampled minima. Temperatures are degrees Celsius.

## Provenance and privacy

Private source snapshot SHA-256: `4f8a3610f9ad39b1795b011f41c92778ab12a88763744de0aae933cdb612bb15`. The dataset contains only allowlisted scalar measurements and archival identifiers. It omits free-text prompts, answers, logs, local filesystem paths, account identifiers and model binaries. The separate specialist coding study is excluded. No new experiments were run during publication preparation. Original version manifests, exact upstream revisions and raw sensor series are not distributed. Public data supports audit of the reported arithmetic, not independent validation of every historical grade.

## License

Author-owned benchmark data and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See LICENSE.md for scope.
