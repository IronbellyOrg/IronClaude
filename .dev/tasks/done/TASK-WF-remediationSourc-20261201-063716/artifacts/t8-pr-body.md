Refs #970

## What this changes

`/sc:closeout` (the command that settles a merged pull request) refused valid verdicts. When a verdict cited a file that the saved evidence lists, `settle.sh` could still say "the evidence does not list this file" and stop with `why=no_verdict`. The cause: a check piped the evidence table into `grep -q` with `printf`. `grep -q` quits at the first match, `printf` is then killed with a broken-pipe signal (status 141), and under `set -u -o pipefail` the whole check reads as "not found". It only happens when the table is larger than what one pipe write holds, so the bigger the evidence, the more often it fails, and a file listed early is hurt most.

The fix passes the text to the reader as a here-string (`grep ... <<<"$text"`), so there is no writer process left to kill. `pipefail` stays on, `set -e` was not added, and no `|| true` was added.

## The 15 early-exit pipelines (audit)

Line numbers are those of `settle.sh` before this change. Only the first five consume the pipeline status, so only they can cause a refusal. The ten assignment-form sites are NOT the cause (the value they capture is correct and its status is unused); they were converted anyway because the issue asked for all 15, and each gives byte-identical output (checked on empty input, no match, no trailing newline and an empty first line, 90 comparisons covering all ten sites in `artifacts/t4-equivalence.log`).

| Line | Form | Status consumed | Input size class | Decision |
|---|---|---|---|---|
| 140 | `if ! printf \| grep -Fxq` | yes | small (reason codes of the settle reference) | converted to a here-string |
| 285 | `if printf \| grep -Fxq` (closing numbers) | yes | small (issue numbers) | converted to a here-string |
| 286 | `printf \| grep -Fxq` (body references) | yes | large (one line per reference in the PR body) | converted to a here-string |
| 288 | `elif printf \| grep -Fxq` (body references) | yes | large (same lines) | converted to a here-string |
| 586 | `if ! printf \| grep -Fxq` (evidence table) | yes | large (45 KB for PR 964, 180 KB in the new tests) | converted to a here-string (the reported failure) |
| 130 | `line=$(printf \| grep \| head -n 1)` | no | small | converted: here-string, `sed -n 1p` reads all input |
| 139 | `why=$(printf \| tr \| sed \| head -n 1)` | no | small | converted: here-string, `sed -n 1p` |
| 304 | `hit=$(printf \| awk '...exit')` | no | small (logins) | converted: here-string into awk |
| 559 | `err=$(printf \| grep \| head -n 1)` | no | small | converted: here-string, `sed -n 1p` |
| 572 | `st=$(printf \| awk '...exit')` | no | large (evidence table) | converted: here-string into awk |
| 583 | `st=$(printf \| awk '...exit')` | no | large (evidence table) | converted: here-string into awk |
| 595 | `st=$(printf \| awk '...exit')` | no | large (evidence table) | converted: here-string into awk |
| 616 | `name=$(gh api ... \| head -n 1 \| tr -d '\r')` | no | small | converted: capture first, then two parameter expansions (first line, strip carriage returns) |
| 783 | `PR_TITLE=$(jq ... \| head -n 1)` | no | small | converted: capture, then keep the first line by expansion |
| 1044 | `word=$(printf \| head -n 1 \| awk)` | no | small | converted: `sed -n 1p` on a here-string |

## Tests

New tests in `tests/skills/test_closeout_protocol.py` (all use the existing fake gh harness; nothing touches a real GitHub issue, report entry or Orca task):

- `test_verdict_accepts_a_listed_file_when_the_evidence_table_is_large`: 4 cases on a 180000-byte table (9 extra PRs with 100 long paths each). On the old script 3 cases fail with exit 1, `why=no_verdict` and "verdict refused" (the target PR's first file, a middle PR's file, a target plus linked case); the fourth, the last file of the last PR, passes before and after (over-fix guard). On the fixed script all 4 pass (`artifacts/t1-unfixed-run.log`, `artifacts/t3-fixed-run.log`).
- `test_verdict_still_refuses_an_unlisted_file_when_the_evidence_table_is_large`: 3 cases (absent file, listed path with its last character cut off, a file listed only under another PR); refused with no writes before and after the fix.
- `test_links_stay_closing_when_the_pr_body_holds_many_references`: 2 cases (`closing` and `refs`) with 21000 references in the PR body; the old script printed `links=none`, the fixed one `closing` and `refs` (`artifacts/t2-unfixed-run.log`).
- `test_settle_script_has_no_early_exit_pipe_from_printf`: a static scan that fails when a `printf` is piped straight into `grep -q` (any flag group), `head -n`/`head -N`, or `awk` with `exit`. It reports 10 hits on the old script and 0 on the fixed one (`artifacts/t5-old-script-scan.log`).
- `test_closeout_has_no_plugin_mirror` in `tests/commands/test_closeout_command.py` (see the plugin section).

## Replay of the real PR 964 refusal

The saved artifacts of the live PR 964 closeout were still on disk, so the replay uses them unchanged (recovered, not reconstructed; only the repository name on the two header lines is mapped to the test harness repository). The parsed evidence table is 45651 bytes. The old script refuses with `why=no_verdict` and the exact text from the report ("PR #964 is cited with a file the evidence does not list: tests/skills/test_model_alias_policy.py"), for each of the two cited files alone and for both. The fixed script settles the issue (`ISSUE settled ... how=left_open note=posted`, because the PR 964 verdict is `not_done`). Only the fake gh was used, so no live GitHub, issue or Orca write happened (`artifacts/t7-replay.md`, `artifacts/t7-replay.py`).

## One decision for the issue owner (already applied, easy to reverse)

Line 616 (`merger_name`) is pinned by a row of the write-verb table in `tests/skills/test_worker_contract.py` (`WRITE_VERB_CLASSIFICATION`), keyed on the exact text of the line. This change keeps the conversion, because the issue asks for all 15 pipelines, and replaces that one row key with the new text of the line (value unchanged). That is why `tests/skills/test_worker_contract.py` is in the file list although the issue did not name it. If you prefer to leave line 616 untouched: revert that line and that one row (the other 14 sites do not depend on it) and mark row 616 of the table above as "kept: its text is pinned by the write-verb test".

## Plugin delivery parity

The Claude plugin copy under `plugins/superclaude/` is a hand-maintained partial mirror and holds no closeout command or skill, so there is no plugin `settle.sh` to keep in step (Option A: record and pin the absence). `test_closeout_has_no_plugin_mirror` pins it; if a mirror is ever added, replace it by a byte-parity test over `scripts/settle.sh`. Option B (add a mirror) is documented as the alternative and stays the owner's choice, so the plugin parity item of the issue is not closed by this PR alone. `make build-plugin` could not run here (`plugins/superclaude/manifest/metadata.json` is missing in this checkout; it fails before building and this change did not touch `plugins/`), so no byte comparison was done and none is claimed (`artifacts/t6-build-plugin.log`).

## Existing installs

The skill is delivered by `superclaude install`. Installs that already have the old `settle.sh` get this fix only after `superclaude update` or `superclaude install --force`.

## Checks run

- Whole suite, `uv run pytest`, with the pinned `ruff==0.15.20` and a clean git environment: 27779 passed, 83 skipped, 2 xfailed, 0 failed. A first run in an unprepared workspace had 3 failures that this change did not cause (two ruff tests with no `ruff` module in the venv, one `git add` rejected by this workspace's global git ignore rules); the same 3 fail on a copy of the tree with the changed files restored to the previous commit (`artifacts/t8-gates.log`).
- `make lint` passes, `make verify-sync` passes, `bash -n` on `settle.sh` passes. `uv run mypy` on the two closeout test files reports the same 5 errors as before any edit and no new one.
- The closeout tests and the write-verb tests: 1083 passed.

## Generator-Constraint Considered

This PR changes how `settle.sh` reads its own verdict cross-check; it adds no new gate or validator and widens none. The cross-check stays as strict as before (a file that is not listed is still refused with no writes, covered by the three refusal cases); only the false refusal of a listed file is removed. There is no generator-side constraint to weigh beyond keeping `pipefail` on, which this change does.

## Follow-ups (not done here)

- `src/superclaude/skills/sc-crash-recovery/scripts/bootstrap_scan.sh` line 126 pipes `find` into `head -5` under `set -euo pipefail`, the same early-exit shape; it may fail on a large `to-do` folder.
- `grep -Fxq` returns 1 for "no match" and 2 for an error, and a failed here-string write is not told apart; today both read as "not listed". Telling them apart would turn a real read error into a clear message.
- `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` line 297 advertises `/sc:closeout` although the plugin ships no closeout command.
- Plan-review follow-ups (medium or lower, recorded in the package): the mypy baseline is only checked by message in the gates (line numbers move when tests are inserted), the static scan looks at `printf`'s direct reader only and misses forms such as `grep --fixed-strings -q` and `head -n "$k"`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
