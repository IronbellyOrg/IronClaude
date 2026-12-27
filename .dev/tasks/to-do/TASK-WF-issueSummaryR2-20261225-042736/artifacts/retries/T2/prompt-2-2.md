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
77	    try:
78	        own_tree = _top(Path.cwd())
79	    except OSError:  # the current folder was deleted
80	        own_tree = None
81	    if own_tree is None or own_tree == plan_tree:
82	        return "review-not-own-run"
83	    # Components, never a string prefix: /a/tree-2 is not inside /a/tree.
84	    try:
85	        result = Path(review).resolve()
86	        if result.is_relative_to(plan_tree):
87	            return "review-in-plan-worktree"
88	        if not result.exists():
89	            return "review-missing"
90	    except _PATH_ERRORS:
91	        return "review-unreadable"
92	    if not result.is_relative_to(own_tree):
93	        return "review-not-own-run"
94	    try:
95	        data = yaml.safe_load(result.read_text(encoding="utf-8"))
96	    except (*_PATH_ERRORS, yaml.YAMLError):  # RecursionError is a RuntimeError
97	        return "review-unreadable"
98	    if not isinstance(data, dict):
99	        return "review-unreadable"
100	
101	    # A result copied from another run's folder still names that run's files.
102	    folder = result.parent
103	    if not _beside(data.get("report_path"), folder):
104	        return "review-not-own-run"
105	    audit = data.get("audit_log_path")
106	    if audit is not None and not _beside(audit, folder):
107	        return "review-not-own-run"
108	
109	    counts = data.get("finding_counts")
110	    blocking = counts.get("blocking") if isinstance(counts, dict) else None
111	    status = data.get("status")
112	    if (
113	        data.get("mode") != "pre"
114	        or status not in ("success", "partial")
115	        or data.get("evidence_validator_ran") is not True
116	        or not _is_count(blocking)
117	    ):
118	        return "review-broken"
119	    if blocking >= 1:
120	        return "review-not-pass"
121	
122	    if hashlib.sha256(plan_bytes).hexdigest() != recorded:
123	        return "plan-changed"
124	    hashes = data.get("input_sha256")
125	    tasklist = hashes.get("tasklist") if isinstance(hashes, dict) else None
126	    if (
127	        isinstance(tasklist, str)
128	        and _HEX64.fullmatch(tasklist)
129	        and tasklist.lower() != recorded
130	    ):
131	        return "plan-changed"
132	
133	    # Unknown is not no: only the boolean false clears a flag.
134	    if any(data.get(flag) is not False for flag in _PERSON_FLAGS):
135	        return "review-needs-person"
136	    dropped = data.get("citations_dropped")
137	    if status == "partial" and not (_is_count(dropped) and dropped == 0):
138	        return "review-needs-person"
139	    return "pass"
140	
141	
142	@click.group("coordinator")
143	def coordinator_group() -> None:
144	    """Checks the coordinator runs itself."""
145	
146	
147	@coordinator_group.command("plan-check")
148	@click.option("--plan", required=True, help="The plan file whose build would start.")
149	@click.option(
150	    "--review",
151	    required=True,
152	    help="The return-contract.yaml of the plan review you ran yourself.",
153	)
154	@click.option(
155	    "--plan-sha256",
156	    default=None,
157	    help="The plan's sha256 as you recorded it before that review run.",
158	)
159	def plan_check(plan: str, review: str, plan_sha256: str | None) -> None:
160	    """May the build of this plan start under standing order O1?
161	
162	    Run it from your own checkout, right after your own plan review. It prints
163	    one word and exits 0 only for `pass`; every other word exits 1.
164	
165	    Limit: all sessions run under one user account, so the command makes a
166	    forged pass harder, not impossible.
167	    """
168	    word = _word(plan, review, plan_sha256)
169	    click.echo(word)
170	    sys.exit(0 if word == "pass" else 1)
171	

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
10	import os
11	import subprocess
12	from pathlib import Path
13	
14	import pytest
15	import yaml
16	from click.testing import CliRunner
17	
18	from superclaude.cli.main import main
19	
20	FLAGS = (
21	    "needs_human_decision",
22	    "user_decision_required",
23	    "cannot_validate_without_user_input",
24	    "input_drift_detected",
25	    "blocked_by_low_confidence",
26	)
27	MARKER = "marker-line-of-the-result-file"
28	
29	
30	@pytest.fixture
31	def trees(tmp_path: Path) -> tuple[Path, Path, Path]:
32	    coord, worker = tmp_path / "coord", tmp_path / "worker"
33	    for tree in (coord, worker):
34	        tree.mkdir()
35	        subprocess.run(["git", "init", "-q", str(tree)], check=True)
36	    plan = worker / "plan.md"
37	    plan.write_text("# plan\n", encoding="utf-8")
38	    return coord, worker, plan
39	
40	
41	def sha(plan: Path) -> str:
42	    return hashlib.sha256(plan.read_bytes()).hexdigest()
43	
44	
45	def write_result(folder: Path, **changes: object) -> Path:
46	    """A passing result in `folder`; a change of `...` removes that key."""
47	    folder.mkdir(parents=True, exist_ok=True)
48	    data: dict[str, object] = {
49	        "mode": "pre",
50	        "status": "success",
51	        "evidence_validator_ran": True,
52	        "report_path": str(folder / "REPORT.md"),
53	        "audit_log_path": str(folder / "audit.log"),
54	        "finding_counts": {"blocking": 0, "label_high": 0, "medium": 0, "note": 0},
55	        "input_sha256": {"tasklist": None, "spec": None},
56	        "citations_dropped": 0,
57	        "note": MARKER,
58	        **dict.fromkeys(FLAGS, False),
59	    }
60	    data.update(changes)
61	    data = {key: value for key, value in data.items() if value is not ...}
62	    result = folder / "return-contract.yaml"
63	    result.write_text(yaml.safe_dump(data), encoding="utf-8")
64	    return result
65	
66	
67	def check(
68	    monkeypatch: pytest.MonkeyPatch,
69	    cwd: Path,
70	    plan: Path,
71	    review: Path,
72	    plan_sha256: str | None = "",
73	) -> tuple[str, int]:
74	    """Run the command from `cwd`; '' means the plan's present sha256."""
75	    monkeypatch.chdir(cwd)
76	    args = ["coordinator", "plan-check", "--plan", str(plan), "--review", str(review)]
77	    if plan_sha256 == "":
78	        plan_sha256 = sha(plan)
79	    if plan_sha256 is not None:
80	        args += ["--plan-sha256", plan_sha256]
81	    done = CliRunner().invoke(main, args)
82	    assert done.exit_code == (0 if done.output == "pass\n" else 1), done.output
83	    assert MARKER not in done.output
84	    return done.output.strip(), done.exit_code
85	
86	
87	def test_worker_written_result_inside_its_worktree_is_refused(trees, monkeypatch):
88	    coord, worker, plan = trees
89	    result = write_result(worker / "review")
90	    assert check(monkeypatch, coord, plan, result) == ("review-in-plan-worktree", 1)
91	
92	
93	def test_worker_written_result_outside_both_trees_is_refused(
94	    trees, monkeypatch, tmp_path
95	):
96	    coord, _, plan = trees
97	    result = write_result(tmp_path / "elsewhere")
98	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
99	
100	
101	def test_result_naming_a_report_in_the_worker_worktree_is_refused(trees, monkeypatch):
102	    coord, worker, plan = trees
103	    result = write_result(
104	        coord / "review", report_path=str(worker / "review" / "REPORT.md")
105	    )
106	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
107	
108	
109	@pytest.mark.parametrize("key", ["report_path", "audit_log_path"])
110	def test_result_naming_a_path_with_a_nul_character_gives_a_word(
111	    trees, monkeypatch, key
112	):
113	    coord, _, plan = trees
114	    result = write_result(coord / "review", **{key: "REPORT\0.md"})
115	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
116	
117	
118	@pytest.mark.skipif(os.geteuid() == 0, reason="root may look into any folder")
119	def test_result_in_a_folder_that_may_not_be_read_gives_a_word(trees, monkeypatch):
120	    coord, _, plan = trees
121	    result = write_result(coord / "review")
122	    result.parent.chmod(0)
123	    try:
124	        assert check(monkeypatch, coord, plan, result) == ("review-unreadable", 1)
125	    finally:
126	        result.parent.chmod(0o700)
127	
128	
129	def test_run_from_a_deleted_folder_gives_a_word(trees, monkeypatch, tmp_path):
130	    coord, _, plan = trees
131	    result = write_result(coord / "review")
132	    gone = tmp_path / "gone"
133	    gone.mkdir()
134	    monkeypatch.chdir(gone)
135	    gone.rmdir()
136	    args = ["coordinator", "plan-check", "--plan", str(plan), "--review", str(result)]
137	    done = CliRunner().invoke(main, [*args, "--plan-sha256", sha(plan)])
138	    assert (done.output, done.exit_code) == ("review-not-own-run\n", 1)
139	
140	
141	def test_run_from_the_worker_worktree_is_refused(trees, monkeypatch):
142	    coord, worker, plan = trees
143	    result = write_result(coord / "review")
144	    assert check(monkeypatch, worker, plan, result) == ("review-not-own-run", 1)
145	
146	
147	@pytest.mark.parametrize("recorded_in_result", [False, True])
148	def test_own_passing_result_for_the_unchanged_plan_passes(
149	    trees, monkeypatch, recorded_in_result
150	):
151	    coord, _, plan = trees
152	    tasklist = sha(plan) if recorded_in_result else None
153	    result = write_result(
154	        coord / "review", input_sha256={"tasklist": tasklist, "spec": None}
155	    )
156	    assert check(monkeypatch, coord, plan, result) == ("pass", 0)
157	
158	
159	def test_changed_plan_is_refused(trees, monkeypatch):
160	    coord, _, plan = trees
161	    result = write_result(coord / "review")
162	    before = sha(plan)
163	    plan.write_text("# plan!\n", encoding="utf-8")
164	    assert check(monkeypatch, coord, plan, result, before) == ("plan-changed", 1)
165	
166	
167	def test_result_for_another_plan_text_is_refused(trees, monkeypatch):
168	    coord, _, plan = trees
169	    result = write_result(
170	        coord / "review", input_sha256={"tasklist": "0" * 64, "spec": None}
171	    )
172	    assert check(monkeypatch, coord, plan, result) == ("plan-changed", 1)
173	
174	
175	@pytest.mark.parametrize("given", [None, "abc123"])
176	def test_missing_or_short_plan_hash_is_refused(trees, monkeypatch, given):
177	    coord, _, plan = trees
178	    result = write_result(coord / "review")
179	    assert check(monkeypatch, coord, plan, result, given) == ("plan-hash-invalid", 1)
180	
181	
182	@pytest.mark.parametrize("audit", ["beside", None])
183	def test_blocking_finding_is_not_a_pass(trees, monkeypatch, audit):
184	    coord, _, plan = trees
185	    changes: dict[str, object] = {"finding_counts": {"blocking": 1}}
186	    if audit is None:
187	        changes["audit_log_path"] = None
188	    result = write_result(coord / "review", **changes)
189	    assert check(monkeypatch, coord, plan, result) == ("review-not-pass", 1)
190	
191	
192	@pytest.mark.parametrize(
193	    "changes",
194	    [
195	        {"status": "failed"},
196	        {"evidence_validator_ran": False},
197	        {"mode": "post"},
198	        {"finding_counts": {"blocking": False}},
199	    ],
200	)
201	def test_broken_review_has_its_own_word(trees, monkeypatch, changes):
202	    coord, _, plan = trees
203	    result = write_result(coord / "review", **changes)
204	    assert check(monkeypatch, coord, plan, result) == ("review-broken", 1)
205	
206	
207	def test_missing_result(trees, monkeypatch):
208	    coord, _, plan = trees
209	    missing = coord / "review" / "return-contract.yaml"
210	    assert check(monkeypatch, coord, plan, missing) == ("review-missing", 1)
211	
212	
213	@pytest.mark.parametrize("text", ["key: [unclosed\n", "- a list\n"])
214	def test_unreadable_result(trees, monkeypatch, text):
215	    coord, _, plan = trees
216	    result = write_result(coord / "review")
217	    result.write_text(text, encoding="utf-8")
218	    assert check(monkeypatch, coord, plan, result) == ("review-unreadable", 1)
219	
220	
221	@pytest.mark.parametrize(
222	    "changes",
223	    [
224	        *({flag: True} for flag in FLAGS),
225	        {"needs_human_decision": ...},
226	        {"input_drift_detected": "false"},
227	        {"status": "partial", "citations_dropped": 1},
228	        {"status": "partial", "citations_dropped": ...},
229	    ],
230	)
231	def test_review_that_asks_for_a_person_is_not_a_pass(trees, monkeypatch, changes):
232	    coord, _, plan = trees
233	    result = write_result(coord / "review", **changes)
234	    assert check(monkeypatch, coord, plan, result) == ("review-needs-person", 1)
235	
236	
237	def test_partial_result_without_dropped_citations_passes(trees, monkeypatch):
238	    coord, _, plan = trees
239	    result = write_result(coord / "review", status="partial")
240	    assert check(monkeypatch, coord, plan, result) == ("pass", 0)
241	
242	
243	def test_result_reached_through_a_link_into_the_worker_worktree_is_refused(
244	    trees, monkeypatch
245	):
246	    coord, worker, plan = trees
247	    write_result(worker / "review")
248	    (coord / "review").symlink_to(worker / "review", target_is_directory=True)
249	    linked = coord / "review" / "return-contract.yaml"
250	    assert check(monkeypatch, coord, plan, linked) == ("review-in-plan-worktree", 1)
251	
252	
253	def test_plan_that_does_not_exist(trees, monkeypatch):
254	    coord, worker, _ = trees
255	    result = write_result(coord / "review")
256	    assert check(monkeypatch, coord, worker / "gone.md", result, "0" * 64) == (
257	        "plan-unreadable",
258	        1,
259	    )
260	
261	
262	def test_audit_log_in_another_folder_is_refused(trees, monkeypatch):
263	    coord, _, plan = trees
264	    result = write_result(
265	        coord / "review", audit_log_path=str(coord / "other" / "audit.log")
266	    )
267	    assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
268	
269	
270	def test_help_states_the_one_account_limit():
271	    done = CliRunner().invoke(main, ["coordinator", "plan-check", "--help"])
272	    assert done.exit_code == 0
273	    text = " ".join(done.output.split())
274	    assert "all sessions run under one user account" in text
275	    assert "harder, not impossible" in text
276	

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
1	........................................................................ [ 96%]
2	...                                                                      [100%]
3	=============================== warnings summary ===============================
4	tests/ci_support/lanes.py:134
5	  /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1170
6	    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
7	
8	-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
9	75 passed, 1 warning in 5.93s
10	

Codegraph context
index_state: fresh
checked_at: 2026-12-25T04:44:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1170
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1170
call codegraph only when index_state: fresh, never to widen scope
Q2b: the diff adds new symbols only (coordinator_group, plan_check and helpers in src/superclaude/cli/coordinator.py) and changes no existing definition, so there is no dependent outside the diff.

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log b/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
index f85a98967..9461983f2 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
+++ b/.dev/tasks/to-do/TASK-WF-issueSummaryR2-20261225-042736/artifacts/t2-test.log
@@ -1,9 +1,9 @@
-........................................................................ [ 98%]
-.                                                                        [100%]
+........................................................................ [ 96%]
+...                                                                      [100%]
 =============================== warnings summary ===============================
 tests/ci_support/lanes.py:134
   /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.py:134: UserWarning: /home/coder/workspaces/worktrees/IronClaude/issue-1170/tests/ci_support/lanes.yaml: exclusion path 'tests/sprint/test_property_based.py' does not exist under /home/coder/workspaces/worktrees/IronClaude/issue-1170
     return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]
 
 -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
-73 passed, 1 warning in 7.24s
+75 passed, 1 warning in 5.93s
diff --git a/src/superclaude/cli/coordinator.py b/src/superclaude/cli/coordinator.py
index a504aa03a..03231d966 100644
--- a/src/superclaude/cli/coordinator.py
+++ b/src/superclaude/cli/coordinator.py
@@ -74,23 +74,26 @@ def _word(plan: str, review: str, plan_sha256: str | None) -> str:
         return "plan-hash-invalid"
     recorded = plan_sha256.lower()
 
-    own_tree = _top(Path.cwd())
+    try:
+        own_tree = _top(Path.cwd())
+    except OSError:  # the current folder was deleted
+        own_tree = None
     if own_tree is None or own_tree == plan_tree:
         return "review-not-own-run"
     # Components, never a string prefix: /a/tree-2 is not inside /a/tree.
     try:
         result = Path(review).resolve()
+        if result.is_relative_to(plan_tree):
+            return "review-in-plan-worktree"
+        if not result.exists():
+            return "review-missing"
     except _PATH_ERRORS:
         return "review-unreadable"
-    if result.is_relative_to(plan_tree):
-        return "review-in-plan-worktree"
-    if not result.exists():
-        return "review-missing"
     if not result.is_relative_to(own_tree):
         return "review-not-own-run"
     try:
         data = yaml.safe_load(result.read_text(encoding="utf-8"))
-    except (OSError, ValueError, yaml.YAMLError):
+    except (*_PATH_ERRORS, yaml.YAMLError):  # RecursionError is a RuntimeError
         return "review-unreadable"
     if not isinstance(data, dict):
         return "review-unreadable"
diff --git a/tests/cli/test_coordinator_plan_check.py b/tests/cli/test_coordinator_plan_check.py
index 4ece720ea..baed94a38 100644
--- a/tests/cli/test_coordinator_plan_check.py
+++ b/tests/cli/test_coordinator_plan_check.py
@@ -7,6 +7,7 @@ checkout and `worker` for the worker's worktree that holds the plan.
 from __future__ import annotations
 
 import hashlib
+import os
 import subprocess
 from pathlib import Path
 
@@ -114,6 +115,29 @@ def test_result_naming_a_path_with_a_nul_character_gives_a_word(
     assert check(monkeypatch, coord, plan, result) == ("review-not-own-run", 1)
 
 
+@pytest.mark.skipif(os.geteuid() == 0, reason="root may look into any folder")
+def test_result_in_a_folder_that_may_not_be_read_gives_a_word(trees, monkeypatch):
+    coord, _, plan = trees
+    result = write_result(coord / "review")
+    result.parent.chmod(0)
+    try:
+        assert check(monkeypatch, coord, plan, result) == ("review-unreadable", 1)
+    finally:
+        result.parent.chmod(0o700)
+
+
+def test_run_from_a_deleted_folder_gives_a_word(trees, monkeypatch, tmp_path):
+    coord, _, plan = trees
+    result = write_result(coord / "review")
+    gone = tmp_path / "gone"
+    gone.mkdir()
+    monkeypatch.chdir(gone)
+    gone.rmdir()
+    args = ["coordinator", "plan-check", "--plan", str(plan), "--review", str(result)]
+    done = CliRunner().invoke(main, [*args, "--plan-sha256", sha(plan)])
+    assert (done.output, done.exit_code) == ("review-not-own-run\n", 1)
+
+
 def test_run_from_the_worker_worktree_is_refused(trees, monkeypatch):
     coord, worker, plan = trees
     result = write_result(coord / "review")

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/coordinator.py:52 anchor="It prints exactly one closed word and exits 0 only for `pass`; every other word exits 1." chk=n,n,n,y family=uncaught-path-error fix=catch ValueError (and OSError) around the `.resolve()` call in `_beside` and return False, so the command prints `review-not-own-run` first=A1 origin=new: A result file whose `report_path` or `audit_log_path` holds a NUL character (valid in a double-quoted YAML string) makes `_beside` raise `ValueError: embedded null byte`, which nothing catches, so the command prints a traceback instead of one closed word. I confirmed the raise by calling `_beside('a\0b', Path('/tmp'))` on Python 3.11.15. I did not confirm it end to end, because the launch-level guard blocked `git init` in a scratch folder; the exit code is nonzero and the traceback carries no text of the result file as read from the code. It fails closed, so no build is permitted by it.
F2.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/coordinator.py:87 anchor="It prints exactly one closed word and exits 0 only for `pass`; every other word exits 1." chk=n,n,n,y family=uncaught-path-error fix=wrap `result.exists()` in `try/except OSError` and return `review-unreadable` (or test `result.is_relative_to(own_tree)` before the existence test, which answers `review-not-own-run` without touching the file system); the same family also covers `Path.cwd()` at line 77, which raises `FileNotFoundError` when the current directory was deleted, so catch `OSError` there and return `review-not-own-run` first=A1 origin=late: On Python 3.11.15 (the interpreter `uv run` uses here) `Path.exists()` re-raises `PermissionError`, so a `--review` path under a folder the user may not look into gives a traceback instead of one closed word. Confirmed end to end from this checkout: `uv run superclaude coordinator plan-check --plan /home/coder/workspaces/IronClaude/README.md --review /root/return-contract.yaml --plan-sha256 <64 zeros>` printed `PermissionError: [Errno 13] Permission denied: '/root/return-contract.yaml'` and exited 1. The fix of F1.1 guarded lines 55, 66 and 82 but not this call, and no test covers it. It fails closed (nonzero exit, no text of either file printed), so no build is permitted by it. The `Path.cwd()` case is read from the code only, not run.
Saved-probe re-check hit locations (may be empty): family uncaught-path-error (hit locations of the two saved searches, not evidence): src/superclaude/cli/coordinator.py lines 36, 47, 55, 66, 67, 78, 85, 86, 88, 92, 95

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
