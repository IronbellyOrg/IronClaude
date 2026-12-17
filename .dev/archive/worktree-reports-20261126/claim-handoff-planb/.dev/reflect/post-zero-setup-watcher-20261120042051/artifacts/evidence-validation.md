# Evidence validation (agent: evidence-validator, written by the orchestrator because the agent has no Write tool)
Report validated: adversarial/merged-verdict.md
Total citations: 195. Re-read: 195. Dropped: 0. Passed-through command claim: 1 (check-config exit 2).
The orchestrator re-ran the command claim itself: `uv run superclaude issue-watch check-config` on the host exits 2 with `config_invalid: labels.approval is the Approved issue field now (R35); remove the key` (2026-11-20T04:33Z).
Validator notes on what it checked (a zero-drop pass is suspect): every cited span was opened and compared with the claim; multi-file claims (signal-killed child path, cap check order, fractional-second boundary, repo-name pattern mismatch, R36 grep) were traced end to end. Small imprecisions kept because the claims hold: progress.md:61 (ARCHIVE line is at :62), the `_json`/`_ok` helper names in Note 13, T13 :455 is the TAMPER pattern.
Not checked: the "12359-line diff" figure and the agreement percentages (not file citations).
