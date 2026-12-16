# SixFinger 1.0 — Public Evaluation Logs

Per-item evaluation outputs and grading records for **SixFinger 1.0** (`https://sixfinger.live`), built by independent AI researcher `sixfingerdev` (Türkiye).

## Summary

| Suite | Sample | Result | File |
| --- | --- | --- | --- |
| Terminal-Bench 2 | 8 tasks | 75.0% (6/8) | `results/terminal_bench_2.jsonl` |
| SWE-bench Verified | 4 tasks | 50.0% (2/4) | `results/swebench_verified.jsonl` |
| AIME 2024 | 10 tasks | 100.0% (10/10) | `results/aime_2024.jsonl` |
| HumanEval+ | 10 tasks | 100.0% (10/10) | `results/humanevalplus.jsonl` |
| MMLU-Pro | 16 tasks | 100.0% (16/16) | `results/mmlu_pro.jsonl` |
| SuperGPQA | 16 tasks | 100.0% (16/16) | `results/supergpqa.jsonl` |
| MATH-500 | 10 tasks | 100.0% (10/10) | `results/math500.jsonl` |
| LongBench v2 | 6 tasks | 83.3% (5/6) | `results/longbench_v2.jsonl` |
| Long-Context 4.9M Archive | 8 tasks | 62.5% (5/8) | `results/longbench_4m9_archive.jsonl` |
| FRAMES | 10 tasks | 50.0% (5/10) | `results/frames.jsonl` |
| RepoBench-Py | 10 tasks | 30.0% (3/10) | `results/repobench_py.jsonl` |
| HLE-Diamond (text-only sample) | 10 tasks | 10.0% (1/10) | `results/hle_diamond_sample10.jsonl` |
| AA-Omniscience v1.1 (SWE domain) | 20 questions | +15.0 net (8 correct, 7 abstained, 5 wrong) | `results/aa_omniscience_v1_1_swe20.jsonl` |
| AA-Omniscience v1.1 (stratified) | 100 questions | +6.0 net (22 correct, 62 abstained, 16 wrong, 20.51% hallucination) | `results/aa_omniscience_v1_1_sample100.jsonl` |

## Verification

Run the included script to recompute every metric directly from `results/*.jsonl`:

```bash
python3 verify.py
```

## Notes

- Every JSONL file contains all evaluated items (both passed and failed/abstained) with per-item IDs, predictions, gold answers, verdicts, and wall-clock durations.
- Full-scale evaluation across the Artificial Analysis Intelligence Index v5.0.2 suite is in progress.
- Contact: `sixfingerdev@gmail.com` · `https://sixfinger.live`
