2abb138520aa1b1c383e355ee7bf5e11b1634e3e
Review one task for spec compliance.

Task brief: ## Task 18: Record what is built, what is blocked and what unblocks it

Depends on: Task 16, Task 17

Create `.dev/estimation/evidence/estimator-status.md` (prose only; every figure copied from a named evidence file) with sections: what phase 1 delivers and where each piece lives (the files of Tasks 1 to 17); the two requirements of Clay and where each is met (R2-1 in the table, the lookup `working_time` and `step_ratio`; R2-2 in the three components, `projected_hours` and the constants block), stating plainly that they are met in the structure and shown working only on fixtures that set the owner values, that under the shipped constants every class is thin and the lookup gives no figure, and that the evidence does not show projected time growing with complexity for every issue type (the Bug figures quoted from `.dev/estimation/dataset/4ee616f7a807/table-report.md`); the blocked work, each item with its reason and what unblocks it: the switch commit (issue 772 open on 1 Dec 2026, Clay's approval of the before-and-after route table of FR-48, the inputs for that table already being `registry-per-claim.md` and the recorded-versus-structural flags) and adoption (prospective shadow records and the pre-registration of `preregistration.draft.json` with the acceptance fields Clay owns); the command `superclaude estimate backtest`, deferred because `backtest_baseline.py` imports eleven helpers of `findings_figures.py` that stay under `.dev/estimation/tools/`; and the owner values still `null` (floor, allowance form and value, idle threshold, clock end, band, range quantiles, acceptance margin, confusion cap, minimum coverage, interruption bound) with the file where each is stored. Update `.dev/estimation/evidence/README.md` to index this file. This task does not edit `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`: outside its constants block it must stay byte-identical from Task 7 on.

Acceptance criteria:
- T18.AC1: `estimator-status.md` names issue 772 and Clay's route-table approval as the single blocker of the switch, names the missing prospective records as the blocker of adoption, names the deferred `backtest` command, and lists every owner value of the constants block with its current value `null`; a test in `tests/estimate/test_estimator_status.py` reads the constants block of `refs/estimate.md` and fails when an owner value in it is missing from the status file or is non-null, and fails when a figure of the Bug paragraph is not found in `table-report.md` (both tests skip when the evidence folder is absent).
- T18.AC2: The SHA-256 values listed in `.dev/estimation/evidence/proposal.md` are not affected (`.dev/estimation/tools/test_proposal_figures.py` still passes), and `uv run pytest tests/estimate tests/cli/test_estimate_registered.py tests/skills/test_issue_estimate_constants.py tests/skills/test_issue_estimate_lookup.py tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_filter.py tests/skills/test_issue_estimate_agent.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py tests/skills/test_model_alias_policy.py tests/hooks/test_estimate_agent_guard.py tests/cli/test_install_hooks.py tests/issue_pipeline/test_brief.py .dev/estimation/tools -q` passes with every test passing or skipped for a named absent input.
- T18.AC3: `make lint`, `make sync-dev` and `make verify-sync` pass, `git status --porcelain` shows no staged or changed path under `.claude/` other than `settings.json`, and `git check-ignore` confirms that `.dev/estimation/local`, `.dev/estimation/shadow` and `.dev/estimation/dataset/4af79006e845/raw` are ignored and that no other path under `.dev/estimation/` is.
- T18.AC4: The shipped-table test of Task 7 passes, and `uv run superclaude estimate build-table` with the same arguments as the Task 7 build gives bytes identical to the shipped table.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 2abb138520aa1b1c383e355ee7bf5e11b1634e3e
Diff against the start snapshot: diff --git a/.dev/estimation/evidence/README.md b/.dev/estimation/evidence/README.md
index 70ae89e7a..7140e8032 100644
--- a/.dev/estimation/evidence/README.md
+++ b/.dev/estimation/evidence/README.md
@@ -13,6 +13,7 @@ Snapshot identifier: `4ee616f7a807`. Every figure in these files comes from the
 - `source-survey.md`: a read-only survey of the other places that could hold time data (worker records, watcher records, pull-request monitor logs, plan ledgers), with what each covers and what could not be read.
 - `source-survey-commands.sh`: the exact read-only commands that produced the numbers of `source-survey.md`.
 - `registry-per-claim.md`: for every completed claim of a public repository with a linked merged pull request, the recorded complexity word against the structural word of the draft subsystem registry. It is a draft for Clay to review.
+- `estimator-status.md`: what phase 1 of the claim estimator delivers and where each piece lives, how Clay's two requirements are met and what the evidence shows about growth with complexity, the blocked work (the switch commit, adoption and the deferred `backtest` command) with what unblocks each, the owner values that are still `null`, and what was not verified. `tests/estimate/test_estimator_status.py` keeps it consistent with the constants block of the definitions file and with `table-report.md`.
 - `README.md`: this index.
 
 ## Files next to this folder that the evidence uses
diff --git a/.dev/estimation/evidence/estimator-status.md b/.dev/estimation/evidence/estimator-status.md
new file mode 100644
index 000000000..47e50b223
--- /dev/null
+++ b/.dev/estimation/evidence/estimator-status.md
@@ -0,0 +1,81 @@
+# Status of the claim estimator (issue #721, phase 1)
+
+Written on 1 December 2026. This document says what phase 1 of the claim estimator delivers, where each piece lives, what is blocked and what unblocks it, which owner values are still empty, and what was not verified. It is prose. It holds no figure of its own: every figure is copied from a named evidence file, and the one section that quotes figures (the section "What the evidence shows about growth with complexity", which follows section 2) is checked by `tests/estimate/test_estimator_status.py` against `table-report.md`. Nothing here chooses a value that Clay owns.
+
+## 1. What phase 1 delivers and where each piece lives
+
+Phase 1 works in shadow mode: a claim computes, records and reports an estimate, and the headline line `Effort estimate:` still carries today's number from the accuracy worker.
+
+- The command group `superclaude estimate`: `src/superclaude/cli/estimate/cli.py`, registered in `src/superclaude/cli/main.py`. Its seven subcommands are `survey`, `acquire`, `build-dataset`, `rebuild`, `table`, `build-table` and `collect`.
+- The promoted evidence modules behind the first six commands: `src/superclaude/cli/estimate/` (`visibility.py`, `adapters.py`, `survey.py`, `acquire.py`, `records.py`, `active_time.py`, `build_dataset.py`, `classify_paths.py`, `table.py`, `transcripts.py`, `rebuild.py`). The old tool files under `.dev/estimation/tools/` are thin stubs that point at them.
+- `build-table`: `src/superclaude/cli/estimate/estimate_table.py`. It writes the reference table from a finished snapshot folder.
+- `collect`: `src/superclaude/cli/estimate/collect.py`. It copies shadow records into `.dev/estimation/shadow/` and never overwrites one.
+- The definitions file and the constants block: `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`.
+- The reference table: `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`.
+- The lookup script `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, with the subcommands `validate-breakdown`, `classify` and `apply`. `apply` also writes the shadow record `result.json`.
+- The filter script `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py`. It has one mode, and it writes the input file of the agent and the active-run pointer `.dev/estimate-active-run.json` (ignored by git).
+- The agent: `src/superclaude/agents/issue-estimator.md`, with its tier pinned in `refs/tiers.md` of the same skill.
+- The guard hook: `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, registered for install in `src/superclaude/cli/install_hooks.py`. It appends one line per decision to `guard.log` in the run folder.
+- The claim wiring, Step 4b: `refs/claim.md` of the skill (the estimate job in Wave 4), with the marked block in `templates/issue-summary.md`.
+- The Wave 5 label "Launch level rule" (step 3 of Wave 5): `refs/claim.md`. It is a label only; the rule itself is unchanged.
+- Shadow records: `result.json` in each run folder `<claim folder>/estimate/<run-id>/`, copied by `collect` into `.dev/estimation/shadow/`. `guard.log` in the same run folder is how the claim learns whether the guard ran.
+- The tests: `tests/estimate/` (package tests, including this document's test), `tests/cli/test_estimate_registered.py`, `tests/skills/test_issue_estimate_constants.py`, `test_issue_estimate_lookup.py`, `test_issue_estimate_apply.py`, `test_issue_estimate_record.py`, `test_issue_estimate_filter.py`, `test_issue_estimate_agent.py`, `test_issue_estimate_claim_wiring.py`, `tests/hooks/test_estimate_agent_guard.py`, and the edited `tests/skills/test_issue_protocol.py`, `tests/skills/test_model_alias_policy.py` and `tests/cli/test_install_hooks.py`. The old evidence tests stay under `.dev/estimation/tools/`.
+
+## 2. Clay's two requirements and where each is met
+
+Requirement R2-1: projected time varies with complexity. It is met in the table and the lookup. The table (`data/estimate-table.json`) is kept per class (issue type plus the structural complexity word), and the lookup output carries `working_time` and `step_ratio` with both n, at the exact level and at the pooled level.
+
+Requirement R2-2: the projection allows for human reply wait, interruptions and downtime. It is met in the three overhead components, which stay apart everywhere and are never added into working time, in the output field `projected_hours`, and in the owner values `allowance_form` and `allowance` of the constants block of `refs/estimate.md`. Clay changes them by editing that block, with no code change.
+
+Both requirements are met in the structure, and they are shown working only on fixtures that set the owner values. Under the shipped constants every class is thin, because the floor is `null`, so the lookup gives no figure at all.
+
+## What the evidence shows about growth with complexity
+
+The evidence does not show projected time growing with complexity for every issue type, and the Bug figures show the opposite: in `.dev/estimation/dataset/4ee616f7a807/table-report.md`, grouped by the recorded complexity word, the Bug class complex has a median of elapsed hours at merge of 10.651 (table-report.md, n 3) against 15.928 for the Bug class medium (table-report.md, n 4), a ratio of 0.669 (table-report.md), and the row is thin at the floors 5, 10 and 15 (table-report.md); at the close end the same two medians are 14.755 and 15.929 with a ratio of 0.926 (table-report.md); grouped by the structural word, the Bug class complex has a median of 10.651 against 36.930 for not-complex, a ratio of 0.288 (table-report.md); only for the issue type Feature does the complex median sit above the medium median, with a ratio of 3.445 at merge (table-report.md), and that row is thin at the floors 10 and 15 (table-report.md).
+
+## 3. Blocked work, the reason and what unblocks it
+
+- The switch commit (phase 2) is blocked by issue 772. Its design precondition is that issue 772 has merged, and issue 772 was open on 1 December 2026 (read-only read of `IronbellyOrg/IronClaude`, named in `estimator-plan-source.md`). It also needs Clay's approval of a before-and-after route table (FR-48). What unblocks it: issue 772 merging, then Clay approving the route table. The inputs for that table already exist: `registry-per-claim.md` (the recorded complexity word against the structural word for every completed public claim with a merged pull request) and the recorded-versus-structural flags in it. This build prepares those inputs and does not decide the approval. The `phase` key stays 1 until the switch commit sets it to 2.
+- Adoption (phase 3) is blocked by missing prospective shadow records and by the pre-registration. No prospective shadow record exists yet, because the claim wiring has not run on a real claim. The pre-registration `.dev/estimation/preregistration.draft.json` is a draft whose acceptance fields (margin, confusion cap, minimum evaluable coverage, primary idle threshold) are `null` and owned by Clay. What unblocks it: enough prospective shadow records collected with `superclaude estimate collect`, then Clay filling the acceptance fields and marking the pre-registration final.
+- The command `superclaude estimate backtest` is deferred, not built. `.dev/estimation/tools/backtest_baseline.py` imports eleven helpers of `.dev/estimation/tools/findings_figures.py` (`LINE_HOURS`, `check`, `counted`, `fig`, `floors_text`, `load_json`, `pct`, `render`, `side`, `status` and `table_lines`), and `findings_figures.py` stays under `.dev/estimation/tools/`. What unblocks it: promoting `findings_figures.py` into the package, or cutting those imports, in a later task.
+
+## 4. The owner values that are still null
+
+The constants block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` is the one machine-read block. `phase` is 1, and `registry_path` and `table_path` are the two fixed paths. The other keys are owner values, each stored in that block and each `null` today (the owner value ids are in `proposal.md`):
+
+- `floor`: `null`. The thin-evidence floor, id O-3.
+- `primary_idle_s`: `null`. The primary idle threshold, id O-1.
+- `clock_end`: `null`. Merge or close, id O-2.
+- `band_simple_medium_h`: `null`. The simple versus medium band on the breakdown total, id O-5.
+- `range_quantiles`: `null`. The quantiles of the range, id O-6.
+- `allowance_form`: `null`. The form of the standard allowance, id A-5.
+- `allowance`: `null`. The value of the standard allowance in that form, id A-5.
+
+Owner values that are not keys of the constants block are stored elsewhere and are also not chosen: the acceptance margin, the confusion cap and the minimum evaluable coverage (id O-9) are `null` in `.dev/estimation/policy.json` and in the acceptance fields of `preregistration.draft.json`; the interruption bound (id A-4) is an illustration in `policy.json`, not a choice; the acquisition retry bound (id O-18) is an illustration in `policy.json`, not a choice.
+
+When Clay sets a value in the constants block, this section must say the new value in the same line form; the test `tests/estimate/test_estimator_status.py` fails until it does.
+
+## 5. What was not verified, and known limits
+
+- The guard hook was not verified under a real spawn. `artifacts/t14-spawn.md` records that the agent spawned and wrote a valid output file, but the guard did not run on this host: the hook script is not installed at the user's `~/.claude/hooks/`, and the agent definition may have been loaded before its `hooks:` entry existed. No denial was seen. The unit tests prove the script's decisions only. When the run folder has no `guard.log`, the claim records `isolation: instruction-only`. Whether a frontmatter hook runs under `bypassPermissions` is UNVERIFIED (`artifacts/t14-docs.md`), and plugin subagents ignore hooks, so a plugin install is always `instruction-only`.
+- The filter masks a closed list of patterns. Free prose that is not on the list passes through, and that residual risk is accepted (O-21). The gaps recorded in the notes of Task 12 are listed below.
+- Two tests of `tests/cli/eval/test_claude_process_adapter.py` fail because the virtual environment has no `ruff` module (`No module named ruff`). They fail the same way without this work and are not caused by it.
+- The raw pages under `.dev/estimation/dataset/4af79006e845/raw` are large and are kept out of git by `.dev/estimation/.gitignore`. The committed `raw-manifest.json` beside them lists every file with its size and SHA-256.
+- The first real claim has not yet been run through Step 4b. The wiring is tested on fixtures and by a scripted end-to-end test run (`artifacts/t15-e2e.log`), not on a live claim.
+- When `primary_idle_s` is `null`, the n shown in the basis line is the class record count, not a count of records with working time.
+
+Minor findings recorded in the notes files (`artifacts/retries/T*/notes.md`), one line each:
+
+- Task 6: removing the `Definition:` marker from one paragraph keeps all tests green (a hardening note).
+- Task 6: the allowance wording says one amount per component, yet the form `total_share` is one share for the three together.
+- Task 6: `refs/estimate.md` calls itself the one place that defines complexity, while `refs/claim.md` still holds the hour-band rubric until the switch (wording).
+- Task 9: zero predicted paths with a security or data-migration flag gives `complex` with the hint `no predicted paths`; it follows the package classifier and is documented and tested.
+- Task 10: `owner_values` accepts any whole floor of 1 or more, so with a floor of 1 a class with one record shows a median; the floor is the owner's value.
+- Task 11: `write_record` replaces `result.json` when the same run folder is applied again with different inputs; the same inputs give the same bytes.
+- Task 12: `ruff format --check` flagged the filter and its test; fixed in the fix pass.
+- Task 12: the hours qualifier is a closed list of four words (man, person, working, staff), so forms such as developer hours or work hours pass through unmasked.
+- Task 12: key-style value lines not in the closed list (for example `effort-estimate: 12`, `story_points: 5`, `ETA: 3 days`) pass through unmasked.
+- Task 15: the failure-rule trigger list of Step 4b does not name a failed `gh issue view` of step a (the filter then reports failed and the rule fires).
+- Task 15: `--agent-run-id` and `--modes` followed literally with no argument make `apply` exit 2; quoted empty strings work.
+- Task 17: a record copied while its issue is open is frozen without `merged_paths`.
+- Task 17: the orca list limit of 1000 would cut a longer worktree list without a report line; far above the current count.
diff --git a/tests/estimate/test_estimator_status.py b/tests/estimate/test_estimator_status.py
new file mode 100644
index 000000000..179a4bb67
--- /dev/null
+++ b/tests/estimate/test_estimator_status.py
@@ -0,0 +1,172 @@
+"""Task 18: the status document of the claim estimator stays true.
+
+``.dev/estimation/evidence/estimator-status.md`` says what phase 1 built, what is
+blocked and which owner values are still empty. These tests keep it consistent with
+the files it describes:
+
+* every key of the constants block of ``refs/estimate.md`` is named in it;
+* for every owner key (every key but ``phase``, ``registry_path`` and
+  ``table_path``) it states the value in a line of the form ``- `<key>`: `null` ``
+  and that stated value equals the value the block holds now. This is the plan's
+  rule "fails when an owner value is missing from the status file or is non-null",
+  made consistent with requirement R2-2, which lets Clay change a value without a
+  code change: when Clay sets a value, the test fails until he updates the
+  document, so the document cannot go stale unnoticed;
+* every decimal number or percentage of the paragraph under
+  ``## What the evidence shows about growth with complexity`` is found in
+  ``table-report.md``;
+* the blockers (issue 772, the route-table approval, the missing prospective
+  records), the deferred ``backtest`` command and the unverified guard are named;
+* each of the seven subcommands of ``superclaude estimate`` is mentioned.
+
+Every test skips when ``.dev/estimation/evidence/`` is absent.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+from pathlib import Path
+
+import pytest
+
+REPO_ROOT = Path(__file__).resolve().parents[2]
+EVIDENCE = REPO_ROOT / ".dev" / "estimation" / "evidence"
+STATUS = EVIDENCE / "estimator-status.md"
+TABLE_REPORT = (
+    REPO_ROOT / ".dev" / "estimation" / "dataset" / "4ee616f7a807" / "table-report.md"
+)
+ESTIMATE_MD = (
+    REPO_ROOT
+    / "src"
+    / "superclaude"
+    / "skills"
+    / "sc-issue-protocol"
+    / "refs"
+    / "estimate.md"
+)
+FIXED_KEYS = {"phase", "registry_path", "table_path"}
+SUBCOMMANDS = [
+    "survey",
+    "acquire",
+    "build-dataset",
+    "rebuild",
+    "table",
+    "build-table",
+    "collect",
+]
+GROWTH_HEADING = "## What the evidence shows about growth with complexity"
+
+pytestmark = pytest.mark.skipif(
+    not EVIDENCE.is_dir(),
+    reason="the evidence folder .dev/estimation/evidence/ is absent",
+)
+
+
+def _status() -> str:
+    if not STATUS.is_file():
+        pytest.fail(f"{STATUS} does not exist")
+    return STATUS.read_text(encoding="utf-8")
+
+
+def _constants() -> dict:
+    """The dict of the one fenced block of refs/estimate.md that holds the constants."""
+    lines = ESTIMATE_MD.read_text(encoding="utf-8").splitlines()
+    blocks, opened = [], None
+    for i, line in enumerate(lines):
+        if not line.lstrip().startswith("```"):
+            continue
+        if opened is None:
+            opened = i
+        else:
+            blocks.append(lines[opened + 1 : i])
+            opened = None
+    hits = [b for b in blocks if any("estimate_constants" in ln for ln in b)]
+    assert len(hits) == 1, f"{len(hits)} fenced blocks hold estimate_constants"
+    return json.loads("\n".join(hits[0]))["estimate_constants"]
+
+
+def _stated_values(text: str) -> dict[str, set[str]]:
+    """Every ``- `key`: `value` `` line of the status file, key to the stated values."""
+    found: dict[str, set[str]] = {}
+    for m in re.finditer(r"^- `(\w+)`: `([^`]*)`", text, re.M):
+        found.setdefault(m.group(1), set()).add(m.group(2))
+    return found
+
+
+def _growth_paragraph(text: str) -> str:
+    start = text.index(GROWTH_HEADING) + len(GROWTH_HEADING)
+    rest = text[start:]
+    nxt = re.search(r"^## ", rest, re.M)
+    return rest[: nxt.start()] if nxt else rest
+
+
+def test_every_key_of_the_constants_block_is_named():
+    text = _status()
+    missing = [k for k in _constants() if f"`{k}`" not in text]
+    assert not missing, (
+        f"keys of the constants block not named in the status: {missing}"
+    )
+
+
+def test_every_owner_value_is_stated_and_equals_the_block():
+    text = _status()
+    stated = _stated_values(text)
+    problems = []
+    for key, value in _constants().items():
+        if key in FIXED_KEYS:
+            continue
+        shown = json.dumps(value)
+        got = stated.get(key)
+        if not got:
+            problems.append(f"{key}: no line of the form - `{key}`: `{shown}`")
+        elif got != {shown}:
+            problems.append(
+                f"{key}: the status states {sorted(got)}, the block holds {shown}"
+            )
+    assert not problems, "; ".join(problems)
+
+
+def test_owner_values_are_null_in_the_shipped_block():
+    """The build never chooses an owner value, so the shipped block holds null."""
+    non_null = {
+        k: v for k, v in _constants().items() if k not in FIXED_KEYS and v is not None
+    }
+    assert not non_null, f"owner values set in the shipped block: {non_null}"
+
+
+def test_growth_paragraph_figures_are_found_in_table_report():
+    if not TABLE_REPORT.is_file():
+        pytest.skip(f"{TABLE_REPORT} is absent")
+    paragraph = _growth_paragraph(_status())
+    figures = re.findall(r"\d+\.\d+|\d+(?:\.\d+)?%", paragraph)
+    assert figures, "the growth paragraph holds no figure to check"
+    report = TABLE_REPORT.read_text(encoding="utf-8")
+    missing = [f for f in figures if f not in report]
+    assert not missing, f"figures not found in table-report.md: {missing}"
+    assert "table-report.md" in paragraph
+
+
+def test_growth_paragraph_does_not_claim_growth_for_every_type():
+    paragraph = _growth_paragraph(_status())
+    assert "does not show projected time growing with complexity" in paragraph
+    assert "Bug" in paragraph and "0.669" in paragraph
+
+
+def test_blockers_deferred_command_and_unverified_guard_are_named():
+    text = _status()
+    assert re.search(r"issue 772", text)
+    assert re.search(r"route table", text) and re.search(r"Clay's approval", text)
+    assert re.search(r"prospective shadow records", text)
+    assert "superclaude estimate backtest" in text
+    assert re.search(r"guard[^\n]*not verified", text, re.I)
+
+
+def test_every_cli_subcommand_is_mentioned():
+    text = _status()
+    missing = [c for c in SUBCOMMANDS if f"`{c}`" not in text]
+    assert not missing, f"subcommands not mentioned: {missing}"
+
+
+def test_status_uses_no_em_dash():
+    assert "—" not in _status()

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t18-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Judgement points given to the reviewer by the coordinator: (1) the plan's Task 18 test rule `fails when an owner value in it is missing from the status file or is non-null` was implemented as: every key of the constants block is named in the status file, and the value the status file states for each owner key must equal the block's current value (so Clay changing a value in the block makes the test fail until the document is updated, which keeps the document true; R2-2 lets Clay change a value without a code change); (2) the plan names three scripts; the skill has two scripts (estimate_lookup.py with three subcommands and estimate_filter.py), and the status file says so; (3) the end checks of the task are in ./artifacts/t18-*.log of the package. Every figure of the growth paragraph must be found in .dev/estimation/dataset/4ee616f7a807/table-report.md.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/evidence/estimator-status.md b/.dev/estimation/evidence/estimator-status.md
index 0741f1a29..47e50b223 100644
--- a/.dev/estimation/evidence/estimator-status.md
+++ b/.dev/estimation/evidence/estimator-status.md
@@ -1,6 +1,6 @@
 # Status of the claim estimator (issue #721, phase 1)
 
-Written on 1 December 2026. This document says what phase 1 of the claim estimator delivers, where each piece lives, what is blocked and what unblocks it, which owner values are still empty, and what was not verified. It is prose. It holds no figure of its own: every figure is copied from a named evidence file, and the one section that quotes figures (section 2) is checked by `tests/estimate/test_estimator_status.py` against `table-report.md`. Nothing here chooses a value that Clay owns.
+Written on 1 December 2026. This document says what phase 1 of the claim estimator delivers, where each piece lives, what is blocked and what unblocks it, which owner values are still empty, and what was not verified. It is prose. It holds no figure of its own: every figure is copied from a named evidence file, and the one section that quotes figures (the section "What the evidence shows about growth with complexity", which follows section 2) is checked by `tests/estimate/test_estimator_status.py` against `table-report.md`. Nothing here chooses a value that Clay owns.
 
 ## 1. What phase 1 delivers and where each piece lives
 
@@ -60,7 +60,7 @@ When Clay sets a value in the constants block, this section must say the new val
 - The guard hook was not verified under a real spawn. `artifacts/t14-spawn.md` records that the agent spawned and wrote a valid output file, but the guard did not run on this host: the hook script is not installed at the user's `~/.claude/hooks/`, and the agent definition may have been loaded before its `hooks:` entry existed. No denial was seen. The unit tests prove the script's decisions only. When the run folder has no `guard.log`, the claim records `isolation: instruction-only`. Whether a frontmatter hook runs under `bypassPermissions` is UNVERIFIED (`artifacts/t14-docs.md`), and plugin subagents ignore hooks, so a plugin install is always `instruction-only`.
 - The filter masks a closed list of patterns. Free prose that is not on the list passes through, and that residual risk is accepted (O-21). The gaps recorded in the notes of Task 12 are listed below.
 - Two tests of `tests/cli/eval/test_claude_process_adapter.py` fail because the virtual environment has no `ruff` module (`No module named ruff`). They fail the same way without this work and are not caused by it.
-- The raw pages under `.dev/estimation/dataset/4af79006e845/raw` are about 70 MB (measured with `du` on this host) and are kept out of git by `.dev/estimation/.gitignore`. The committed `raw-manifest.json` beside them lists them.
+- The raw pages under `.dev/estimation/dataset/4af79006e845/raw` are large and are kept out of git by `.dev/estimation/.gitignore`. The committed `raw-manifest.json` beside them lists every file with its size and SHA-256.
 - The first real claim has not yet been run through Step 4b. The wiring is tested on fixtures and by a scripted end-to-end test run (`artifacts/t15-e2e.log`), not on a live claim.
 - When `primary_idle_s` is `null`, the n shown in the basis line is the class record count, not a count of records with working time.
 

Earlier blocking findings of this start (empty on the first review): F1.2 sev=blocking trigger=B2 ac=T18.AC1 at=.dev/estimation/evidence/estimator-status.md:3 anchor=.dev/estimation/evidence/estimator-status.md:63 chk=amiss:n,false:y,harm:n,constraint:n family=status-wording first=start origin=new: line 3 says the one section that quotes figures is section 2 (the figures are in the unnumbered growth section) and line 63 gives about 70 MB, a figure not copied from an evidence file.

Saved-probe re-check hit locations (may be empty): 3:Written on 1 December 2026. This document says what phase 1 of the claim estimator delivers, where each piece lives, what is blocked and what unblocks it, which owner values are still empty, and what was not verified. It is prose. It holds no figure of its own: every figure is copied from a named evidence file, and the one section that quotes figures (the section "What the evidence shows about growth with complexity", which follows section 2) is checked by `tests/estimate/test_estimator_status.py` against `table-report.md`. Nothing here chooses a value that Clay owns.
(no hit means resolved)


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
