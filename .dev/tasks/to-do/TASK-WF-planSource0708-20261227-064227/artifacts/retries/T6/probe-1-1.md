e8e09d4c22d432dd4ca5ebe8459f0189f1de04e5
family=test-pins-temporary-state
form: a test that asserts a value a later task changes
command: grep -n -E 'not measured yet|trial\[.calls' .dev/eval-workspaces/exp-finding-followups/test_steps.py
coupled: tests
family=plan-hand-steps
form: a hand step that is missing, short or wrong against steps.py
command: grep -n -E 'checks-|Projection|served_models|Exit 1|definition' .dev/eval-workspaces/exp-finding-followups/PLAN.md
50:- The three helper definition files: `.claude/agents/<helper name>.md` in the checkout when it exists, else `~/.claude/agents/<helper name>.md`.
59:4. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py answer_packets trial`, then record the sha256 of the three helper definition files with `sha256sum`. Record it again after every batch of calls of the trial and before the next one (`steps.py verify` cannot pass before a freeze).
69:9. Check that the sha256 of the three definition files is still the one of step 4.
75:15. For every `local/packets/check-trial-<n>.md`, start the reader of entry `<n>` (counted from 1) of the list in `local/rows/checks-trial.json`, then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect trial check <packet> <record>`
76:16. Record in `trial.json`: every call (helper, packet, record path, status, served model, tokens, seconds), the served model seen for each role under `served_models`, and the eight gates. Fill the line `starter confirmed:` above with the date and the call id. When a served model is spelled differently from `pass-rule.json`, correct the spelling there; no number changes.
97:Before the first command: replace the words under `## Projection` with the measured tokens and seconds per answering call and per reader call, the measured items per finding, and the projected number of calls and run time of stage 1 and of stage 2, with at most 5 calls at a time. This file is frozen, so this cannot be done later without a void.
113:8. One check per packet `local/packets/check-1-<n>.md`, by the reader of entry `<n>` (counted from 1) of the list in `local/rows/checks-1.json`, with `verify` around every batch; then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 1 check <packet> <record>`
114:9. `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py decide`. Exit 0: run stage 2. Exit 1: make no stage 2 call, record the reason it printed, and go on with step 9 of the next list.
125:8. One check per packet `local/packets/check-2-<n>.md`, by the reader of entry `<n>` of the list in `local/rows/checks-2.json`, with `verify` around every batch; then `uv run python .dev/eval-workspaces/exp-finding-followups/steps.py collect 2 check <packet> <record>`
130:`steps.py verify` with the served models seen runs before and after every batch. It names any changed frozen file, tracked file outside `.dev/`, export file or helper definition file. A served model that differs from the frozen one is recorded by `collect` as a failed call and never voids a run. If it keeps happening, that is at a second call of a stage served by another model, stop and report to the coordinator.
172:## Projection
coupled: tests
