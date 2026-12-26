3b5e76d6cb678c1ec682e477dda31a3a9a6e292c
Review one task for spec compliance.

Task brief: 
## Task 6: Correct the listed document lines

Depends on: Task 4

Source: Reference 1, "Document lines to correct"; rule R6. Each passage is read at its current line number before it is edited, and is edited only when the code change makes it wrong.

- `docs/swarm/command-reference.md` lines 7 to 8 (global exit-code convention): add that `swarm run` also uses `3` for a partial result.
- `docs/swarm/command-reference.md` lines 65 to 72 (the exit code table of `swarm run`): the row for `0` says the run finished with status `success` (and still covers a launched background job; exit 0 does not promise a merged report); the row for `1` also covers a run that finished with status `failed`; a new row for `3` says enough workers succeeded but not all; rows `2` and `130` stay. The table names the error line `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`.
- `docs/swarm/operator-runbook.md` line 28 (global exit-code convention): the same addition as in the command reference.
- `docs/swarm/README.md` lines 126 to 137 (the passage the source lists as 128 to 136): checked against the new behaviour; a sentence is edited only if it is then wrong. At planning time no sentence there states an exit code that changes; the result of the check is written in `./artifacts/pr-notes.md`.

Acceptance criteria:
- [T6.AC1] The exit code table states the codes 0, 1, 2, 3 and 130 as the table of Reference 1 gives them, the two global lines state 0, 1, 2 and 3 (review finding F4), and no line of `docs/swarm` outside the listed passages is changed (`git diff --stat -- docs/swarm` shows only `command-reference.md`, `operator-runbook.md` and, only if a sentence was wrong, `README.md`).
- [T6.AC2] The test that follows the user guide passes: `tests/swarm/test_e2e_user_guide.py` (no test file under `tests/docs` reads `docs/swarm`).
- [T6.AC3] `./artifacts/pr-notes.md` holds the result of the README check.

Global constraints: 
## Constraints

- Scope is deliverable D5 of the source only (findings C-0466, C-0467). No change for any other deliverable, no new command option, no new field in the job record or the result file. `swarm status` keeps its own exit rule (`src/superclaude/cli/swarm/commands.py` lines 3513 to 3514). The background launcher keeps exit 0 for "launched" (line 1544), and the interrupted exit 130 (line 2443) is not touched.
- Line numbers in this plan were read at commit `8188dc558`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only; Reference 3 holds the current ones.
- The exit codes and the two skill texts land in the same commit and the same pull request (source: "never separated").
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, or a patched `dispatch_wave1` (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-issue1765Part05S-20261226-031152 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing cases (review finding F6). Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares.
- Only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `make lint`, `make sync-dev` and `make verify-sync` (a skill file changes) and the full test run are the executor's gate before the single commit (rule R3). Only the `src/` side of a skill is staged; nothing under `.claude/` is staged.
- An existing test that pins exit 0 for a run that did not succeed is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4). Reference 3 of the source lists the 38 measured tests; a fake dispatch that returns no workers is changed to return successful workers, and its assertion is not weakened.
- Old job records (rule R5): nothing is added to `manifest.json`; `contract_version` stays `"1.0"`; resume never rewrites the job record.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6): under `docs/swarm` only the passages the source lists are corrected, each at its current line number and only when the code change makes it wrong (Task 6). A passage outside that list is never edited; Task 7 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` (approver `COORD-IronClaude, 2026-12-26`) and the raised counts in `tests/ci_support/test_selection_check.py` line 1697, in the same commit. This plan adds no test to such a module (Task 7 checks it).
- A generated record of more than 1000 lines is not committed; Task 7 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. The pull request text says "Refs #1765 (part 05)" and uses no closing word.

Start sha: 3b5e76d6cb678c1ec682e477dda31a3a9a6e292c
Diff against the start snapshot: 
diff --git a/docs/swarm/command-reference.md b/docs/swarm/command-reference.md
index c4c030634..344a1a654 100644
--- a/docs/swarm/command-reference.md
+++ b/docs/swarm/command-reference.md
@@ -5,7 +5,7 @@ Generated against the live `--help` surface; run `uv run superclaude swarm <cmd>
 for the authoritative text in your installed version.
 
 **Global exit-code convention:** `0` success · `1` rule/contract failure · `2` usage
-error. Per-command specifics below.
+error; `swarm run` also uses `3` for a partial result. Per-command specifics below.
 
 **Contents:** [run](#swarm-run) · [scaffold](#swarm-scaffold) · [validate](#swarm-validate)
 · [validate-lenses](#swarm-validate-lenses) · [status](#swarm-status) · [logs](#swarm-logs)
@@ -66,9 +66,10 @@ with exit 1. A run that reaches its workers writes the per-worker outputs, `merg
 
 | Code | Condition |
 |---|---|
-| `0` | Job ran to `terminal` (stub or proxy). stdout ends `swarm run: dispatched job (mode=…, workers=N, results=N)`. The run status (`success` / `partial` / `failed`) is in `return-contract.yaml`; read it with [`swarm status`](#swarm-status). |
-| `1` | Preflight failed (e.g. `imm4.target_too_small`; `inv007.env_missing`; a recipe that is not registered, `normalization.recipe`; a refused file-name template, `output.filename_template`; a refused next-command template, `recommended_next_command_template`). Structured rule block on stderr. Output dir **not** created on IMM-4 failure. Also exit `1`, but with a failed `return-contract.yaml`, the `terminal` state and `done.json` (when the job allows it): a new run that cannot build its transport, and a new run whose only preflight failure is an empty model list (`inv007.env_missing`). This does not hold for `--resume` (a resume that cannot build its transport exits `1` and keeps the earlier files) or for the launching process of `--detached` (it refuses an empty model list and writes nothing). |
+| `0` | The run (new or resumed) finished with status `success` (stub or proxy); stdout of a new run ends `swarm run: dispatched job (mode=…, workers=N, results=N)`. Also: a background job was launched (`--detached`). Exit `0` does not promise a merged report; read `merged_path` in `return-contract.yaml`. |
+| `1` | The run (new or resumed) finished with status `failed`: after its files are written, one line on stderr reads `swarm run: status=<status> succeeded=<M>/<N>; see <contract path>`. Also: preflight failed (e.g. `imm4.target_too_small`; `inv007.env_missing`; a recipe that is not registered, `normalization.recipe`; a refused file-name template, `output.filename_template`; a refused next-command template, `recommended_next_command_template`). Structured rule block on stderr. Output dir **not** created on IMM-4 failure. Also exit `1`, but with a failed `return-contract.yaml`, the `terminal` state and `done.json` (when the job allows it): a new run that cannot build its transport, and a new run whose only preflight failure is an empty model list (`inv007.env_missing`); both then print the `status=failed` line after their own message. This does not hold for `--resume` (a resume that cannot build its transport exits `1` and keeps the earlier files) or for the launching process of `--detached` (it refuses an empty model list and writes nothing). |
 | `2` | Usage error (unknown lens, conflicting input modes, `--detached` without tmux). |
+| `3` | The run (new or resumed) finished with status `partial`: enough workers succeeded, but not all. The same stderr line as for a failed run names the status, the counts and the result file. |
 | `130` | Interrupted with Ctrl-C during a `--tui` run (the terminal is restored and the dispatch thread drained first). |
 
 ### Examples
diff --git a/docs/swarm/operator-runbook.md b/docs/swarm/operator-runbook.md
index 7a560afe6..2205b2818 100644
--- a/docs/swarm/operator-runbook.md
+++ b/docs/swarm/operator-runbook.md
@@ -26,7 +26,7 @@ subcommands:
 All commands run through the project's UV environment — prefix with
 `uv run` per the [Environment Mandate](./runbook.md#environment-mandate-ac-001).
 The global exit-code convention is `0` success · `1` rule/contract failure ·
-`2` usage error; per-command specifics are in the
+`2` usage error (`swarm run` also uses `3` for a partial result); per-command specifics are in the
 [Command Reference](./command-reference.md).
 
 **Sibling OPS docs** (cross-linked where relevant):

New file .dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md (31 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-issue1765Part05S-20261226-042249/artifacts/pr-notes.md):
# Notes for the pull request: issue 1765, part 05

`swarm run` reports failed and partial runs in its exit code and records real times.

## 1. Notice for callers

<!-- TODO: written by Task 7 -->

## 2. Existing tests changed (rule R4)

<!-- TODO: written by Task 7 -->

## 3. Left as it is, on purpose

<!-- TODO: written by Task 7 -->

## 4. Follow-up list (documents)

### Result of the README check (Task 6)

`docs/swarm/README.md` lines 126 to 137 were read against the new behaviour on 2026-12-26. No sentence there is wrong after the change, so the file is not edited:

- "A marker means completion, not that every worker succeeded." Still true: `done.json` is written for `success`, `partial` and `failed` alike; only the exit code now differs.
- "A missing proxy env contract fails the run at transport construction with a clear `missing: …` diagnostic and exit `1`; a new run then leaves `manifest.json`, a `return-contract.yaml` with `status: failed`, the final state ... and, unless switched off, `done.json`". Still true: the exit code stays 1. The run now also prints the line `swarm run: status=failed succeeded=0/<N>; see <path>` after its own message; the sentence does not say otherwise.
- No sentence in the passage states an exit code for a partial run or says that a finished run exits 0.

<!-- TODO: the other passages are listed by Task 7 -->

## 5. Evidence files

<!-- TODO: written by Task 7 -->

Codegraph context
index_state: fresh
checked_at: 2026-12-26T04:32:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
