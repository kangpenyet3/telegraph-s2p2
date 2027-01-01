"""Validate eval-pool JSONL against the published node limits + quality checks.

Limits (docs/scoring/contribute-evaluation-data): prompt 16..16000 chars,
truth/chosen/rejected 8..32000, row <=64KiB, preference_pair needs non-empty
truth/chosen/rejected, chosen != rejected, truth != rejected, near-duplicate
prompts (>=85% similar) rejected by the node.
A token-F1 baseline is REPORTED, not gated: word-for-word rejected answers
often share more tokens with the reference than natural chosen answers do
(measured 10/40 on this batch), which is exactly why this intent needs a
judgment adapter rather than lexical scoring. Discrimination quality rests on
the human-readable chosen/rejected contrast, checked by independent review.
"""
import json, re, sys
from difflib import SequenceMatcher
from pathlib import Path

def tokens(s): return set(re.findall(r"[a-z0-9]+", s.lower()))
def f1(a, b):
    A, B = tokens(a), tokens(b)
    if not A or not B: return 0.0
    p = len(A & B) / len(A); r = len(A & B) / len(B)
    return 0.0 if p + r == 0 else 2 * p * r / (p + r)

def validate(path):
    errors, rows = [], []
    for i, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip(): continue
        if len(line.encode()) > 64 * 1024: errors.append(f"row {i}: >64KiB")
        try: r = json.loads(line)
        except ValueError as e: errors.append(f"row {i}: invalid JSON {e}"); continue
        rows.append(r)
        for f, lo, hi in [("prompt", 16, 16000), ("truth", 8, 32000), ("chosen", 8, 32000), ("rejected", 8, 32000)]:
            v = r.get(f, "")
            if not (lo <= len(v) <= hi): errors.append(f"row {i}: {f} length {len(v)} outside {lo}..{hi}")
        if r.get("label_kind") != "preference_pair": errors.append(f"row {i}: label_kind")
        if r.get("chosen") == r.get("rejected"): errors.append(f"row {i}: chosen == rejected")
        if r.get("truth") == r.get("rejected"): errors.append(f"row {i}: truth == rejected")
    prompts = [r["prompt"] for r in rows]
    if len(set(prompts)) != len(prompts): errors.append("duplicate prompts")
    for i in range(len(prompts)):
        for j in range(i + 1, len(prompts)):
            if SequenceMatcher(None, prompts[i], prompts[j]).ratio() >= 0.85:
                errors.append(f"near-duplicate prompts rows {i+1},{j+1}")
    wins = sum(1 for r in rows if f1(r["chosen"], r["truth"]) > f1(r["rejected"], r["truth"]))
    return rows, errors, wins

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/language_translation_id_en.jsonl"
    rows, errors, wins = validate(path)
    print(f"rows={len(rows)} errors={len(errors)} baseline_discrimination={wins}/{len(rows)}")
    for e in errors: print("ERROR", e)
    sys.exit(1 if errors else 0)
