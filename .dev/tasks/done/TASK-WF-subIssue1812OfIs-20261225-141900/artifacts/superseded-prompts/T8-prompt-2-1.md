3300cd243ca27902c2a20b71b43ae8900088ab58
Review one task for spec compliance.

Task brief: 
## Task 8: Correct the two document lines and write the pull request notes

Depends on: Task 7

Read each document line before editing it; the list comes from reading (rule R6 of the source). Change nothing else under `docs/swarm`.

- `docs/swarm/command-reference.md` line 264, the `manifest.json` row: add the seven new fields to the field list with a short plain description (the job's merge mode, status rule, recipe, schema version, salvage switch and the names of the two proxy variables, restored on `--resume`; names only, never values).
- `docs/swarm/user-guide.md` line 323, the sentence that model slots are read in order from `T2Model01` to `T2Model09`: add that a job file whose `workers.models` list names real models uses those names in place of the slots, that names starting with `lens-default-model-` are placeholders and leave the slots in use, and that the worker count is reduced to the number of usable names.

Write `./artifacts/pr-notes.md` for the pull request text.

- First lines, as the source's risk rows require: a job file that names real models used to run on the environment's models and now calls the named ones (placeholder lists, including every `--lens` run, are unchanged); a job file can now choose which environment variables are read for the proxy address and key (names only), so job files from others must be treated as untrusted.
- The two changes the sub-issue text does not name, and why (Task 5): a network error is now saved by its class name, not its text; a job whose proxy variable field is not shaped like a variable name is now refused (F3).
- The tests that pinned the old behaviour and were changed, each with its reason: `EXPECTED_TOP_LEVEL_FIELDS` in `tests/swarm/test_manifest.py`, and any test listed under Tasks 5 and 6.
- The failing and passing output (rule R1 of the source): for each of Tasks 2 to 7, the last summary line of its fail log and of its pass log, copied from the files, and the path of this package's `artifacts/` folder from the repository root, where the full logs are tracked files of the pull request.
- The stated limits: an old job record keeps the environment's models and the default variable names on resume; a record written with the practice transport can be refused when it is resumed on the real proxy (Task 6); the missing-variable error's hint sentence still names the default variables (Task 5); the schema version reaches the side file, while the built-in recipes still write `1.0` into the final text (Task 4); a key made only of letters, digits and underscores passes the name-shape check, so it is still saved and printed as if it were a name (F3); the pool-size refusal still advises `T2Model0N` slots, which are not read when the job's own names form the pool, while its advice to reduce `workers.count` stays right (F5).
- Follow-up for the coordinator, not edited in this work because of rule R6 (F7): `docs/swarm/env-readiness.md` line 66 and `docs/swarm/runbook.md` lines 113 to 114 say a model slot is mandatory, which is no longer true for a job that names real models.

Acceptance criteria:
- [T8.AC1] The two document lines describe the behaviour after Tasks 2 to 7, and `git diff --stat -- docs/swarm` shows exactly these two files with one changed line or paragraph each.
- [T8.AC2] `./artifacts/pr-notes.md` exists, holds the two risk sentences in its first lines, and holds one fail summary line and one pass summary line for each of Tasks 2 to 7.
- [T8.AC3] No file under `src/` or `tests/` changes in this task.

Global constraints: 
## Constraints

- Scope is deliverable D3 of the source only (findings C-0389, C-0463, C-0465). No change for any other deliverable and no new command option.
- Order (the source's "Needs first" and "Parallel" lines): deliverables 01 and 02 are already in the tree (the job record field `accepted_delimiters` at `src/superclaude/cli/swarm/models.py` line 1460, and the moved background branch in `src/superclaude/cli/swarm/commands.py`), so nothing waits on them. This work may run beside deliverable 06 only, because it shares `commands.py` and `preflight.py` with the other deliverables.
- Size: the tasks below add up to about 6 hours, under the source's 8 hour limit, so the plan is not split before the variable names and model list part (Tasks 5 to 7).
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport` or a patched dispatch or builder function (rule R2 of the source).
- Failing first (rule R1 of the source): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. Every case marked "passes today" is written as its own test, so that it does not hide inside a test that fails. The failing output and the passing output are saved under `./artifacts/`.
- Move first (rule R8 of the source): Task 1 is a pure move, followed by one run of `uv run pytest tests/swarm` whose output is saved, before any later task changes behaviour.
- Apart from that one run, run only the test files a task names while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` and `make lint` are the executor's gate before the single commit (rule R3 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`), so that no live test sends a request (F1).
- Old job records (rule R5 of the source): every new field of the job record is optional with default `None`, and `None` means "not recorded". `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. In this plan an old record is one that holds `accepted_workers` and lacks the seven new fields; a record without `accepted_workers` is already refused on a partial resume (`test_partial_provider_resume_refuses_unrecoverable_inputs`, `tests/swarm/test_resume_context.py` line 606) and that stays.
- The job record holds names of environment variables, never their values. No secret value may reach `manifest.json` or `return-contract.yaml`. Because a job file can now name the variables, Task 5 also makes the transport save a network error by its class name only, so that an error text cannot carry a variable's value into a saved file (finding F5 of the plan review, in the source's regeneration section). This change and the name-shape refusal of Task 5 (finding F3) are the two code changes in this plan that the sub-issue text does not name.
- The reflect command is unchanged: `src/superclaude/cli/reflect/ensemble.py` is not edited, and its calls (`_resolve_run_transport_factory` at line 177 without model names in production, `read_env_for_pool` at line 267 without `pool_models`) behave as before.
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4 of the source). `test_reviewers_does_not_inflate_spec_file_pool` (`tests/swarm/test_e2e_user_guide.py` line 569) must keep passing unchanged.
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7 of the source).
- Under `docs/swarm` only the two lines Task 8 names are corrected (rule R6 of the source).
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: 3300cd243ca27902c2a20b71b43ae8900088ab58
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md b/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md
deleted file mode 100644
index 0ff0da41b..000000000
--- a/.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md
+++ /dev/null
@@ -1,11 +0,0 @@
-# Pull request notes for sub-issue 1812
-
-Task 8 completes this file. The lines below are written by the task that owns them.
-
-## Existing tests changed because they expected the environment's models for a job that names real models (rule R4)
-
-Existing tests changed under Task 6: none. The Task 6 diff only appends new tests to `tests/swarm/test_openai_compat.py`, `tests/swarm/test_model_pool_guard.py` and `tests/swarm/test_resume_context.py`; the pass run `./artifacts/t6-pass.log` (246 passed, 1 skipped) needed no change to a test that was there before.
-
-Existing tests changed under Task 7: none for the reason of rule R4. One existing test was changed for another reason: `test_public_surface` in `tests/swarm/test_preflight.py` (the test that compares `preflight.__all__` with a fixed set) gets the one new name `RULE_ENV_NAME_INVALID`. Task 5 added that rule name to the public names of `src/superclaude/cli/swarm/preflight.py` and its pass run did not include `tests/swarm/test_preflight.py`; the Task 7 pass run found it. The test is extended by one name, not loosened.
-
-Note on `./artifacts/t7-fail.log`: it holds the first form of the two run command tests, which set the proxy kind in the job file. After the review they pass `--transport openai_compat` with a job file that says `stub`; the fail log was not written again. The option is written into the job before the first checks, so the old code gets the same job either way (read from the source, not run again).
diff --git a/docs/swarm/command-reference.md b/docs/swarm/command-reference.md
index dee523d6a..ccad5a043 100644
--- a/docs/swarm/command-reference.md
+++ b/docs/swarm/command-reference.md
@@ -261,7 +261,7 @@ contains the four observability files, the per-worker outputs, `merged.md`,
 | `.swarm-state.json` | JSON | `state` (`preflight_ok`…`terminal`), `job_id`, `updated` (ISO-8601 `Z`). Flipped to `terminal` only after Wave 3 has written the contract. |
 | `execution-log.jsonl` | JSONL | One record/line: `event_type` (`wave_transition`/`worker_start`/`worker_progress`/`worker_done`/`terminal`), `timestamp`, `worker_index` (int or null), `payload` (free-form). |
 | `execution-log.md` | Markdown | `- [<ts>] <event_type> worker=<i\|->: <k=v …>` — same stream, human-rendered. |
-| `manifest.json` | JSON | `contract_version`, `job_id`, `resolved_lens_entry` (durable lens snapshot), `preflight` (`target_checksum` / `workers_requested` / `transport_kind`), `caller_metadata` (`suspect` / `tier`), `accepted_delimiters` (the job's open and close target markers, restored on `--resume`). |
+| `manifest.json` | JSON | `contract_version`, `job_id`, `resolved_lens_entry` (durable lens snapshot), `preflight` (`target_checksum` / `workers_requested` / `transport_kind`), `caller_metadata` (`suspect` / `tier`), `accepted_delimiters` (the job's open and close target markers, restored on `--resume`), and seven more job settings restored on `--resume`: `accepted_amalgamation_mode` (merge mode), `accepted_status_policy` (status rule), `accepted_recipe` (recipe), `accepted_schema_version` (schema version), `accepted_salvage` (salvage switch), `accepted_base_url_env` and `accepted_api_key_env` (the names of the two proxy variables; names only, never values). |
 | `<lens>-NN-<model>.final.md` | Markdown | One normalized worker output per worker (Wave 2 recipe output). |
 | `<lens>-NN-<model>.meta.json` | JSON | Per-worker sidecar; `--resume` skips workers whose sidecar reports `status=success`. |
 | `merged.md` | Markdown | Wave 3 merge of the worker outputs; written when `amalgamation_mode` is `normalize+merge` (the default for every bundled lens). |
diff --git a/docs/swarm/user-guide.md b/docs/swarm/user-guide.md
index 91b5dcb02..750ff49ec 100644
--- a/docs/swarm/user-guide.md
+++ b/docs/swarm/user-guide.md
@@ -320,7 +320,10 @@ export T2Model02="claude-3-5-sonnet"                       # …slots are T2Mode
 export T2Model03="qwen2.5-coder"
 ```
 
-Model slots are read densely in order from `T2Model01`…`T2Model09` (max 9). Full
+Model slots are read densely in order from `T2Model01`…`T2Model09` (max 9). A job
+file whose `workers.models` list names real models uses those names in place of the
+slots; names starting with `lens-default-model-` are placeholders and leave the slots
+in use; the worker count is reduced to the number of usable names. Full
 contract and resolution semantics: [Runbook](runbook.md#t2-proxy-env-contract-ac-017).
 
 ### 6b. Run

Codegraph context
index_state: fresh
checked_at: 2026-12-25T14:25:40Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
--- /tmp/ironclaude-1812-impl/pr-notes-r1.md	2026-12-25 15:23:08.048854399 +0000
+++ .dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/pr-notes.md	2026-12-25 15:23:18.796113036 +0000
@@ -5,9 +5,9 @@
 
 ## Behaviours the sub-issue text does not name
 
-1. A network error is saved by its class name only. When a request to the proxy fails before an answer arrives, the worker's saved error text is now the name of the error class (for example `ConnectError`), not the error's own text. Reason: the error text can hold the address that was called, and with job-chosen variable names that address can come from any variable of the environment.
+1. A network error is saved by its class name only. When a request to the proxy fails with a network error before an answer arrives (other than a timeout, which saves empty text as before), the worker's saved error text is now the name of the error class (for example `ConnectError`), not the error's own text. Reason: the text of such an error can hold the whole key (a key with an inner line break) or part of the address (an address with an unsupported scheme), and with job-chosen variable names those values can come from any variable of the environment. The run writes this text to a `.raw.md` file.
 2. A job whose proxy variable field is not shaped like a variable name is refused before the job record is written. `transport.base_url_env` and `transport.api_key_env` must be a letter or underscore followed by letters, digits or underscores. Reason: a key typed into a name field would otherwise be saved in `manifest.json` and printed. The refusal names the field and does not show the value. Known gap: a key made only of letters, digits and underscores passes this check and is still saved and printed as if it were a name. Newly refused: names with a hyphen or a dot (for example `MY-URL` or `my.url`), which the schema accepted before.
-3. A record written with the practice transport (`stub`) can be refused when it is resumed on the real proxy. The first checks do not reduce the worker count of a `stub` job, so its record can hold more workers than usable model names. A resume with `--transport openai_compat` is then refused with the pool-size error, before anything of the earlier run is removed. Lowering `workers.count` in the job file does not help on a resume, because a resume takes the worker count from the saved record: a new job is needed.
+3. A record written with the practice transport (`stub`) can be refused when it is resumed on the real proxy. For a `stub` job the first checks reduce the worker count only to the number of listed names, not to the number of usable names (placeholder and GLM names count there), so its record can hold more workers than usable model names. A resume with `--transport openai_compat` is then refused with the pool-size error, before anything of the earlier run is removed. Lowering `workers.count` in the job file does not help on a resume, because a resume takes the worker count from the saved record: a new job is needed.
 
 ## Existing tests changed
 
@@ -20,7 +20,7 @@
 
 The full logs are tracked files of the pull request in this package's `artifacts/` folder. During the build the folder is `.dev/tasks/to-do/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/`; the archive step at the end of the build moves the package, so in the pull request it is `.dev/tasks/done/TASK-WF-subIssue1812OfIs-20261225-141900/artifacts/`. Each line below is the last summary line of the named log, copied from the file.
 
-| Task | Fail log (new tests before the code change) | Pass log (after the change) |
+| Task | Fail log (run before the code change) | Pass log (after the change) |
 |---|---|---|
 | 2 | `t2-fail.log`: 5 failed, 34 passed, 1 warning in 1.42s | `t2-pass.log`: 80 passed, 1 warning in 1.20s |
 | 3 | `t3-fail.log`: 5 failed, 4 passed, 1 warning in 1.28s | `t3-pass.log`: 370 passed, 4 skipped, 1 warning in 16.36s |
@@ -29,7 +29,7 @@
 | 6 | `t6-fail.log`: 9 failed, 3 passed, 152 deselected, 1 warning in 1.27s | `t6-pass.log`: 246 passed, 1 skipped, 1 warning in 9.18s |
 | 7 | `t7-fail.log`: 5 failed, 1 passed, 56 deselected, 1 warning in 0.82s | `t7-pass.log`: 270 passed, 2 skipped, 1 warning in 18.34s |
 
-The tests that pass in a fail log are the ones the plan marks as passing before and after the change. Two fail logs were not written again after a later change to their tests: `t3-fail.log` (one entry was removed from a test's list after the first passing run showed that resume does restore it) and `t7-fail.log` (it holds the first form of the two run command tests, which set the proxy kind in the job file; after the review they pass `--transport openai_compat` with a job file that says `stub`. The option is written into the job before the first checks, so the old code gets the same job either way; this is read from the source, not run again).
+The tests that pass in a fail log are tests the file already held (the fail runs of Tasks 2 and 4 ran whole test files) plus the new cases the plan marks as passing before and after the change. Two fail logs were not written again after a later change to their tests: `t3-fail.log` (one entry was removed from a test's list after the first passing run showed that resume does restore it) and `t7-fail.log` (it holds the first form of the two run command tests, which set the proxy kind in the job file; after the review they pass `--transport openai_compat` with a job file that says `stub`. The option is written into the job before the first checks, so the old code gets the same job either way; this is read from the source, not run again).
 
 ## Stated limits
 

Earlier blocking findings of this start (empty on the first review): 
Prior blocking findings of review r1-1 (mark each resolved, open or regressed):
F1.1 ac=scope at=./artifacts/pr-notes.md:32 anchor=./artifacts/t4-fail.log:41 chk=n,y,n,n family=pr-notes-claim: the notes said the tests that pass in a fail log are the ones the plan marks as passing before and after the change; the fail logs of Tasks 2 and 4 also hold passes of tests that already existed.
F1.2 ac=scope at=./artifacts/pr-notes.md:10 anchor=src/superclaude/cli/swarm/preflight.py:1904 chk=n,y,n,n family=pr-notes-claim: the notes said the first checks do not reduce the worker count of a stub job; they reduce it to the number of listed names, only the narrowing to usable names is skipped.
F1.3 ac=scope at=./artifacts/pr-notes.md:8 anchor=src/superclaude/cli/swarm/transports/openai_compat.py:446 chk=n,y,n,n family=pr-notes-claim: the notes said a request that fails before an answer arrives saves the error class name; a timeout saves empty text.

Saved-probe re-check hit locations (may be empty): 
Saved-probe hit locations after the fix (locations to re-check, not evidence that a criterion is met):
family pr-notes-claim: ./artifacts/pr-notes.md lines 8, 10, 23 and 32
The fix pass changed only ./artifacts/pr-notes.md. The reason sentence of behaviour 1 (line 8) was also reworded to match the comment in src/superclaude/cli/swarm/transports/openai_compat.py above the saved class name. Finding F1.4 of review r1-1 (the user guide sentence does not say which names are unusable) was graded a note and the document line was not changed.
The sentence quoted from the coordinator's approval in the notes is from a message this session received through its work order channel; it is not in a file of the repository.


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
