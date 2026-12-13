#!/usr/bin/env python3
"""Recompute SixFinger 1.0 evaluation metrics directly from results/*.jsonl."""
import json
from pathlib import Path

root = Path(__file__).resolve().parent
summary = json.loads((root / "summary.json").read_text(encoding="utf-8"))

print(f"{'Suite':<32} {'Total':>6} {'Passed':>7} {'Score':>14}")
print("-" * 64)
for entry in summary['suites']:
    rows = [json.loads(line) for line in (root / entry["file"]).read_text(encoding="utf-8").splitlines() if line.strip()]
    assert len(rows) == entry["total"], f"Row count mismatch in {entry['suite']}"
    if "net_score" in entry:
        c = sum(1 for r in rows if str(r.get("verdict", "")).lower() == "correct")
        w = sum(1 for r in rows if str(r.get("verdict", "")).lower() in ("wrong", "incorrect"))
        a = sum(1 for r in rows if str(r.get("verdict", "")).lower() in ("abstain", "abstained", "not_attempted"))
        net = round(100.0 * (c - w) / len(rows), 1)
        assert c == entry["correct"] and w == entry["wrong"] and a == entry["abstained"], f"Count mismatch in {entry['suite']}"
        print(f"{entry['suite']:<32} {len(rows):>6} {c:>7} {net:>+7.1f} (A:{a}, W:{w})")
    else:
        p = sum(1 for r in rows if r.get("passed"))
        pct = round(100.0 * p / len(rows), 1)
        assert p == entry["passed"], f"Pass count mismatch in {entry['suite']}"
        print(f"{entry['suite']:<32} {len(rows):>6} {p:>7} {pct:>13.1f}%")
print(f"\nAll {len(summary['suites'])} JSONL evaluation logs verified cleanly against summary.json.")
