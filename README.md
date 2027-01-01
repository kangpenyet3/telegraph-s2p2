# Telegraph Season II Part 2 — Evaluation Pool Material (Indonesian ↔ English)

**Track:** Evaluation Pool Material · **Mission:** Consumer Platform / Personal
Agent (LANGUAGE_TRANSLATION is listed under both in the Intent catalogue) ·
**Intent:** `LANGUAGE_TRANSLATION_GENERAL` (judgment family)

40 original Indonesian↔English preference pairs in the exact node format
(`prompt` / `truth` / `chosen` / `rejected` / `label_kind: preference_pair`).
Indonesian is a 270M-speaker language with thin evaluation coverage; these rows
target the failures that actually discriminate translation quality: idioms
(*bikin kangen*, *pura-pura*), dropped negation, numbers/times that must survive
(17.00 WIB, *setengah enam* = 5:30), register (Bapak/Anda), false friends
(*actually*-style traps, *fine* = didenda, *receipt* ≠ resep), and natural vs
word-for-word renderings. Every sentence was written for this entry — no copied
corpus, no leaked/protected material.

## Files
- `data/language_translation_id_en.jsonl` — the 40-row upload file.
- `build_data.py` — source of truth; regenerates the JSONL.
- `validate.py` — checks published node limits (lengths, ≤64KiB/row,
  chosen≠rejected, truth≠rejected, near-duplicate prompts ≥85%). It also
  reports a token-F1 baseline: only 10/40, because word-for-word `rejected`
  answers share more tokens with the reference than natural `chosen` ones —
  evidence this intent needs judgment scoring, not lexical overlap.
- `upload.py` — **dry-run by default**; signs (EIP-191, chain 11155111) and POSTs
  only with `--execute` + a Sepolia burn key in env. No fee/bond to upload.
- `tests/` — unittest suite.

## Reproduce
```bash
python3 build_data.py
python3 validate.py data/language_translation_id_en.jsonl
python3 -m unittest discover -s tests -v
python3 upload.py            # dry run: prints hash + endpoint, sends nothing
```

## Honest limitations
- Rows are single-sentence translations; no long-document or dialogue material.
- Provenance is `human` original writing; rows will be `unverified` class until
  signed/attested per node rules — that is expected and disclosed.
- Pool activation needs ≥3 contributors per intent (node rule); this batch is
  one contributor's distinct material, counted only if it passes review.
- MCP usage evidence + final submission still required (see SUBMISSION.md) —
  not faked here.
