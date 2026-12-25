# Generated records kept out of git

A generated file of more than 1,000 lines stays out of git (owner's rule of 2026-12-23) and is listed here with its sha256.

| File | Lines | sha256 | How to make it again |
|---|---|---|---|
| `.dev/audits/fable-consolidated/tools/catalog.json` | 22403 | `a052c984f088749f4b0d1f535c40f261c2ab34c412518cc9c959a349416f2f0a` | `uv run python .dev/audits/fable-consolidated/tools/parse.py` (needs the branch `origin/ironbelly/cleanup-audit` fetched) |

It holds the 1,601 statements of the three audits as parsed, before any merging. Every statement is also in the area files, which are in git.
