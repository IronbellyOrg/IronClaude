dd4b09ca1ccba335f7621e6182584f4d1e5a63da
Review one task for spec compliance.

Task brief: 
## Task 5: Correct the listed document lines

Depends on: Task 4

Source: Section 1, "Document lines to correct"; Section 2, "Document lines". Each passage is read at its current line number before it is edited, and is edited only when this plan's code change makes it wrong.

- `docs/swarm/command-reference.md` lines 251 to 252 (exit line of `swarm kill`; the source lists 248 to 249): "nested tmux" is removed from the reasons for exit 2, and one sentence states the known limit of Task 2 (typed inside the job's own tmux session the command can end before it writes the final state).
- `docs/swarm/command-reference.md` line 270 (the `merged.md` row of the artifact table; the source lists line 267, which is now the `manifest.json` row): the row gains that a worker that did not succeed keeps its heading with no text. The `manifest.json` row on line 267 is not changed; `./artifacts/pr-notes.md` records this reading of the source's line number.
- `docs/swarm/operator-runbook.md` lines 254 to 255 (exit codes of kill): "nested tmux" is removed.
- `docs/swarm/env-readiness.md` lines 154 to 157 (the source lists 155 to 156): the sentence that the script "mirrors this contract" is replaced by one that says the script calls `read_env()` itself, so its verdict is the command's own, and that "ready" covers the default variable names and the environment's model slots only.
- The attach lines (`docs/swarm/command-reference.md` lines 231 to 234, `docs/swarm/operator-runbook.md` line 282) stay as they are: attach still refuses inside tmux.

Acceptance criteria:
- [T5.AC1] `git diff --stat -- docs/swarm` shows only `command-reference.md`, `operator-runbook.md` and `env-readiness.md`, and the diff touches only the four passages above.
- [T5.AC2] After the edit no line about `swarm kill` under `docs/swarm` gives "nested tmux" as a reason for exit 2 (`grep -n -i 'nested' docs/swarm/*.md` shows only the attach and launch lines: `command-reference.md` attach, `operator-runbook.md` attach, `runbook.md` line 189, `user-guide.md` line 540).
- [T5.AC3] The test that follows the user guide passes: `tests/swarm/test_e2e_user_guide.py`.

Global constraints: 
## Constraints

- Scope is part 06 of the source only (findings C-0470, C-0638, C-0468, C-1152): three separate parts, each with its own tests. One passing part does not stand in for another. No new command option, no new field in any file a run writes.
- Line numbers in this plan were read at commit `14e7011bc`. Line numbers inside Section 1 of `./source.md` are older and are leads only; Section 2 of the source holds the current ones.
- Not changed: `src/superclaude/cli/swarm/merge.py` (it has a written limit on its content and length, enforced by tests); `session_name` in `src/superclaude/cli/swarm/tmux.py` (it names new sessions and appears in messages); the "tmux available" check of launch (`src/superclaude/cli/swarm/commands.py` line 1469) and of attach (line 4280); `list_swarm_sessions`. No old file in an output folder is deleted.
- No model call and no real swarm run. The job-control test that uses a real tmux server starts only `sleep`, uses a private socket folder (the `TMUX_TMPDIR` variable) with the `TMUX` variable removed, ends its own server when done, and is skipped when the tmux program is missing. The readiness tests give the script a made-up key value and never a real one. Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first: each new test is run before its code change and must fail for the reason the task gives, unless the task says the case passes today. A case that passes today is its own test case and is named as passing in the failing evidence.
- Evidence: the failing run and the passing run of each task are saved as Markdown summaries under `./artifacts/` with `superclaude evidence capture --kind pytest --out <file> --owner TASK-WF-part06Source-20261226-084437 -- <the pytest command>`. Each failing run passes `-rA` to pytest, so the summary names the passing and the skipped cases. Raw output is not placed under `./artifacts/`.
- "Pass" for a test file means no failure and only the skips the test file itself declares. A skipped tmux test is not proof: when the real-tmux test of Task 1 is skipped, `./artifacts/pr-notes.md` says so.
- Only the test files a task names are run while building. `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect`, `make lint`, the format check, `make sync-dev`, `make verify-sync` and one full test run are the executor's gate before the single commit.
- No existing test is loosened. The one test that pins the old behaviour (`test_kill_tmux_unavailable_exits_usage`, `tests/swarm/test_kill_cmd.py` line 104) is changed in Task 2 and named in `./artifacts/pr-notes.md` with the reason.
- Documents: under `docs/swarm` only the passages Task 5 lists are corrected, each read at its current line number and edited only when this plan's code change makes it wrong. A passage outside that list is never edited; Task 6 names each such passage in `./artifacts/pr-notes.md` as a follow-up.
- Continuous integration: a new test id in a `tests/swarm` module marked `imm` or `inv` is collected by two lanes and needs a keep row in `tests/ci_support/ledger.yaml` and raised counts in `tests/ci_support/test_selection_check.py` (the line that holds `len(keep) == 219`), in the same commit. This plan adds tests only to four unmarked modules (Task 6 checks it).
- A generated record of more than 1000 lines is not committed; Task 6 lists each such file with its sha256 in `./artifacts/raw-records.md`.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged. One commit and one pull request, whose text says "Refs IronbellyOrg/IronClaude#1765 (part 06)" and uses no closing word; the text also includes from `./artifacts/pr-notes.md` the three limits that Section 2 of the source, "Standing limits for this part", names (review finding F3). No GitHub issue is created.

Start sha: dd4b09ca1ccba335f7621e6182584f4d1e5a63da
Diff against the start snapshot: 
diff --git a/docs/swarm/command-reference.md b/docs/swarm/command-reference.md
index 3a2b6ba5e..d3c894836 100644
--- a/docs/swarm/command-reference.md
+++ b/docs/swarm/command-reference.md
@@ -249,7 +249,9 @@ already-terminated job is a clean no-op.
 | `--output` | DIR | When supplied, also flips `<DIR>/.swarm-state.json` to `terminal` and writes `done.json` with `terminal_status=killed`, so polling consumers observe the termination. Omitted → only the tmux session is torn down. |
 
 **Exit:** `0` terminated cleanly OR no live session present · `2` usage error (tmux
-missing, nested tmux, illegal `JOB_ID`, or `--output` not a directory).
+missing, illegal `JOB_ID`, or `--output` not a directory). Known limit: typed inside
+the job's own tmux session, the command can be ended together with that session
+before it writes the final state; run it from another terminal.
 
 ---
 
@@ -267,7 +269,7 @@ contains the four observability files, the per-worker outputs, `merged.md`,
 | `manifest.json` | JSON | `contract_version`, `job_id`, `resolved_lens_entry` (durable lens snapshot), `preflight` (`target_checksum` / `workers_requested` / `transport_kind`), `caller_metadata` (`suspect` / `tier`), `accepted_delimiters` (the job's open and close target markers, restored on `--resume`), and seven more job settings restored on `--resume`: `accepted_amalgamation_mode` (merge mode), `accepted_status_policy` (status rule), `accepted_recipe` (recipe; with `--force-relens` the recipe comes from the current lens instead), `accepted_schema_version` (schema version), `accepted_salvage` (salvage switch), `accepted_base_url_env` and `accepted_api_key_env` (the names of the two proxy variables; names only, never values). |
 | `<lens>-NN-<model>.final.md` | Markdown | One normalized worker output per worker (Wave 2 recipe output). |
 | `<lens>-NN-<model>.meta.json` | JSON | Per-worker sidecar; `--resume` skips workers whose sidecar reports `status=success`. |
-| `merged.md` | Markdown | Wave 3 merge of the worker outputs; written when `amalgamation_mode` is `normalize+merge` (the default for every bundled lens). |
+| `merged.md` | Markdown | Wave 3 merge of the worker outputs; written when `amalgamation_mode` is `normalize+merge` (the default for every bundled lens). A worker that did not succeed keeps its heading with no text. |
 | `return-contract.yaml` | YAML | `status` (`success`/`partial`/`failed`), `job_id`, `lens`, `workers_requested` / `workers_succeeded` / `workers_failed`, `output_files` (per-worker paths), recommended next command. |
 | `done.json` | JSON | Exactly `atomic_write` (`true`), `terminal_status` (the actual contract's `success` / `partial` / `failed` result), and `contract_path` (absolute persisted contract path). Completion does not guarantee all workers succeeded. |
 
diff --git a/docs/swarm/env-readiness.md b/docs/swarm/env-readiness.md
index 89b441a1c..dab94038e 100644
--- a/docs/swarm/env-readiness.md
+++ b/docs/swarm/env-readiness.md
@@ -152,9 +152,12 @@ transport error.
 **Cross-reference:** the failure contract is INV-007 (Phase-2 tasklist
 `T02.11`), consumed from the structured `TransportEnvError.missing` diagnostic.
 The companion script
-[`scripts/swarm_env_readiness.sh`](../../scripts/swarm_env_readiness.sh) mirrors
-this contract by exiting non-zero with the same missing-variable enumeration
-before any worker is dispatched.
+[`scripts/swarm_env_readiness.sh`](../../scripts/swarm_env_readiness.sh) calls
+`read_env()` itself, so its verdict on these variables is the command's own.
+"Ready" covers the default variable names and the environment's model slots
+only. The script does not compare the number of usable models with the number
+of workers a run asks for; `swarm run` refuses a run that asks for more workers
+than there are usable models.
 
 ---
 
diff --git a/docs/swarm/operator-runbook.md b/docs/swarm/operator-runbook.md
index 2205b2818..002097859 100644
--- a/docs/swarm/operator-runbook.md
+++ b/docs/swarm/operator-runbook.md
@@ -252,7 +252,7 @@ uv run superclaude swarm kill lens-bare-review-ab12cd34 --output out
 positional `JOB_ID`, optional `--output DIR`.
 
 **Exit codes:** `0` terminated cleanly OR no live session present · `2` usage
-error (tmux missing, nested tmux, illegal `JOB_ID`, or `--output` not a
+error (tmux missing, illegal `JOB_ID`, or `--output` not a
 directory). See [runbook.md → tmux is Optional](./runbook.md#tmux-is-optional-ac-008)
 for the tmux dependency, and
 [rollback-procedure.md](./rollback-procedure.md) (OPS-004) for disabling
diff --git a/scripts/swarm_env_readiness.sh b/scripts/swarm_env_readiness.sh
index 19e38fe94..5714c41c9 100755
--- a/scripts/swarm_env_readiness.sh
+++ b/scripts/swarm_env_readiness.sh
@@ -12,8 +12,8 @@
 #   5. Rich  importable       (required — fail)
 #   6. tmux present           (optional — WARN only, never fail)
 #   7. T2 proxy env vars      (required — fail): checked by the swarm's own
-#                              read_env(), so this script and 'swarm run'
-#                              agree: T2ProxyUrl, T2ProxyKey and at least one
+#                              read_env(), so this script and 'swarm run' read
+#                              them alike: T2ProxyUrl, T2ProxyKey and at least one
 #                              usable model in the T2Model01..T2Model09 slots
 #                              (GLM slots are not used).
 #
diff --git a/tests/swarm/test_t2_env_contract.py b/tests/swarm/test_t2_env_contract.py
index a76109708..ef9466bf9 100644
--- a/tests/swarm/test_t2_env_contract.py
+++ b/tests/swarm/test_t2_env_contract.py
@@ -350,7 +350,7 @@ def test_readiness_script_matches_read_env(tmp_path: Path, case: str) -> None:
         assert text in result.stdout, output
     for text in absent:
         assert text not in output, output
-    # Same verdict as the command's own check for the same environment.
+    # Same verdict as read_env() for the same environment.
     assert (result.returncode == 0) == _read_env_accepts(variables), output
     if case != "blank-credentials":
         assert MARKER_KEY not in output

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t5-pass.md (8 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t5-pass.md):
argv: uv run pytest -p no:cacheprovider -q tests/swarm/test_e2e_user_guide.py
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t5-pass-20261226T100203Z-a170d734.log sha256=a170d734357ea49403c89308b9a9e5e0ed462850f86a5dc94f4569aff9a98ed9 bytes=692 lines=8 redactions=0
@@ raw 8-8 sha256=39a014e1eb848665df179f4fce69b3939c34240747bb5bef1e34b176070ed1ec
39 passed, 1 warning in 4.17s

New file .dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t5-pass-after-fix.md (8 lines; absolute path /home/coder/workspaces/worktrees/IronClaude/issue-1765/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t5-pass-after-fix.md):
argv: uv run pytest -p no:cacheprovider -q tests/swarm/test_e2e_user_guide.py tests/swarm/test_t2_env_contract.py
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=1 of=8 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t5-pass-after-fix-20261226T100612Z-039352f3.log sha256=039352f3c2881e2bbfb746336cd7a811232f29e10b0f0d7d46ba0ff41c06897e bytes=692 lines=8 redactions=0
@@ raw 8-8 sha256=821c1733d551a43f76e2e6ad289b7c9b1e78429dbc6628335ee28480c89adc2c
60 passed, 1 warning in 7.77s

Codegraph context
index_state: fresh
checked_at: 2026-12-26T09:46:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t5-pass.md b/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t5-pass.md
deleted file mode 100644
index 731afeebd..000000000
--- a/.dev/tasks/to-do/TASK-WF-part06Source-20261226-093534/artifacts/t5-pass.md
+++ /dev/null
@@ -1,8 +0,0 @@
-argv: uv run pytest -p no:cacheprovider -q tests/swarm/test_e2e_user_guide.py
-exit code: 0
-result: pass
-complete: yes
-summary: kind=pytest kept=1 of=8 truncated=no
-raw: .dev/evidence/TASK-WF-part06Source-20261226-084437/t5-pass-20261226T100203Z-a170d734.log sha256=a170d734357ea49403c89308b9a9e5e0ed462850f86a5dc94f4569aff9a98ed9 bytes=692 lines=8 redactions=0
-@@ raw 8-8 sha256=39a014e1eb848665df179f4fce69b3939c34240747bb5bef1e34b176070ed1ec
-39 passed, 1 warning in 4.17s
diff --git a/docs/swarm/env-readiness.md b/docs/swarm/env-readiness.md
index 60c86c49b..dab94038e 100644
--- a/docs/swarm/env-readiness.md
+++ b/docs/swarm/env-readiness.md
@@ -153,8 +153,11 @@ transport error.
 `T02.11`), consumed from the structured `TransportEnvError.missing` diagnostic.
 The companion script
 [`scripts/swarm_env_readiness.sh`](../../scripts/swarm_env_readiness.sh) calls
-`read_env()` itself, so its verdict is the command's own. "Ready" covers the
-default variable names and the environment's model slots only.
+`read_env()` itself, so its verdict on these variables is the command's own.
+"Ready" covers the default variable names and the environment's model slots
+only. The script does not compare the number of usable models with the number
+of workers a run asks for; `swarm run` refuses a run that asks for more workers
+than there are usable models.
 
 ---
 
diff --git a/scripts/swarm_env_readiness.sh b/scripts/swarm_env_readiness.sh
index 19e38fe94..5714c41c9 100755
--- a/scripts/swarm_env_readiness.sh
+++ b/scripts/swarm_env_readiness.sh
@@ -12,8 +12,8 @@
 #   5. Rich  importable       (required — fail)
 #   6. tmux present           (optional — WARN only, never fail)
 #   7. T2 proxy env vars      (required — fail): checked by the swarm's own
-#                              read_env(), so this script and 'swarm run'
-#                              agree: T2ProxyUrl, T2ProxyKey and at least one
+#                              read_env(), so this script and 'swarm run' read
+#                              them alike: T2ProxyUrl, T2ProxyKey and at least one
 #                              usable model in the T2Model01..T2Model09 slots
 #                              (GLM slots are not used).
 #
diff --git a/tests/swarm/test_t2_env_contract.py b/tests/swarm/test_t2_env_contract.py
index a76109708..ef9466bf9 100644
--- a/tests/swarm/test_t2_env_contract.py
+++ b/tests/swarm/test_t2_env_contract.py
@@ -350,7 +350,7 @@ def test_readiness_script_matches_read_env(tmp_path: Path, case: str) -> None:
         assert text in result.stdout, output
     for text in absent:
         assert text not in output, output
-    # Same verdict as the command's own check for the same environment.
+    # Same verdict as read_env() for the same environment.
     assert (result.returncode == 0) == _read_env_accepts(variables), output
     if case != "blank-credentials":
         assert MARKER_KEY not in output

Earlier blocking findings of this start (empty on the first review): 
(In these lines paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1765, as the first reviewer wrote them.)
F1.1 sev=blocking trigger=B2 ac=scope at=docs/swarm/env-readiness.md:156 anchor=src/superclaude/cli/swarm/commands.py:800 chk=n,y,n,n family=readiness-verdict-overclaim fix=Narrow the sentence, for example: "calls `read_env()` itself, so its check of the variables is the command's own. It does not compare the number of usable models with the job's worker count (a default `--lens` run asks for 3 or 4)." Keep the "Ready" sentence that follows. first=A1 origin=new: "Its verdict is the command's own" is false when there are fewer usable models than workers. The same document's minimal environment (`docs/swarm/env-readiness.md:81-85`) sets only `T2Model01`. There `read_env()` succeeds and the script prints "environment ready for swarm run" (`scripts/swarm_env_readiness.sh:156-171`). But `swarm run --lens bare-review --transport openai_compat` asks for 3 workers (`src/superclaude/cli/swarm/lenses/bare_review.py:59`, `src/superclaude/cli/swarm/commands.py:1047`). It takes its models from the environment because the job holds only placeholder names (`commands.py:791`), and refuses to start because 1 model is fewer than 3 workers (`commands.py:799-800`). The task text dictates this wording, so the error starts in the plan. The script's header comment makes a similar claim at `scripts/swarm_env_readiness.sh:15-16` ("this script and 'swarm run' agree").

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family readiness-verdict-overclaim: docs/swarm/env-readiness.md line 156; tests/swarm/test_t2_env_contract.py lines 228 and 353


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
