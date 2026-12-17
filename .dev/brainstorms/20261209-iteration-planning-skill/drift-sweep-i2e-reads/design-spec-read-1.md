sha256 of the file the reader was given: 8a099e230013b2e576cd63062e5e3aafb1ea728f96e14b4e552e3c44074b6f54
reader prompt: ./artifacts/reader-prompts/design-spec-read-1.md

| Status | Result |
|---|---|
| DONE | Read the "Install-folder hashes" paragraph (design-spec.md line 518) against the code and sent the full report to team-lead. |
| NEXT | None. |

**Findings:**
- **A1:** "every later verb of that run refuses" is wrong. `status` (including `status --final`) and the five verbs that are not built do not refuse a stopped run. The refusal comes only from `state.hold`, called through `refuse_if_stopped` (`state.py:179-192`, `state.py:716-723`). `status` only calls `open_run` (`iterplan.py:2525`).
- **O1:** The text puts the comparison only at the wave's end check. The code also compares at wave start, against the previous baseline, before it records the new one (`workers.py:256-263`).
- **O2:** The hash skips `__pycache__` folders and `.pyc` files (`state.py:233`). The text does not say so.
- **O3:** The config hash covers the resolved team file, not a pointer file, and a later `intake --amend --config <other>` can change which file is hashed (`config.py:128-152`, `iterplan.py:833-834`).
- **N1:** The "until the person reinstalls ... and starts a new run" wording describes a stop the code never clears.

Everything else held: the six hashes, once per wave, exit 4, the `state.json` and `record.md` stop records, and the `--amend-config` baseline reset with its two conditions. I did not read all of `iterplan.py`, nor `review.py`, `qa.py`, `apply.py`, `readycheck.py`, `gh.py`, `rulings.py`, `live.py`, `brief.py`, `render.py`, `tables.py`, `keys.py`, `vocabulary.json` or `ledger.py`. A grep of all `scripts/*.py` found no other use of the install-hash functions.
