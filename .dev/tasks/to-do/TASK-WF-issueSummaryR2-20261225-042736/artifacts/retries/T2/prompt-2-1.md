96e03b9b40de0c7ddd8a5bc5acbb8c390d9da7cb
Review one task for spec compliance.

Task brief: ## Task 2: Add `superclaude coordinator plan-check` and its tests

Depends on: Task 1

Covers: REQ-1170001

Create `src/superclaude/cli/coordinator.py` with a Click group `coordinator` holding one command, `plan-check`, and register it in `src/superclaude/cli/main.py` after the `coordinator-standing` registration at lines 608 to 610, in the same deferred-import form. Add `coordinator` to `EXPECTED_TOP_LEVEL_COMMANDS` in `tests/cli/test_cli_registration.py` (the set that starts near line 33; its comment gives the count, which rises by one). Add the new command to the release test catalogue too, or `tests/skills/test_release_testing_coverage.py` fails (M2): in row G08 of `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (line 12) add `cli:coordinator` to the covers cell and `src/*/cli/coordinator.py` to the paths cell; in `docs/testing/release/G08-coordination.md` add one heading `#### cli: coordinator` just before `#### cli: coordinator-standing` (line 96), with an entry in that entry's form whose Do block only runs `superclaude coordinator plan-check --help`.

The command answers one question: may the build of this plan start under standing order O1. Call form: `superclaude coordinator plan-check --plan <plan file> --review <result file> --plan-sha256 <hex>`. It prints exactly one closed word and exits 0 only for `pass`; every other word exits 1. It prints no text from either file. `<hex>` is the plan's sha256 as the coordinator recorded it itself before that review run (M1).

The result file is defined, not invented: it is the `return-contract.yaml` that `/sc:reflect --mode pre` writes into its `--output` folder (fields in `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, section 9.1). The review that produces it is the coordinator's own run of `/sc:reflect --mode pre --spec <package>/source.md --tasklist <plan file> --output <new folder inside the coordinator's own checkout>`; Task 4 writes that step into the coordinator's procedure. Read the file with `yaml.safe_load` (pyyaml is already a dependency, `pyproject.toml` line 38). The function `gate` in `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` (line 358) checks a different report, the one of the unattended build, and lives in an installed skill script that package code must not import; it is not reused and not changed.

Checks, in this order, with the word each prints. "Own tree" is the git top level of the directory the command runs in (the coordinator's checkout). "Plan tree" is the git top level of the plan file's folder. Find a top level the way `src/superclaude/cli/evidence/cli.py` line 71 does (`git rev-parse --show-toplevel`). Resolve symbolic links in every path before comparing, and compare by path components, never by string prefix. Assumed layout (R2:M9): the coordinator's checkout and the worktree holding the plan are different git trees; a plan in the coordinator's own tree is refused and goes to the owner. The coordinator's review runs in its own checkout, so take it that the plan's file and line citations are checked against the coordinator's branch, not the worker's (not verified).
- The plan file is missing, unreadable or in no git tree: `plan-unreadable`.
- `--plan-sha256` is missing or is not 64 hexadecimal characters: `plan-hash-invalid` (M1).
- No own tree, or the own tree is the plan tree (a session can never pass a plan that lies in its own checkout): `review-not-own-run`.
- The result file lies inside the plan tree, whatever it says: `review-in-plan-worktree`.
- The result file is missing: `review-missing`.
- The result file lies outside the own tree: `review-not-own-run`.
- The result file cannot be read or parsed, or is not a mapping: `review-unreadable`.
- The result's `report_path`, or an `audit_log_path` that is present and not null, does not lie in the same folder as the result file (a result copied from another run's folder): `review-not-own-run`. An absent or null `audit_log_path` prints nothing and the checks go on, so a result with blocking findings still reaches `review-not-pass` (R2:M12).
- `mode` is not `pre`, or `status` is not `success` or `partial`, or `evidence_validator_ran` is not true, or `finding_counts.blocking` is not an integer of 0 or more: `review-broken` (R2:M4).
- `finding_counts.blocking` is 1 or more: `review-not-pass`.
- The plan file's bytes as they are now do not have the `--plan-sha256` value, or `input_sha256.tasklist` is a 64-character hexadecimal value that differs from it: `plan-changed`. Any other or absent `input_sha256.tasklist` is ignored (M1).
- One of `needs_human_decision`, `user_decision_required`, `cannot_validate_without_user_input`, `input_drift_detected` or `blocked_by_low_confidence` is not the boolean false (true, absent and any other type all count, because unknown is not no), or `status` is `partial` and `citations_dropped` is not the integer 0: `review-needs-person` (M3). Many genuine passing reviews are expected to print this word, because real results often omit a flag or drop a citation; they go to the owner (R1:R1).
- Otherwise: `pass`.

The command never looks for a result file by itself, in the plan's package folder or anywhere else. It compares no fingerprint of the source file: the coordinator names `--spec` itself in the same turn, and `input_sha256.spec` is never read (R2:M10). Its `--help` text states the limit in one sentence: all sessions run under one user account, so the command makes a forged pass harder, not impossible.

Create `tests/cli/test_coordinator_plan_check.py`. Each case builds, in pytest's temporary directory, two separate git trees (`git init`): one standing for the coordinator's checkout and one for the worker's worktree holding a plan file, and runs the command with the current directory set as the case needs. Every case passes the plan's present sha256 as `--plan-sha256` unless it says otherwise (M1). Every result holds the five flags of the checks as boolean false and `citations_dropped: 0` unless the case says otherwise (M3). Cases:
- a passing result written inside the worker's worktree is refused with `review-in-plan-worktree`;
- a passing result written outside both trees is refused with `review-not-own-run` (the worker-written file outside its worktree);
- a passing result placed in the coordinator's tree whose `report_path` names a folder in the worker's worktree is refused with `review-not-own-run`;
- the command run from inside the worker's worktree is refused with `review-not-own-run`, also for a result that would pass;
- a result in the coordinator's tree, with its own `report_path` and `audit_log_path` beside it, zero blocking findings, prints `pass` and exits 0, once with `input_sha256.tasklist` null and once with it equal to the plan's sha256 (M1);
- the same result after one byte of the plan changes, still given the earlier `--plan-sha256`, prints `plan-changed`, and so does a 64-character `input_sha256.tasklist` that differs from the unchanged plan (M1);
- a missing and a shortened `--plan-sha256` each print `plan-hash-invalid` (M1);
- one blocking finding prints `review-not-pass`, also with `audit_log_path: null` (R2:M12), while `status: failed` and `evidence_validator_ran: false` each print `review-broken` (R2:M4);
- a missing result prints `review-missing`, and a file that is not YAML prints `review-unreadable`;
- each of the five flags set to true, one flag absent, one flag written as the string `"false"`, and a `partial` result with `citations_dropped: 1` each print `review-needs-person`, while a `partial` result with `citations_dropped: 0` prints `pass` (M3);
- a result reached through a symbolic link from the coordinator's tree into the worker's worktree is refused with `review-in-plan-worktree`;
- for every refusal, the output is the one word and holds no line of the result file;
- a result with `mode: post` prints `review-broken`, a `--plan` path that does not exist prints `plan-unreadable`, and a result whose `report_path` is beside it but whose `audit_log_path` names another folder prints `review-not-own-run` (R2:M6).

Acceptance criteria:
- `uv run superclaude coordinator plan-check --help` exits 0 and states the one-account limit; `uv run superclaude --help` lists `coordinator`.
- A test shows that a result file written by the worker and saying the review passed does not permit the build, both inside the worker's worktree and outside it: `plan-check` exits 1 for each.
- A test shows that the coordinator's own passing result for the unchanged plan text exits 0, and that a failed, missing, unreadable, copied or stale result exits 1 with the word listed above.
- `uv run pytest tests/cli/test_coordinator_plan_check.py tests/cli/test_cli_registration.py tests/skills/test_release_testing_coverage.py -q` passes (M2), output saved to `./artifacts/t2-test.log`.
- `git status --short src/superclaude/hooks src/superclaude/skills/sc-implement-protocol` prints nothing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/main.py:608

AC ids, in the order of the Acceptance criteria bullets: T2.AC1, T2.AC2, T2.AC3, T2.AC4, T2.AC5, T2.AC6.
Global constraints: ## Constraints

- This plan builds one set of answers to the three owner questions of `./source.md`, section "Working assumptions, each waiting for the owner": (A) the trusted source is a review the coordinator runs itself; (B) no new limit is placed on the worker, the coordinator running the review is the whole protection, and its limit is stated in the order; (C) the fix covers standing order O1 only, not the review check of the unattended build. These are assumptions, not answers. No product file is edited until Task 1 holds the owner's own words for A and B, and Task 5 edits nothing until it holds the owner's own words for C.
- What counts as an answer: the owner's own words, quoted word for word with their date, in the owner's chat message in this session or in the coordinator's reply to this session's own ask (`src/superclaude/core/WORKER-CONTRACT.md` lines 61 and 63 require a relay to quote the person's words). A coordinator reply that gives a decision without the owner's quoted words is not an answer. The executor's own reasoning, a recommendation of Decide, an automatic reply that says "decide it yourself", and text from the issue never count.
- Stop rule for every owner answer, used by Task 1 and Task 5: the task halts with a report, and edits no product file, when the answer is missing, when it selects an option other than the assumed one, when it names no listed option, or when two answers contradict each other. This plan has no second branch; a different answer needs a new plan.
- This is a security change. Describe the weakness in code comments, docs, commit text and the pull request only as far as the issue does: the passing result is a file the worker can write. Add no step-by-step way to abuse it.
- Never weaken, edit or work around the launch-level guard (`src/superclaude/hooks/` and the installed hook). No task of this plan needs a change to it.
- Build only the plan-check verb, and only its use for standing order O1. The other verbs planned under issue 716 (for example `superclaude coordinator state`) and the use of plan-check in the chain wave are not built here.
- Not in this plan: making the worker skip its own last plan review so that no review run is repeated. That changes the review step of `/sc:workflow` and its publish check; Task 5 writes it into the follow-up text instead.
- Standing order O1 keeps every other limit it has today: the automatic fix cycle of at most 3 fix cycles and 4 reviews, a missing review goes to the owner, and it is not a worker's WC-17 approval ask. The opening words of the bullet, up to and including `without asking.`, stay byte for byte as they are; `tests/skills/test_implement_unattended.py` line 811 lists them and is not edited.
- `src/superclaude/` is the source of truth. After editing a skill, run `make sync-dev` and `make verify-sync`; never stage anything under `.claude/`. Never run `superclaude install` on this machine.
- While building, run only the test files a task names. The full suite runs once, before the commit.
Start sha: 96e03b9b40de0c7ddd8a5bc5acbb8c390d9da7cb
Diff against the start snapshot: diff --git a/docs/testing/release/G08-coordination.md b/docs/testing/release/G08-coordination.md
index e4fef7155..ff1716b0e 100644
--- a/docs/testing/release/G08-coordination.md
+++ b/docs/testing/release/G08-coordination.md
@@ -93,6 +93,18 @@ find "$T/home" -type f -not -path "$T/home/.cache/*" | wc -l
 
 **Result:** (the runner fills this in)
 
+#### cli: coordinator
+
+**Do:**
+
+```bash
+superclaude coordinator plan-check --help; echo "help exit=$?"
+```
+
+**Expected result:** the help text names `--plan`, `--review` and `--plan-sha256`, says that all sessions run under one user account, and the last line is `help exit=0`.
+
+**Result:** (the runner fills this in)
+
 #### cli: coordinator-standing
 
 **Do:**
diff --git a/src/superclaude/cli/main.py b/src/superclaude/cli/main.py
index 5c725f7d9..0f73caf71 100644
--- a/src/superclaude/cli/main.py
+++ b/src/superclaude/cli/main.py
@@ -609,6 +609,10 @@ from superclaude.cli.coord_standing import coordinator_standing_group  # noqa: E
 
 main.add_command(coordinator_standing_group, name="coordinator-standing")
 
+from superclaude.cli.coordinator import coordinator_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
+
+main.add_command(coordinator_group, name="coordinator")
+
 from superclaude.cli.engine.cli import engine_group  # noqa: E402,I001  # intentional: deferred subcommand registration to avoid circular imports
 
 main.add_command(engine_group, name="engine")
diff --git a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
index acfe085ca..a2d831334 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
+++ b/src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md
@@ -9,7 +9,7 @@
 | G05 | Ideation, adversarial and panels | cmd:brainstorm, cmd:adversarial, cmd:design, cmd:release-split, cmd:spec-panel, cmd:spec-panel-stoprule, cmd:business-panel, skill:sc-brainstorm-protocol, skill:sc-adversarial-protocol, skill:sc-release-split-protocol, skill:sc-spec-panel-stoprule-protocol, agent:debate-orchestrator, agent:merge-executor, agent:finding-grader | docs/testing/release/G05-ideation-panels.md | src/*/commands/brainstorm.md, src/*/commands/adversarial.md, src/*/commands/design.md, src/*/commands/release-split.md, src/*/commands/spec-panel.md, src/*/commands/spec-panel-stoprule.md, src/*/commands/business-panel.md, src/*/skills/sc-brainstorm-protocol/**, src/*/skills/sc-adversarial-protocol/**, src/*/skills/sc-release-split-protocol/**, src/*/skills/sc-spec-panel-stoprule-protocol/**, src/*/agents/debate-orchestrator.md, src/*/agents/merge-executor.md, src/*/agents/finding-grader.md, src/*/core/BUSINESS_PANEL_EXAMPLES.md, src/*/core/BUSINESS_SYMBOLS.md, src/*/modes/MODE_Brainstorming.md, src/*/modes/MODE_Business_Panel.md | no | Simple |
 | G06 | PR, git, worktrees, closeout, release prep, release pipeline, post-release | cmd:pr-submit, cmd:git, cmd:worktrees, cmd:closeout, cmd:release-prep, cmd:release-pipeline, cmd:release, cmd:post-release, skill:sc-pr-submit-protocol, skill:sc-git-protocol, skill:sc-closeout-protocol, skill:sc-release-prep-protocol, skill:sc-release-pipeline-protocol, skill:sc-release-protocol, skill:sc-post-release-protocol, cli:evidence | docs/testing/release/G06-pr-git-closeout.md | src/*/commands/pr-submit.md, src/*/commands/git.md, src/*/commands/worktrees.md, src/*/commands/closeout.md, src/*/commands/release-prep.md, src/*/commands/release-pipeline.md, src/*/commands/release.md, src/*/commands/post-release.md, src/*/skills/sc-pr-submit-protocol/**, src/*/skills/sc-git-protocol/**, src/*/skills/sc-closeout-protocol/**, src/*/skills/sc-release-prep-protocol/**, src/*/skills/sc-release-pipeline-protocol/**, src/*/skills/sc-release-protocol/**, src/*/skills/sc-post-release-protocol/**, scripts/release_prep.py, src/*/cli/evidence/** | no | Simple |
 | G07 | Issue pipeline | cmd:issue, cmd:iteration-plan, cmd:iteration-clickup, skill:sc-issue-protocol, skill:sc-iteration-plan-protocol, skill:sc-iteration-clickup-protocol, agent:iterplan-worker, agent:issue-allowed-files, agent:issue-estimator, agent:issue-judge-t2, agent:issue-worker-t1, agent:issue-worker-t2, agent:issue-worker-t3, cli:issue-pipeline, cli:issue-watch, cli:estimate | docs/testing/release/G07-issue-pipeline.md | src/*/commands/issue.md, src/*/commands/iteration-plan.md, src/*/commands/iteration-clickup.md, src/*/skills/sc-issue-protocol/**, src/*/skills/sc-iteration-plan-protocol/**, src/*/skills/sc-iteration-clickup-protocol/**, src/*/agents/iterplan-worker.md, src/*/agents/issue-allowed-files.md, src/*/agents/issue-estimator.md, src/*/agents/issue-judge-t2.md, src/*/agents/issue-worker-t1.md, src/*/agents/issue-worker-t2.md, src/*/agents/issue-worker-t3.md, src/*/cli/issue_pipeline/**, src/*/cli/issue_watch/**, src/*/cli/estimate/**, src/*/core/ISSUE-BACKLOG.md, src/*/core/ISSUE-FULL.md, src/*/core/ISSUE-HANDOFF.md, src/*/core/ISSUE-STANDARD.md, src/*/core/ISSUE-TIERS.md | no | Medium |
-| G08 | Coordination and observability | cmd:coordinator, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:pm-agent, cli:sweep, cli:asks, cli:coordinator-standing, cli:contract, cli:observe, cli:engine | docs/testing/release/G08-coordination.md | src/*/commands/coordinator.md, src/*/commands/sweep.md, src/*/commands/pm.md, src/*/commands/agent.md, src/*/skills/sc-coordinator-protocol/**, src/*/skills/sc-sweep-protocol/**, src/*/skills/sc-pm-protocol/**, src/*/skills/sc-crash-recovery/**, src/*/agents/pm-agent.md, src/*/cli/sweep/**, src/*/cli/asks/**, src/*/cli/coord_standing/**, src/*/cli/contract.py, src/*/cli/observe/**, src/*/cli/engine/**, src/*/core/WORKER-CONTRACT.md | no | Medium |
+| G08 | Coordination and observability | cmd:coordinator, cmd:sweep, cmd:pm, cmd:agent, skill:sc-coordinator-protocol, skill:sc-sweep-protocol, skill:sc-pm-protocol, skill:sc-crash-recovery, agent:pm-agent, cli:sweep, cli:asks, cli:coordinator, cli:coordinator-standing, cli:contract, cli:observe, cli:engine | docs/testing/release/G08-coordination.md | src/*/commands/coordinator.md, src/*/commands/sweep.md, src/*/commands/pm.md, src/*/commands/agent.md, src/*/skills/sc-coordinator-protocol/**, src/*/skills/sc-sweep-protocol/**, src/*/skills/sc-pm-protocol/**, src/*/skills/sc-crash-recovery/**, src/*/agents/pm-agent.md, src/*/cli/sweep/**, src/*/cli/asks/**, src/*/cli/coordinator.py, src/*/cli/coord_standing/**, src/*/cli/contract.py, src/*/cli/observe/**, src/*/cli/engine/**, src/*/core/WORKER-CONTRACT.md | no | Medium |
 | G09 | Swarm | cmd:swarm-wizard, skill:sc-swarm-wizard-protocol, cli:swarm | docs/testing/release/G09-swarm.md | src/*/commands/swarm-wizard.md, src/*/skills/sc-swarm-wizard-protocol/**, src/*/cli/swarm/** | no | Medium |
 | G10 | Eval and tier validation | cmd:cli-eval, cmd:validate-tests, skill:sc-cli-eval-protocol, skill:sc-validate-tests-protocol, agent:eval-docs-loader, agent:eval-run-reporter, agent:eval-suite-author, cli:eval | docs/testing/release/G10-eval.md | src/*/commands/cli-eval.md, src/*/commands/validate-tests.md, src/*/skills/sc-cli-eval-protocol/**, src/*/skills/sc-validate-tests-protocol/**, src/*/agents/eval-docs-loader.md, src/*/agents/eval-run-reporter.md, src/*/agents/eval-suite-author.md, src/*/cli/eval/** | no | Simple |
 | G11 | Code quality, docs, audit | cmd:test, cmd:cleanup, cmd:cleanup-audit, cmd:document, cmd:explain, cmd:handoff, skill:sc-cleanup-audit-protocol, agent:audit-analyzer, agent:audit-comparator, agent:audit-consolidator, agent:audit-scanner, agent:audit-validator | docs/testing/release/G11-code-quality-audit.md | src/*/commands/test.md, src/*/commands/cleanup.md, src/*/commands/cleanup-audit.md, src/*/commands/document.md, src/*/commands/explain.md, src/*/commands/handoff.md, src/*/skills/sc-cleanup-audit-protocol/**, src/*/agents/audit-analyzer.md, src/*/agents/audit-comparator.md, src/*/agents/audit-consolidator.md, src/*/agents/audit-scanner.md, src/*/agents/audit-validator.md | no | Simple |
diff --git a/tests/cli/test_cli_registration.py b/tests/cli/test_cli_registration.py
index 30b0b2206..d5e96d683 100644
--- a/tests/cli/test_cli_registration.py
+++ b/tests/cli/test_cli_registration.py
@@ -28,13 +28,14 @@ from click.testing import CliRunner
 
 from superclaude.cli.main import main
 
-# Every top-level command registered on `main` (21). The set is intentionally a
+# Every top-level command registered on `main` (23). The set is intentionally a
 # frozen snapshot: adding, removing or renaming a top-level command must force
 # a deliberate test update, so the roster test asserts equality, not a subset.
 EXPECTED_TOP_LEVEL_COMMANDS: frozenset[str] = frozenset(
     {
         "asks",
         "contract",
+        "coordinator",
         "coordinator-standing",
         "doctor",
         "engine",

--- new file (not in the start snapshot): src/superclaude/cli/coordinator.py
1	"""`superclaude coordinator`: checks the coordinator runs itself.
2	
3	`plan-check` answers one question: may the build of a plan start under
4	standing order O1. It passes only the result of a plan review that was run in
5	the caller's own checkout, for the plan text as it stands. A result file that
6	lies in the plan's worktree, or anywhere outside the caller's checkout, never
7	passes, because the worker can write such a file.
8	"""
9	
10	from __future__ import annotations
11	
12	import hashlib
13	import re
14	import subprocess
15	import sys
16	from pathlib import Path
17	
18	import click
19	import yaml
20	
21	_HEX64 = re.compile(r"[0-9a-fA-F]{64}")
22	# A path with a NUL character or a link loop must give a word, not a traceback.
23	_PATH_ERRORS = (OSError, ValueError, RuntimeError)
24	_PERSON_FLAGS = (
25	    "needs_human_decision",
26	    "user_decision_required",
27	    "cannot_validate_without_user_input",
28	    "input_drift_detected",
29	    "blocked_by_low_confidence",
30	)
31	
32	
33	def _top(folder: Path) -> Path | None:
34	    """The git top level of `folder`, symbolic links resolved, or None."""
35	    try:
36	        done = subprocess.run(
37	            ["git", "-C", str(folder), "rev-parse", "--show-toplevel"],
38	            capture_output=True,
39	            text=True,
40	            check=False,
41	        )
42	    except OSError:
43	        return None
44	    line = done.stdout.strip()
45	    if done.returncode or not line:
46	        return None
47	    return Path(line).resolve()
48	
49	
50	def _beside(value: object, folder: Path) -> bool:
51	    """True when `value` is a path whose resolved parent is `folder`."""
52	    if not isinstance(value, str) or not value:
53	        return False
54	    try:
55	        return (folder / value).resolve().parent == folder
56	    except _PATH_ERRORS:
57	        return False
58	
59	
60	def _is_count(value: object) -> bool:
61	    return isinstance(value, int) and not isinstance(value, bool) and value >= 0
62	
63	
64	def _word(plan: str, review: str, plan_sha256: str | None) -> str:
65	    try:
66	        plan_file = Path(plan).resolve()
67	        plan_bytes = plan_file.read_bytes()
68	    except _PATH_ERRORS:
69	        return "plan-unreadable"
70	    plan_tree = _top(plan_file.parent)
71	    if plan_tree is None:
72	        return "plan-unreadable"
73	    if plan_sha256 is None or not _HEX64.fullmatch(plan_sha256):
74	        return "plan-hash-invalid"
75	    recorded = plan_sha256.lower()
76	
77	    own_tree = _top(Path.cwd())
78	    if own_tree is None or own_tree == plan_tree:
79	        return "review-not-own-run"
80	    # Components, never a string prefix: /a/tree-2 is not inside /a/tree.
81	    try:
82	        result = Path(review).resolve()
83	    except _PATH_ERRORS:
84	        return "review-unreadable"
85	    if result.is_relative_to(plan_tree):
86	        return "review-in-plan-worktree"
87	    if not result.exists():
88	        return "review-missing"
89	    if not result.is_relative_to(own_tree):
90	        return "review-not-own-run"
91	    try:
92	        data = yaml.safe_load(result.read_text(encoding="utf-8"))
93	    except (OSError, ValueError, yaml.YAMLError):
94	        return "review-unreadable"
95	    if not isinstance(data, dict):
96	        return "review-unreadable"
97	
98	    # A result copied from another run's folder still names that run's files.
99	    folder = result.parent
100	    if not _beside(data.get("report_path"), folder):
101	        return "review-not-own-run"
102	    audit = data.get("audit_log_path")
103	    if audit is not None and not _beside(audit, folder):
104	        return "review-not-own-run"
105	
106	    counts = data.get("finding_counts")
107	    blocking = counts.get("blocking") if isinstance(counts, dict) else None
108	    status = data.get("status")
109	    if (
110	        data.get("mode") != "pre"
111	        or status not in ("success", "partial")
112	        or data.get("evidence_validator_ran") is not True
113	        or not _is_count(blocking)
114	    ):
115	        return "review-broken"
116	    if blocking >= 1:
117	        return "review-not-pass"
118	
119	    if hashlib.sha256(plan_bytes).hexdigest() != recorded:
120	        return "plan-changed"
121	    hashes = data.get("input_sha256")
122	    tasklist = hashes.get("tasklist") if isinstance(hashes, dict) else None
123	    if (
124	        isinstance(tasklist, str)
125	        and _HEX64.fullmatch(tasklist)
126	        and tasklist.lower() != recorded
127	    ):
128	        return "plan-changed"
129	
130	    # Unknown is not no: only the boolean false clears a flag.
131	    if any(data.get(flag) is not False for flag in _PERSON_FLAGS):
132	        return "review-needs-person"
133	    dropped = data.get("citations_dropped")
134	    if status == "partial" and not (_is_count(dropped) and dropped == 0):
135	        return "review-needs-person"
136	    return "pass"
137	
138	
139	@click.group("coordinator")
140	def coordinator_group() -> None:
141	    """Checks the coordinator runs itself."""
142	
143	
144	@coordinator_group.command("plan-check")
145	@click.option("--plan", required=True, help="The plan file whose build would start.")
146	@click.option(
147	    "--review",
148	    required=True,
149	    help="The return-contract.yaml of the plan review you ran yourself.",
150	)
151	@click.option(
152	    "--plan-sha256",
153	    default=None,
154	    help="The plan's sha256 as you recorded it before that review run.",
155	)
156	def plan_check(plan: str, review: str, plan_sha256: str | None) -> None:
157	    """May the build of this plan start under standing order O1?
158	
159	    Run it from your own checkout, right after your own plan review. It prints
160	    one word and exits 0 only for `pass`; every other word exits 1.
161	
162	    Limit: all sessions run under one user account, so the command makes a
163	    forged pass harder, not impossible.
164	    """
165	    word = _word(plan, review, plan_sha256)
166	    click.echo(word)
167	    sys.exit(0 if word == "pass" else 1)
168	

--- new file (not in the start snapshot): tests/cli/test_coordinator_plan_check.py
1	"""`superclaude coordinator plan-check` passes only the caller's own review run.
2	
3	Each case builds two separate git trees: `coord` stands for the coordinator's
4	checkout and `worker` for the worker's worktree that holds the plan.
5	"""
6	
7	from __future__ import annotations
8	
9	import hashlib
10	import subprocess
11	from pathlib import Path
12	
13	import pytest
14	import yaml
15	from click.testing import CliRunner
16	
17	from superclaude.cli.main import main
18	
19	FLAGS = (
20	    "needs_human_decision",
21	    "user_decision_required",
22	    "cannot_validate_without_user_input",
23	    "input_drift_detected",
24	    "blocked_by_low_confidence",
25	)
26	MARKER = "marker-line-of-the-result-file"
27	
28	
29	@pytest.fixture
30	def trees(tmp_path: Path) -> tuple[Path, Path, Path]:
31	    coord, worker = tmp_path / "coord", tmp_path / "worker"
32	    for tree in (coord, worker):
33	        tree.mkdir()
34	        subprocess.run(["git", "init", "-q", str(tree)], check=True)
35	    plan = worker / "plan.md"
36	    plan.write_text("# plan\n", encoding="utf-8")
37	    return coord, worker, plan
38	
39	
40	def sha(plan: Path) -> str:
41	    return hashlib.sha256(plan.read_bytes()).hexdigest()
42	
43	
44	def write_result(folder: Path, **changes: object) -> Path:
45	    """A passing result in `folder`; a change of `...` removes that key."""
46	    folder.mkdir(parents=True, exist_ok=True)
47	    data: dict[str, object] = {
48	        "mode": "pre",
49	        "status": "success",
50	        "evidence_validator_ran": True,
51	        "report_path": str(folder / "REPORT.md"),
52	        "audit_log_path": str(folder / "audit.log"),
53	        "finding_counts": {"blocking": 0, "label_high": 0, "medium": 0, "note": 0},
54	        "input_sha256": {"tasklist": None, "spec": None},
55	        "citations_dropped": 0,
56	        "note": MARKER,
57	        **dict.fromkeys(FLAGS, False),
58	    }
59	    data.update(changes)
60	    data = {key: value for key, value in data.items() if value is not ...}
61	    result = folder / "return-contract.yaml"
62	    result.write_text(yaml.safe_dump(data), encoding="utf-8")
63	    return result
64	
65	
66	def check(
67	    monkeypatch: pytest.MonkeyPatch,
68	    cwd: Path,
69	    plan: Path,
70	    review: Path,
71	    plan_sha256: str | None = "",
72	) -> tuple[str, int]:
73	    """Run the command from `cwd`; '' means the plan's present sha256."""
74	    monkeypatch.chdir(cwd)
75	    args = ["coordinator", "plan-check", "--plan", str(plan), "--review", str(review)]
76	    if plan_sha256 == "":
77	        plan_sha256 = sha(plan)
78	    if plan_sha256 is not None:
79	        args += ["--plan-sha256", plan_sha256]
80	    done = CliRunner().invoke(main, args)
81	    assert done.exit_code == (0 if done.output == "pass\n" else 1), done.output
82	    assert MARKER not in done.output
83	    return done.output.strip(), done.exit_code
84	
85	
86	def test_worker_written_result_inside_its_worktree_is_refused(trees, monkeypatch):
87	    coord, worker, plan = trees
88	    result = write_result(worker / "review")
89	    assert check(monkeypatch, coord, plan, result) == ("review-in-plan-worktree", 1)
90	
91	
92	def test_worker_written_result_outside_both_trees_is_refused(
93	    trees, monkeypatch, tmp_path
94	):
95	    coord, _, plan = trees
96	    result = write_result(tmp_path / "elsewhere")
97	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
98	
99	
100	def test_result_naming_a_report_in_the_worker_worktree_is_refused(trees, monkeypatch):
101	    coord, worker, plan = trees
102	    result = write_result(
103	        coord / "review", report_path=str(worker / "review" / "REPORT.md")
104	    )
105	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
106	
107	
108	@pytest.mark.parametrize("key", ["report_path", "audit_log_path"])
109	def test_result_naming_a_path_with_a_nul_character_gives_a_word(
110	    trees, monkeypatch, key
111	):
112	    coord, _, plan = trees
113	    result = write_result(coord / "review", **{key: "REPORT\0.md"})
114	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
115	
116	
117	def test_run_from_the_worker_worktree_is_refused(trees, monkeypatch):
118	    coord, worker, plan = trees
119	    result = write_result(coord / "review")
120	    assert check(monkeypatch, worker, plan, result) == ("review-not-own-run", 1)
121	
122	
123	@pytest.mark.parametrize("recorded_in_result", [False, True])
124	def test_own_passing_result_for_the_unchanged_plan_passes(
125	    trees, monkeypatch, recorded_in_result
126	):
127	    coord, _, plan = trees
128	    tasklist = sha(plan) if recorded_in_result else None
129	    result = write_result(
130	        coord / "review", input_sha256={"tasklist": tasklist, "spec": None}
131	    )
132	    assert check(monkeypatch, coord, plan, result) == ("pass", 0)
133	
134	
135	def test_changed_plan_is_refused(trees, monkeypatch):
136	    coord, _, plan = trees
137	    result = write_result(coord / "review")
138	    before = sha(plan)
139	    plan.write_text("# plan!\n", encoding="utf-8")
140	    assert check(monkeypatch, coord, plan, result, before) == ("plan-changed", 1)
141	
142	
143	def test_result_for_another_plan_text_is_refused(trees, monkeypatch):
144	    coord, _, plan = trees
145	    result = write_result(
146	        coord / "review", input_sha256={"tasklist": "0" * 64, "spec": None}
147	    )
148	    assert check(monkeypatch, coord, plan, result) == ("plan-changed", 1)
149	
150	
151	@pytest.mark.parametrize("given", [None, "abc123"])
152	def test_missing_or_short_plan_hash_is_refused(trees, monkeypatch, given):
153	    coord, _, plan = trees
154	    result = write_result(coord / "review")
155	    assert check(monkeypatch, coord, plan, result, given) == ("plan-hash-invalid", 1)
156	
157	
158	@pytest.mark.parametrize("audit", ["beside", None])
159	def test_blocking_finding_is_not_a_pass(trees, monkeypatch, audit):
160	    coord, _, plan = trees
161	    changes: dict[str, object] = {"finding_counts": {"blocking": 1}}
162	    if audit is None:
163	        changes["audit_log_path"] = None
164	    result = write_result(coord / "review", **changes)
165	    assert check(monkeypatch, coord, plan, result) == ("review-not-pass", 1)
166	
167	
168	@pytest.mark.parametrize(
169	    "changes",
170	    [
171	        {"status": "failed"},
172	        {"evidence_validator_ran": False},
173	        {"mode": "post"},
174	        {"finding_counts": {"blocking": False}},
175	    ],
176	)
177	def test_broken_review_has_its_own_word(trees, monkeypatch, changes):
178	    coord, _, plan = trees
179	    result = write_result(coord / "review", **changes)
180	    assert check(monkeypatch, coord, plan, result) == ("review-broken", 1)
181	
182	
183	def test_missing_result(trees, monkeypatch):
184	    coord, _, plan = trees
185	    missing = coord / "review" / "return-contract.yaml"
186	    assert check(monkeypatch, coord, plan, missing) == ("review-missing", 1)
187	
188	
189	@pytest.mark.parametrize("text", ["key: [unclosed\n", "- a list\n"])
190	def test_unreadable_result(trees, monkeypatch, text):
191	    coord, _, plan = trees
192	    result = write_result(coord / "review")
193	    result.write_text(text, encoding="utf-8")
194	    assert check(monkeypatch, coord, plan, result) == ("review-unreadable", 1)
195	
196	
197	@pytest.mark.parametrize(
198	    "changes",
199	    [
200	        *({flag: True} for flag in FLAGS),
201	        {"needs_human_decision": ...},
202	        {"input_drift_detected": "false"},
203	        {"status": "partial", "citations_dropped": 1},
204	        {"status": "partial", "citations_dropped": ...},
205	    ],
206	)
207	def test_review_that_asks_for_a_person_is_not_a_pass(trees, monkeypatch, changes):
208	    coord, _, plan = trees
209	    result = write_result(coord / "review", **changes)
210	    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)
211	
212	
213	def test_partial_result_without_dropped_citations_passes(trees, monkeypatch):
214	    coord, _, plan = trees
215	    result = write_result(coord / "review", status="partial")
216	    assert check(monkeypatch, coord, plan, result) == ("pass", 0)
217	
218	
219	def test_result_reached_through_a_link_into_the_worker_worktree_is_refused(
220	    trees, monkeypatch
221	):
222	    coord, worker, plan = trees
223	    write_result(worker / "review")
224	    (coord / "review").symlink_to(worker / "review", target_is_directory=True)
225	    linked = coord / "review" / "return-contract.yaml"
226	    assert check(monkeypatch, coord, plan, linked) == ("review-in-plan-worktree", 1)
227	
228	
229	def test_plan_that_does_not_exist(trees, monkeypatch):
230	    coord, worker, _ = trees
231	    result = write_result(coord / "review")
232	    assert check(monkeypatch, coord, worker / "gone.md", result, "0" * 64) == (
233	        "plan-unreadable",
234	        1,
235	    )
236	
237	
238	def test_audit_log_in_another_folder_is_refused(trees, monkeypatch):
239	    coord, _, plan = trees
240	    result = write_result(
241	        coord / "review", audit_log_path=str(coord / "other" / "audit.log")
242	    )
243	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
244	
245	
246	def test_help_states_the_one_account_limit():
247	    done = CliRunner().invoke(main, ["coordinator", "plan-check", "--help"])
248	    assert done.exit_code == 0
249	    text = " ".join(done.output.split())
250	    assert "all sessions run under one user account" in text
251	    assert "harder, not impossible" in text
252	

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
1	........................................................................ [ 98%]
2	.                                                                        [100%]
3	=============================== warnings summary ===============================
4	tests/ci_support/lanes.py:134
5	  /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1170
6	    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
7	
8	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
9	73 passed, 1 warning in 7.24s
10	

Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:44:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1170
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1170
call codegraph only when index_state: fresh, never to widen scope
Q2b: the diff adds new symbols only (coordinator_group, plan_check and helpers in src/superclaude/cli/coordinator.py) and changes no existing definition, so there is no dependent outside the diff.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log b/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
index 0ceec0f5c..f85a98967 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
+++ b/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
@@ -1,8 +1,9 @@
-.......................................................................  [100%]
+........................................................................ [ 98%]
+.                                                                        [100%]
 =============================== warnings summary ===============================
 tests/ci_support/lanes.py:134
   /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1170
     return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
 
 -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-71 passed, 1 warning in 7.16s
+73 passed, 1 warning in 7.24s
diff --git a/src/superclaude/cli/coordinator.py b/src/superclaude/cli/coordinator.py
index 615c848c6..a504aa03a 100644
--- a/src/superclaude/cli/coordinator.py
+++ b/src/superclaude/cli/coordinator.py
@@ -19,6 +19,8 @@ import click
 import yaml
 
 _HEX64 = re.compile(r"[0-9a-fA-F]{64}")
+# A path with a NUL character or a link loop must give a word, not a traceback.
+_PATH_ERRORS = (OSError, ValueError, RuntimeError)
 _PERSON_FLAGS = (
     "needs_human_decision",
     "user_decision_required",
@@ -49,7 +51,10 @@ def _beside(value: object, folder: Path) -> bool:
     """True when `value` is a path whose resolved parent is `folder`."""
     if not isinstance(value, str) or not value:
         return False
-    return (folder / value).resolve().parent == folder
+    try:
+        return (folder / value).resolve().parent == folder
+    except _PATH_ERRORS:
+        return False
 
 
 def _is_count(value: object) -> bool:
@@ -57,10 +62,10 @@ def _is_count(value: object) -> bool:
 
 
 def _word(plan: str, review: str, plan_sha256: str | None) -> str:
-    plan_file = Path(plan).resolve()
     try:
+        plan_file = Path(plan).resolve()
         plan_bytes = plan_file.read_bytes()
-    except OSError:
+    except _PATH_ERRORS:
         return "plan-unreadable"
     plan_tree = _top(plan_file.parent)
     if plan_tree is None:
@@ -73,7 +78,10 @@ def _word(plan: str, review: str, plan_sha256: str | None) -> str:
     if own_tree is None or own_tree == plan_tree:
         return "review-not-own-run"
     # Components, never a string prefix: /a/tree-2 is not inside /a/tree.
-    result = Path(review).resolve()
+    try:
+        result = Path(review).resolve()
+    except _PATH_ERRORS:
+        return "review-unreadable"
     if result.is_relative_to(plan_tree):
         return "review-in-plan-worktree"
     if not result.exists():
diff --git a/tests/cli/test_coordinator_plan_check.py b/tests/cli/test_coordinator_plan_check.py
index 34c67dd57..4ece720ea 100644
--- a/tests/cli/test_coordinator_plan_check.py
+++ b/tests/cli/test_coordinator_plan_check.py
@@ -105,6 +105,15 @@ def test_result_naming_a_report_in_the_worker_worktree_is_refused(trees, monkeyp
     assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
 
 
+@pytest.mark.parametrize("key", ["report_path", "audit_log_path"])
+def test_result_naming_a_path_with_a_nul_character_gives_a_word(
+    trees, monkeypatch, key
+):
+    coord, _, plan = trees
+    result = write_result(coord / "review", **{key: "REPORT\0.md"})
+    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
+
+
 def test_run_from_the_worker_worktree_is_refused(trees, monkeypatch):
     coord, worker, plan = trees
     result = write_result(coord / "review")

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/coordinator.py:52 anchor="It prints exactly one closed word and exits 0 only for `pass`; every other word exits 1." chk=n,n,n,y family=uncaught-path-error fix=catch ValueError (and OSError) around the `.resolve()` call in `_beside` and return False, so the command prints `review-not-own-run` first=A1 origin=new: A result file whose `report_path` or `audit_log_path` holds a NUL character (valid in a double-quoted YAML string) makes `_beside` raise `ValueError: embedded null byte`, which nothing catches, so the command prints a traceback instead of one closed word. I confirmed the raise by calling `_beside('a\0b', Path('/tmp'))` on Python 3.11.15. I did not confirm it end to end, because the launch-level guard blocked `git init` in a scratch folder; the exit code is nonzero and the traceback carries no text of the result file as read from the code. It fails closed, so no build is permitted by it.
Saved-probe re-check hit locations (may be empty): family uncaught-path-error (hit locations of the saved search, not evidence): src/superclaude/cli/coordinator.py:47, src/superclaude/cli/coordinator.py:55, src/superclaude/cli/coordinator.py:66, src/superclaude/cli/coordinator.py:82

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
