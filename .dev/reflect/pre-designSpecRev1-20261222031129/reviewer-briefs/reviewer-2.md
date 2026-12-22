# Reviewer brief: UC-1 pre-execution audit of a regenerated plan

You are an independent reviewer. Audit the plan below against the spec below. This is the SECOND plan for this spec: the first plan was reviewed and failed (4 blocking, 7 Medium, 8 Note findings, report at /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/REPORT.md, rows D-1 to D-19). The spec now ends with a "Revision 1" section (spec:186-213) saying what the regenerated plan must do differently.
Your job: (1) for each of the 4 blocking and 7 Medium findings of the first review (spec:192-205 restates them as B1-B4 and M5-M11), decide whether the new plan resolves it, with plan line evidence; (2) find NEW defects of the new plan: acceptance checks that cannot run or cannot pass at the point where their task ends, requirements or verification rows of the spec that no task delivers or checks, contradictions inside the plan, wrong line numbers or file names, dependency lines that disagree with what a task needs, commands that would not work as written. Find defects, not confirmations; a result of zero findings is valid only if you state what you checked.
You are read-only: Read, Grep and Glob only; run nothing. Citation shorthand: plan:N is line N of /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md; spec:N is line N of /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/source.md. Other repository files are under /home/coder/workspaces/worktrees/IronClaude/issue-618. Every claim needs a plan:N or spec:N (or file:line) citation you actually read.
Grading (the grade is the first word(s) of the "What diverged" cell): "Blocking (Decision)" when correcting the text would change a named decision, recommendation, required behaviour, outcome, acceptance check or quoted number that the plan rests on, or a check that cannot run or pass at its scheduled point; "Blocking (Missing)" when a required deliverable, section, behaviour or step named by the spec or acceptance criteria is absent in substance; "Blocking (Safety)" when following the text would lose or expose data or a secret, break a safety boundary or act outside the declared scope; "Medium:" a real weakness that nothing named rests on; "Note:" a defect of form only (wording, a wrong label or line number on a true statement). Category column is Drift for every row. Severity column: HIGH, MEDIUM or LOW (information only).
Return format: a Markdown report headed "# Reflect Reviewer - Deviation Findings" with a header block (persona, grounding root, diff scope "Pre-execution audit of the regenerated plan against its source spec; no implementation diff supplied", timestamp, total deviations), then "## Deviations" as a table with columns "| # | Category | Location | What diverged | Evidence (file:line) | Severity |", then "## Adherence summary" (spec units audited; for each of the 11 earlier blocking/Medium findings: resolved, partly resolved or open, one line each), then "## Notes". Tag any claim without a citation with [INFERRED]. Do not write any file; the orchestrator saves your reply.

Persona for this brief: qa (coverage and acceptance lens). Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Own the verification table of spec section 9 (spec:138-155): for each row, say which plan bullet checks it, and whether that bullet can pass where it sits.

## T1 card excerpt

## Coverage

- Parsed requirement ids: 8 (6 matched a task through `Covers:` lines; REQ-1 and REQ-13 are reference tokens at spec:3).
- Inferred rows: 101 (82 matched by containment). `coverage_pct` 0.75, `coverage_pct_union` 0.8073, `S_dev_density` 0.1927, `coverage_degraded: parsed-sparse`. The unmatched union rows are listed in `artifacts/coverage-summary.yaml`.
- Revision 1 requirements and the plan lines that carry them (checked against the plan): B1 (spec:192) to plan:122-124 (Task 5) and plan:220 (Task 11); B2 (spec:193) to plan:83 (Task 3); B3 (spec:194) to plan:223 (Task 11); B4 (spec:195) to plan:173 (Task 8, exact quoted command) and plan:221 (Task 11, both forms); M5 (spec:199) to plan:59; M6 (spec:200) to plan:62-64; M7 (spec:201) to plan:144 and plan:174; M8 to M11 (spec:202-205) to the decision-record task, body plan:229 and open-items check plan:235; the notes at spec:209-213 to plan:218, plan:148, plan:219, plan:212.

## Risk surface

- Order: every check was read against the position of its task; none needs a later task's result as far as the card could see, but the claim holds only if tasks run in number order (F2 shows one dependency line is incomplete).
- Network: the checks at plan:60-61 and plan:221 need the package index to be reachable.
- Safety: no task reads or writes a secret; no task edits the Coder repository; `.claude/` is never staged (plan:19 and plan:28).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T03:08:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-618 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-618

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md:1-238

```markdown
1	---
2	schema: workflow-plan/1.2
3	source: ./source.md
4	strategy: systematic
5	depth: standard
6	slug: TASK-WF-designSpecRev1-20261222-030727
7	version: "1"
8	priority: Medium
9	created_date: "2026-12-22"
10	---
11	
12	# Implementation plan: one ruff version source for IronClaude
13	
14	Source: ./source.md
15	Goal: IronClaude names its ruff version in exactly one tracked file, `.ruff-version`, and runs ruff only through one launcher script, `scripts/ruff.sh`, so local runs, pre-commit, CI, the ruff tests and the `/sc:pr-submit` format gate use the same version; the Markdown files that the newer ruff flags (and one Python file) are reformatted at that version with Markdown kept in the formatter's scope.
16	
17	## Constraints
18	
19	- Edit installed skill and template text under `src/superclaude/` only, then run `make sync-dev`; the copies under `.claude/` are generated, ignored by git, and must never be staged.
20	- Do not add an `exclude` for Markdown or for any other new path to `[tool.ruff.format]` in `pyproject.toml`; leave the `[tool.ruff]`, `[tool.ruff.format]` and `[tool.ruff.lint]` tables (lines 175 to 220) unchanged.
21	- Do not edit the private Coder repository; the matching Coder change is only described in the decision record of the last task.
22	- Do not add a guard test file for the version source, and do not add an environment variable or any second place that names a ruff version.
23	- The `/sc:pr-submit` skill text must not name `scripts/ruff.sh`: the skill is installed into other projects that have neither the script nor the version file.
24	- The ruff version is `0.17.7`, the version the Coder workspace has today (`ruff --version` prints `ruff 0.17.7`); every reformat in this plan is produced by that version through the launcher.
25	- Dated records that quote 0.15.20 (`docs/designs/issue-watcher.md` lines 97 and 841, `docs/testing/v6.0.0/post-release-report.md` line 141) and `scripts/dependency_baseline.txt` stay unchanged.
26	- `uv.lock` is not tracked (it is ignored by `.gitignore`), so it has no edit.
27	- Every acceptance check below must be able to pass at the point where its own task ends: a check that needs the result of a later task is placed in that later task. The full-suite run and the format-gate runs are therefore in the last file-changing task.
28	- No task stages or commits anything. The step that publishes the work stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never a path under `.claude/`.
29	
30	## Phase 1: Version file and launcher
31	
32	## Task 1: Add the version file `.ruff-version`
33	
34	Create `.ruff-version` at the repository root. Its content is exactly one line, `0.17.7`, followed by a newline, and nothing else (no comment, no `v` prefix, no second line, no carriage return). It is the only tracked place that will name a ruff version once the later tasks are done.
35	
36	Covers: REQ-618001
37	
38	Acceptance criteria:
39	- `.ruff-version` exists at the repository root; `wc -l < .ruff-version` prints `1` and `grep -xE '[0-9]+\.[0-9]+\.[0-9]+' .ruff-version` prints `0.17.7`.
40	- The file ends in a plain line feed: `grep -c "$(printf '\r')" .ruff-version` prints `0`.
41	- `git check-ignore .ruff-version` prints nothing and exits 1, so the file can be tracked.
42	
43	## Task 2: Add the launcher `scripts/ruff.sh`
44	
45	Depends on: Task 1
46	
47	Create `scripts/ruff.sh` (new file, bash) with file mode 755 on disk, so that `git add` records mode 100755; `scripts/precommit_block_claude_mirrors.sh` and `scripts/precommit_verify_bare_review_sync.sh` are tracked with mode 100755 and are the model for naming and mode. The launcher is the only way this repository runs ruff. Contract:
48	- First line `#!/usr/bin/env bash`, then `set -euo pipefail`.
49	- The repository root is the parent of the directory that holds the script, taken from the script's own real location (resolve `${BASH_SOURCE[0]}` through symlinks). The script never changes directory, so ruff's own config discovery still starts from the caller's directory.
50	- The version is read from `<root>/.ruff-version`. Trailing whitespace, a trailing carriage return and trailing newlines are stripped. The remaining text must match `^[0-9]+\.[0-9]+\.[0-9]+$` on a single line. A missing or unreadable file, an empty file, a multi-line file, a `v`-prefixed value, a two-part value or any other text makes the script print one line on stderr that names the file path and the first 40 characters of the offending value, and exit with code 2.
51	- If `uvx` is not on PATH the script prints one line on stderr that names uv as the requirement and exits 127.
52	- Otherwise the script runs `exec uvx "ruff@${version}" "$@"`. All arguments pass through unchanged; the launcher adds no ruff flag, and the exit code, stdout and stderr are ruff's. There is no environment-variable override of the version.
53	- Leave a comment of the form `shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one` next to the version check.
54	- The script writes nothing into the repository (ruff's own `.ruff_cache/` is ignored by `.gitignore` line 184).
55	
56	Covers: REQ-618001, REQ-618003
57	
58	Acceptance criteria:
59	- `test -x scripts/ruff.sh` succeeds, `stat -c %a scripts/ruff.sh` prints `755`, and after `git add scripts/ruff.sh` the command `git ls-files -s scripts/ruff.sh` prints a line that starts with `100755` (a `100644` entry would make every CI call of the launcher exit 126).
60	- `scripts/ruff.sh --version` prints `ruff 0.17.7` (the observed output of `uvx ruff@0.17.7 --version` in this workspace).
61	- In a temporary directory laid out as `<tmp>/scripts/ruff.sh` (a copy of the script) with `<tmp>/.ruff-version` holding each of `abc`, `v0.17.7`, `0.17`, an empty file and two lines `0.17.7` and `0.17.8`, running the copy with `--version` exits 2 and names the file on stderr; with the file holding `0.17.7`, `0.17.7` plus CRLF, and `0.17.7` plus a trailing space, it exits 0 and prints `ruff 0.17.7`; with no `.ruff-version` in `<tmp>` it exits 2.
62	- With `<tmp>/.ruff-version` holding 40 letters `a` followed by 20 letters `Z`, the copy exits 2 and its stderr line contains the 40 letters `a` and no letter `Z`.
63	- Through a symlink to the copy placed in a second temporary directory, run from a third directory as working directory, `--version` prints `ruff 0.17.7`, and `grep -nE '^[[:space:]]*(cd|pushd)[[:space:]]' scripts/ruff.sh` prints nothing, so the root comes from the script's real location and the working directory is never changed.
64	- Run with a PATH that holds no `uvx` (a temporary directory with symlinks only to the executables the script itself calls), the copy exits 127 and its stderr line contains `uv`.
65	- `scripts/ruff.sh format --check --no-cache src/superclaude/cli/review/decide/eval/_proc.py` exits 1 and the same command with `--force-exclude` added exits 0, which shows that arguments pass through unchanged and that the frozen-scorer exclude list of `pyproject.toml` lines 185 to 194 still applies when a caller passes `--force-exclude`.
66	- `uvx pre-commit run shellcheck --files scripts/ruff.sh` exits 0 (the repository's shellcheck hook at `--severity=warning`); if the hook repository cannot be fetched, `uvx shellcheck-py --severity=warning scripts/ruff.sh` exits 0.
67	- Start state: none, reads no runtime id at start: .ruff-version:1
68	
69	## Phase 2: Move every consumer to the launcher
70	
71	## Task 3: Run the CI lint and format steps through the launcher
72	
73	Depends on: Task 2
74	
75	In `.github/workflows/test.yml`, job `lint` ("Lint, Plugin, Sync and Dependency Checks"), change the run command of step "Run ruff linter" (line 102) from `ruff check src/ tests/` to `scripts/ruff.sh check src/ tests/`, and the run command of step "Check ruff formatting" (line 106) from `ruff format --check src/ tests/` to `scripts/ruff.sh format --check src/ tests/`. Keep both step names. Keep the install step `uv pip install -e ".[dev]"` (line 98) because later steps of the job need the dev extra; `astral-sh/setup-uv@v10.3.2` (line 91) already provides `uvx`. CI learns the ruff version from the checked-out `.ruff-version`, so it needs no credential for the private Coder repository.
76	
77	Covers: REQ-618003, REQ-618005
78	
79	Acceptance criteria:
80	- `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` prints nothing, and `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2`.
81	- The step names "Run ruff linter" and "Check ruff formatting" are unchanged, and the steps that follow in the `lint` job (plugin load, fixtures, `make verify-deps`, `make sync-dev`, `make verify-sync`, `make lint-architecture`, `pytest tests/cli/test_verify_sync_hooks.py`) are unchanged.
82	- The workflow file stays valid YAML: `uv run python -c "import yaml,sys; yaml.safe_load(open('.github/workflows/test.yml'))"` exits 0.
83	- `scripts/ruff.sh --version` prints the same text as `ruff --version` in this Coder workspace (`ruff 0.17.7`), so the command the two CI steps now run is the version a current Coder workspace has.
84	
85	## Task 4: Run `make lint` and `make format` through the launcher
86	
87	Depends on: Task 2
88	
89	In `Makefile`, add the line `RUFF := scripts/ruff.sh` directly after `SHELL := /bin/bash` (line 2). Change line 50 (target `lint`, which depends on `lint-architecture` at line 48) from `uv run ruff check .` to `$(RUFF) check .`, and line 55 (target `format`) from `uv run ruff format .` to `$(RUFF) format .`. The scope stays the whole repository. Keep the recipe indentation as tabs. The help text at lines 578 and 579 stays.
90	
91	Covers: REQ-618005
92	
93	Acceptance criteria:
94	- `make -n lint` and `make -n format` print the `scripts/ruff.sh check .` and `scripts/ruff.sh format .` command lines, and `grep -n 'uv run ruff' Makefile` prints nothing.
95	- `make lint` exits 0 in this checkout, where `.venv/bin/ruff` does not exist (ruff 0.17.7 reports "All checks passed!" on the whole repository today).
96	- The `.PHONY` line and every other target of the Makefile are unchanged.
97	
98	## Task 5: Replace the pre-commit ruff hook with a local hook that calls the launcher
99	
100	Depends on: Task 2
101	
102	In `.pre-commit-config.yaml`, replace lines 126 to 134 (the comment that says `rev` must equal the pyproject pin and names the missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repository entry, `rev: v0.15.20`, hook `ruff-format`, `files: '^(src|tests)/'`) with exactly this block, at the same indentation as its neighbours:
103	
104	```yaml
105	  # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named).
106	  - repo: local
107	    hooks:
108	      - id: ruff-format
109	        name: ruff format (.ruff-version)
110	        entry: scripts/ruff.sh
111	        args: [format, --force-exclude]
112	        language: script
113	        files: '^(src|tests)/.*\.(py|pyi|md)$'
114	```
115	
116	`pass_filenames` stays at its default so pre-commit appends the staged file names. `--force-exclude` is required: pre-commit passes file names explicitly, and without the flag ruff would reformat the six frozen eval scorers under `src/superclaude/cli/review/decide/eval/` that `pyproject.toml` lines 185 to 194 exclude. `language: script` matches the two existing local hooks (lines 144 and 145, 159 and 160) and needs the launcher to be executable. The hook pattern also matches Markdown, so this task runs the hook only on files that are formatted already; the run over every file belongs to the reformat task (Task 11).
117	
118	Covers: REQ-618002
119	
120	Acceptance criteria:
121	- `grep -nE 'ruff-pre-commit|quick-check|v0\.15' .pre-commit-config.yaml` prints nothing, and the file still parses: `uv run python -c "import yaml; yaml.safe_load(open('.pre-commit-config.yaml'))"` exits 0.
122	- `uvx pre-commit validate-config .pre-commit-config.yaml` exits 0 (`pre-commit` itself is not installed in this workspace, hence `uvx`).
123	- `uvx pre-commit run ruff-format --files tests/cli/eval/test_ban_import_rule.py` exits 0 and `git status --porcelain tests/cli/eval/test_ban_import_rule.py` prints nothing, so the hook runs the launcher and leaves a formatted file alone.
124	- `uvx pre-commit run ruff-format --files src/superclaude/cli/review/decide/eval/_proc.py` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so a frozen scorer passed by name is not touched.
125	- The other hooks of the file (shellcheck at lines 119 to 124, `block-claude-generated-mirrors`, `verify-bare-review-mirror-matches-src`) are unchanged.
126	- Start state: none, reads no runtime id at start: .pre-commit-config.yaml:126-134
127	
128	## Task 6: Make the two ruff-running test files call the launcher
129	
130	Depends on: Task 2
131	
132	Both files run ruff to check that the TID251 import ban for `anthropic` still fires. Once ruff leaves the dev extra, `sys.executable -m ruff` has no module (this checkout's venv prints `No module named ruff` today) and `uv run ruff` would fall back to whatever ruff is on PATH.
133	
134	In `tests/cli/eval/test_ban_import_rule.py`, change the command list in `_run_ruff` (def at line 39, `subprocess.run` at lines 49 to 55) from `["uv", "run", "ruff", "check", "--no-cache", str(target)]` to `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)]` (`REPO_ROOT` is defined at line 34), and update the text that names `uv run ruff` at lines 5, 8, 14, 19, 40 and 80 so it names the launcher instead. The helper keeps its signature `(target: Path)` and its return type; its three callers `test_clean_tree_passes_ruff_check` (line 79), `test_synthetic_import_anthropic_is_flagged_by_ruff` (line 99) and `test_ban_message_references_fr_g1` (line 137) stay unchanged.
135	
136	In `tests/cli/eval/test_claude_process_adapter.py`, in `test_ruff_flags_synthetic_anthropic_import_under_cli_eval` (line 417) replace the first three list items `sys.executable, "-m", "ruff"` of the command at lines 435 to 448 with `str(REPO_ROOT / "scripts" / "ruff.sh")`, and do the same in `test_ruff_passes_on_real_adapter_module` (line 463, command at lines 466 to 475); `REPO_ROOT` is defined at line 59. Update the wording at lines 9 and 420 that names `uv run ruff` or `ruff check`. Remove the `sys` import only if nothing else in the file uses it.
137	
138	Covers: REQ-618002
139	
140	Acceptance criteria:
141	- `grep -nE '"-m"|sys\.executable, *"-m"' tests/cli/eval/test_claude_process_adapter.py` finds no ruff command, and `grep -n '"uv", "run", "ruff"' tests/cli/eval/test_ban_import_rule.py` prints nothing.
142	- `uv run pytest tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py -v` passes in this checkout, whose venv has no ruff; the two files now need `uvx` on PATH (`command -v uvx` prints `/usr/local/bin/uvx` here) and a cached or downloadable ruff 0.17.7.
143	- The synthetic `import anthropic` probes are still flagged with TID251 and the real adapter module `src/superclaude/cli/eval/claude_process.py` still passes the ban rule, so the import ban is still enforced.
144	- `scripts/ruff.sh format --check tests/cli/eval/test_ban_import_rule.py tests/cli/eval/test_claude_process_adapter.py` exits 0, so these two edited Python files are already formatted and the reformat task inherits no failure from them.
145	
146	## Task 7: Remove the ruff pin from the `dev` extra
147	
148	Depends on: Task 5, Task 6
149	
150	In `pyproject.toml`, delete lines 50 to 54 of `[project.optional-dependencies]` `dev`: the four comment lines that begin `# Pinned exactly: ruff format output is version-sensitive...` and the entry `"ruff==0.15.20",`. Add no replacement entry: an unpinned `ruff` entry would put a floating ruff in `.venv/bin`, which `uv run ruff` would pick before any pinned one. The neighbouring entries `"scipy>=1.10.0",  # For A/B testing` (line 49) and `"mypy>=1.0",` (line 55) stay. The ruff tables at lines 175 to 220 stay unchanged. `uv.lock` is not tracked, so there is nothing to refresh.
151	
152	Covers: REQ-618001, REQ-618002
153	
154	Acceptance criteria:
155	- `grep -nE 'ruff==|ruff>=|"ruff"' pyproject.toml` prints nothing, `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile` prints nothing, and the dev extra still lists `pytest-cov`, `pytest-benchmark`, `scipy` and `mypy`.
156	- `uv run python -c "import tomllib; tomllib.load(open('pyproject.toml','rb'))"` exits 0.
157	- `[tool.ruff.format] exclude` (the six frozen scorers, lines 185 to 194) is byte-identical to before.
158	- `uv run pytest tests/cli/eval/ -v` passes with no ruff installed in the venv.
159	
160	## Phase 3: Format-gate wording
161	
162	## Task 8: Update the VG-4 wording in the pr-submit skill and the `run_validation_gates` docstring
163	
164	Depends on: Task 1
165	
166	In `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, rewrite line 356 (item "VG-4", currently `uv run ruff format --check src/ tests/` as a separate gate) so it says: run `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has a `.ruff-version` file, otherwise `uv run ruff format --check src/ tests/`. Keep the sentence that VG-4 is a separate gate and that a green VG-3 does not imply a green VG-4; never collapse the two. Name no repository script (the skill is installed into other projects). This file is also one of the files that the reformat task formats, so apply this edit before that task.
167	
168	In `src/superclaude/pr_submit/fsm.py`, change the docstring of `run_validation_gates` (def at line 542; the sentence at line 551 lists `uv run ruff format --check` among the gate commands) so it names the same pair of forms. Text only: `VALIDATION_GATES` (line 533), `MANDATORY_GATES` (line 539), the function signature and its body stay unchanged. The function's dependents `conflict_validation_status` in `src/superclaude/pr_submit/conflicts.py` (line 1215) and the tests in `tests/pr_submit/test_validation_gate.py` keep working unchanged.
169	
170	Covers: REQ-618005
171	
172	Acceptance criteria:
173	- Line 356 of the skill names both forms and does not contain `scripts/ruff.sh`: `grep -nF 'uvx "ruff@$(cat .ruff-version)" format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` and `grep -nF 'uv run ruff format --check src/ tests/' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` both hit line 356, and `grep -n 'scripts/ruff.sh' src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` prints nothing.
174	- `grep -n 'ruff-version' src/superclaude/pr_submit/fsm.py` hits the docstring, `uv run pytest tests/pr_submit/test_validation_gate.py tests/skills/test_worker_contract.py -v` passes, and `scripts/ruff.sh format --check src/superclaude/pr_submit/fsm.py` exits 0.
175	- The sentence that VG-4 is a separate gate, and that a green VG-3 does not imply a green VG-4, is still on line 356 or the lines next to it.
176	- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356
177	
178	## Phase 4: Documentation
179	
180	## Task 9: Document the version source in `CONTRIBUTING.md`
181	
182	Depends on: Task 2
183	
184	In `CONTRIBUTING.md`, section "Pre-PR local checks" (lines 34 to 48): change "run these three commands" to four; replace `uv run ruff check src/ tests/` in the code block (line 39) with `scripts/ruff.sh check src/ tests/` and add the line `scripts/ruff.sh format --check src/ tests/` after it; update the first bullet (line 46) to name the launcher and add a bullet that explains the format check. Add these four statements in plain sentences: the ruff version lives only in `.ruff-version`; CI and pre-commit read the same file through `scripts/ruff.sh`; outside the Coder workspace a contributor needs only `uv` and `bash` and gets the same ruff version as CI (the first run downloads that version once into the uv cache, and later runs use the cache); when the Coder ruff version is bumped, IronClaude changes first (one pull request that changes `.ruff-version` and reformats with that version), and Coder follows. Add one sentence that the literal command `uv run ruff format --check src/ tests/` equals the gate only while the ruff on PATH equals `.ruff-version`, and that a bare `ruff` or `uv run ruff` is not a supported gate.
185	
186	Covers: REQ-618003, REQ-618005, REQ-618006
187	
188	Acceptance criteria:
189	- `grep -n 'ruff-version' CONTRIBUTING.md` hits the new sentences, `grep -n 'scripts/ruff.sh format --check src/ tests/' CONTRIBUTING.md` hits the code block, and `grep -n 'uv run ruff format --check' CONTRIBUTING.md` hits the sentence about the literal command.
190	- The text states what a contributor outside Coder gets (only `uv` and `bash`, same version as CI, first-use download) and which repository changes first on a bump (IronClaude first).
191	- The rest of the file (the PR-target section from line 50 and everything after it) is unchanged.
192	
193	## Task 10: Update the CI and developer-guide docs that name the ruff commands
194	
195	Depends on: Task 2
196	
197	In `.github/workflows/README.md`, line 20 (job `lint`, "`ruff check` and `ruff format --check`") also names `.ruff-version` as the one place the version is set and `scripts/ruff.sh` as the launcher CI uses; in the "Local Testing" block change line 55 to `scripts/ruff.sh check src/ tests/`, line 58 to `scripts/ruff.sh format --check src/ tests/`, and line 61 to `scripts/ruff.sh format src/ tests/`. In `docs/developer-guide/test-suite-and-ci.md`, line 55 (the table row for the `lint` job that lists `ruff check src/ tests/` and `ruff format --check`) names the launcher commands `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh format --check src/ tests/`; the rest of the row stays.
198	
199	Covers: REQ-618003
200	
201	Acceptance criteria:
202	- `git grep -n 'uv run ruff' -- .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` prints nothing, and `grep -n 'scripts/ruff.sh' .github/workflows/README.md docs/developer-guide/test-suite-and-ci.md` hits lines 55, 58 and 61 of the README and line 55 of the guide.
203	- `grep -n 'ruff-version' .github/workflows/README.md` hits at least one line.
204	- No other line of either file changes.
205	
206	## Phase 5: Reformat, verify and record
207	
208	## Task 11: Reformat the seven files with ruff 0.17.7, sync the mirrors and run the full checks
209	
210	Depends on: Task 3, Task 4, Task 5, Task 6, Task 7, Task 8, Task 9, Task 10
211	
212	Run `scripts/ruff.sh format --force-exclude` on exactly these seven paths, as the last text-changing step so that the final bytes are formatted: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py` (layout only). Markdown stays in the formatter's scope. Then run `make sync-dev` to copy `src/` to the ignored mirrors. Baseline measured today at 0.17.7: the format check flags 6 files under `src/ tests/` and 7 under `.`; ruff 0.17.7 formats only the Python code blocks inside the Markdown files (quote style, wrapped long calls) and changes one template text: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md` line 142 and `src/superclaude/templates/documents/release-spec-template.md` line 140. Of the twelve files the issue names, six no longer exist, so only the six present Markdown files and the one Python file are formatted. This task stages nothing. After the format pass, run the full checks of the criteria below: they are the proof for the whole plan, so they run here, once, on the final bytes.
213	
214	Covers: REQ-618004, REQ-618005
215	
216	Acceptance criteria:
217	- `scripts/ruff.sh format --check src/ tests/` exits 0 and `scripts/ruff.sh format --check .` exits 0 (the first flagged 6 files and the second 7 before this task); `scripts/ruff.sh check src/ tests/` and `scripts/ruff.sh check .` both report "All checks passed!".
218	- The changes this task made (the difference from the task-start snapshot that the executor records) touch only the seven listed paths; `grep -c '{{SC_PLACEHOLDER:' src/superclaude/examples/release-spec-template.md src/superclaude/templates/documents/release-spec-template.md` prints the same count per file as before the task, and no Python file under `src/`, `tests/` or `scripts/` parses `SC_PLACEHOLDER` (`grep -rn SC_PLACEHOLDER --include=*.py src tests scripts` prints nothing).
219	- `repro/boundary_fork_repro.py` changes layout only: `uv run python -c "import ast,subprocess,sys; old=subprocess.check_output(['git','show','HEAD:repro/boundary_fork_repro.py'],text=True); new=open('repro/boundary_fork_repro.py').read(); sys.exit(ast.dump(ast.parse(old)) != ast.dump(ast.parse(new)))"` exits 0, which means the syntax tree is identical to the one at `HEAD`.
220	- `uvx pre-commit run ruff-format --all-files` exits 0 and `git status --porcelain src/superclaude/cli/review/decide/eval/` prints nothing, so the hook agrees with the format pass and the frozen scorers were not touched.
221	- The two forms of the VG-4 gate, taken exactly as written on line 356 of `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, both pass and their two exit codes are written to `./artifacts/t11-vg4-forms.log`: first `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` at the repository root exits 0; second, in a temporary project that has no `.ruff-version`, a `pyproject.toml` with `[project]` (name `vg4-probe`, version `0`, dependencies `ruff==0.17.7`) and `[tool.uv] package = false`, and formatted files `src/a.py` and `tests/b.py`, `uv run ruff format --check src/ tests/` exits 0.
222	- `make sync-dev` then `make verify-sync` exit 0, `git status --porcelain` shows no path under `.claude/` as staged, and `uv run pytest tests/unit/test_cli_install.py -v` passes (it lists the release-spec template by name).
223	- `make test` is run once, alone, in the background, and only its summary and failure lines are kept (no whole verbose log); it passes, or every remaining failure is shown to fail identically on a clean copy of `origin/integration` and is named with that proof, which is also how the decision record names it.
224	
225	## Task 12: Write the decision record and the Coder-change description
226	
227	Depends on: Task 11
228	
229	Write `./artifacts/decision-record.md` in this package. It is the text the pull request body, the coordinator's issue comment and the final result file point to. Sections: the chosen option and why (one tracked `.ruff-version`, read through one launcher; "ruff on PATH with no pin" rejected because CI has no Coder image; a `ruff==` pin in `pyproject.toml` rejected because pre-commit and the Coder image build cannot read an optional-dependency list); the pin sites and what happened to each (`pyproject.toml` dev extra removed, `.pre-commit-config.yaml` replaced, `uv.lock` untracked so no edit, the "must equal" comments deleted); how CI learns the version and what a contributor outside Coder gets; the twelve flagged Markdown files (six present and reformatted at 0.17.7 together with `repro/boundary_fork_repro.py`, six no longer exist); the release order on a Coder ruff bump (IronClaude first: one pull request changes `.ruff-version` and reformats at that version, it merges to `integration` and reaches `master`; Coder second); the three disagreement windows (gates none; bare `ruff` on a workspace PATH until the image is rebuilt; a feature branch cut before a bump, aligned by the mandatory pre-PR rebase); and the matching change in the private Coder repository, described and not made (its image build installs the version in IronClaude's `.ruff-version` as the ruff on PATH and fails if `ruff --version` differs; its Renovate stops bumping ruff; open: how Coder fetches the file and whether a read token is needed, and whether the image pre-warms the uv cache). Under the heading "Open items" the record holds these named items: the owner's confirmation of the direction of the version flow (if "Coder-derived" means Coder writes `.ruff-version` into IronClaude, only the release order flips); first use of a version needs PyPI; the two ruff tests (`tests/cli/eval/test_ban_import_rule.py`, `tests/cli/eval/test_claude_process_adapter.py`) now need `uvx` and a cached or downloadable ruff 0.17.7; `scripts/ruff.sh` needs bash, and a CRLF `.ruff-version` is accepted by the launcher but not by the skill text `$(cat .ruff-version)` (known limit: the file is written with LF and Windows hosts are unsupported); the criterion text for the literal `uv run ruff format --check src/ tests/` command needs amending on the issue; and the publishing step's expected observations: both format checks are run again after the mandatory rebase onto `origin/integration` (a newly merged Markdown file can be flagged), and the `lint` job log on the pull request shows `scripts/ruff.sh` for both ruff steps at ruff 0.17.7.
230	
231	Covers: REQ-618001, REQ-618002, REQ-618003, REQ-618006
232	
233	Acceptance criteria:
234	- `./artifacts/decision-record.md` exists and has a heading for each of: chosen option and reason, pin sites, CI and outside-Coder contributor, flagged Markdown files, release order, matching Coder change, open items.
235	- The open items list names each of: the owner's confirmation of the direction of the version flow, the first-use download, the two tests' dependency on `uvx`, the CRLF known limit, the criterion text of the literal command, the re-run of both format checks after the rebase, and the expected `lint` job log on the pull request.
236	- The record states which repository changes first when the Coder ruff version is bumped (IronClaude first, Coder second) and that CI and the workspaces therefore never disagree on a gate.
237	- The record names the untracked `uv.lock`, the six missing files, and that the Coder repository was not edited.
238	- No file outside `./artifacts/` is created or changed by this task.
```

### .dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/source.md:1-213

```markdown
1	# Design Spec: one ruff version source for IronClaude (issue 618)
2	
3	Type: component spec. Input: `.dev/brainstorms/20261222-015649-ruff-one-version-source/merged-requirements.md` (REQ-1 to REQ-13, called M-REQ below), issue acceptance criteria REQ-618001 to REQ-618006 (`.dev/issues/618/criteria.md`).
4	Date: 2026-12-22. Worktree: `/home/coder/workspaces/worktrees/IronClaude/issue-618`, branch `ironbelly/issue-618`.
5	Grounding: index_state: fresh (checked_at 2026-12-22T02:17:07Z, worktree_root `/home/coder/workspaces/worktrees/IronClaude/issue-618`); codegraph_status and codegraph_node (file outlines of `tests/cli/eval/test_ban_import_rule.py` and `src/superclaude/pr_submit/fsm.py`) were used; configuration, Markdown and workflow files are not indexed, so Glob, Grep and Read carried them. Every `file:line` below was Read in this run.
6	
7	## In plain words
8	
9	Background: IronClaude pins ruff (the code formatter) three times at 0.15.20 while the Coder workspace has 0.17.7, and the two disagree on Markdown. This design makes one file, `.ruff-version`, the only place that names a version, and one small script, `scripts/ruff.sh`, the only way the repository runs ruff.
10	What each answer does: No answer is needed to start. One thing needs the owner's confirmation before merge: the direction of the version flow (IronClaude's file is the source and Coder follows it, not the other way round); section 11 says what flips if the owner wants the opposite.
11	Risks: first use of each version needs the network (`uvx` downloads ruff); the reformat changes one installed template placeholder (`{{SC_PLACEHOLDER:data_model_code}}` gains a space); the matching Coder change is described here and made elsewhere.
12	
13	## 1. Purpose and scope
14	
15	Make local runs, pre-commit, CI, the tests and the `/sc:pr-submit` format gate use the same ruff version, named in one place, with Markdown kept in the formatter's scope (owner, 2026-12-22, chat: "618 - reformat the six markdown files then and proceed without excluding markdown files"; coordinator decision: `repro/boundary_fork_repro.py` is reformatted too, layout only).
16	In scope: `.ruff-version`, `scripts/ruff.sh`, `pyproject.toml`, `.pre-commit-config.yaml`, `.github/workflows/test.yml`, `Makefile`, two test files, one docstring, the `/sc:pr-submit` skill text, four documentation files, and the reformat of seven files.
17	Out of scope: any edit to the private Coder repository (section 8 describes its change); lint-rule selection; widening CI beyond `src/ tests/`; `scripts/dependency_baseline.txt` (it allow-lists installed packages, so its `ruff` line at :60 is harmless).
18	
19	## 2. Component model
20	
21	| Id | Component | Kind | Owns |
22	|----|-----------|------|------|
23	| C1 | `.ruff-version` | new data file, repository root | the one ruff version |
24	| C2 | `scripts/ruff.sh` | new launcher, mode 100755 | reads C1, validates it, runs `uvx ruff@<version>` |
25	| C3 | pre-commit hook `ruff-format` | edit `.pre-commit-config.yaml:126-134` | format on staged `src/` and `tests/` files |
26	| C4 | CI `lint` job steps | edit `.github/workflows/test.yml:100-106` | lint and format check |
27	| C5 | Makefile `lint` and `format` | edit `Makefile:50,55` | whole-repo lint and format |
28	| C6 | tests that run ruff | edit two files | TID251 import-ban checks |
29	| C7 | `/sc:pr-submit` VG-4 text | edit `SKILL.md:356` and the docstring `fsm.py:551` | the format gate wording |
30	| C8 | documentation | four files | how contributors run ruff |
31	| C9 | reformat set | seven files | the one-time format pass at the new version |
32	
33	Dependency direction: C3, C4, C5, C6, C8 depend on C2; C2 depends on C1; C7 depends on C1 only (installed skill, no launcher). Nothing depends on the ruff on PATH or in the venv.
34	
35	## 3. Interface contracts
36	
37	### C1 `.ruff-version`
38	- One line, `<major>.<minor>.<patch>` (digits only) and a newline. Content today: `0.17.7`, the value `/usr/local/bin/ruff --version` prints in this workspace (observed 2026-12-22).
39	- No other file or environment variable names a ruff version (no `RUFF_VERSION` override: a second input would be a second source).
40	
41	### C2 `scripts/ruff.sh`
42	- Mode 100755 in git (`git ls-files -s scripts/ruff.sh` prints `100755`); `set -euo pipefail`; passes shellcheck at `--severity=warning` (the repository's hook, `.pre-commit-config.yaml` shellcheck entry).
43	- Root: the parent of the script's own directory, resolved from `${BASH_SOURCE[0]}`; the script never changes directory, so ruff's config discovery still starts from the caller's directory. Because the root comes from the script's location, a copy of the script plus a `.ruff-version` in any directory works (used by the negative tests in section 9).
44	- Version: read C1, strip trailing whitespace and CR; reject anything that is not `^[0-9]+\.[0-9]+\.[0-9]+$`, an empty file, or a missing file, with exit code 2 and a stderr message that names the path and the offending value (first 40 characters). `shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one.`
45	- Run: `exec uvx "ruff@${version}" "$@"`. All arguments pass through unchanged; the launcher adds no flag, and exit code, stdout and stderr are ruff's. If `uvx` is not on PATH it exits 127 with a message that names uv as the requirement.
46	- Writes nothing to the repository (ruff's own `.ruff_cache/` is git-ignored, `.gitignore:184`).
47	
48	### C3 pre-commit hook
49	Replaces `.pre-commit-config.yaml:126-134` (stale comment that names a missing `quick-check.yml`, the `astral-sh/ruff-pre-commit` repo, `rev: v0.15.20`). New block, same indentation as its neighbours:
50	
51	```yaml
52	  # ruff version comes from .ruff-version via scripts/ruff.sh (the only place a version is named).
53	  - repo: local
54	    hooks:
55	      - id: ruff-format
56	        name: ruff format (.ruff-version)
57	        entry: scripts/ruff.sh
58	        args: [format, --force-exclude]
59	        language: script
60	        files: '^(src|tests)/.*\.(py|pyi|md)$'
61	```
62	
63	`pass_filenames` stays at its default (true): pre-commit appends the staged file names. `--force-exclude` is required: measured today, `uvx ruff@0.17.7 format --check src/superclaude/cli/review/decide/eval/_proc.py` exits 1 (it would reformat a frozen scorer), and with `--force-exclude` it exits 0.
64	
65	### C4 CI steps (`test.yml:100-106`)
66	`ruff check src/ tests/` becomes `scripts/ruff.sh check src/ tests/`; `ruff format --check src/ tests/` becomes `scripts/ruff.sh format --check src/ tests/`. Step names stay. The install step (`uv pip install -e ".[dev]"`, :98) stays, because other steps in the job need the dev extra. `astral-sh/setup-uv@v10.3.2` (:91) already provides `uvx`.
67	
68	### C5 Makefile
69	Add `RUFF := scripts/ruff.sh` after `SHELL := /bin/bash` (line 2). `Makefile:50` becomes `$(RUFF) check .`; `Makefile:55` becomes `$(RUFF) format .`. Scope stays the whole repository; `make lint` still depends on `lint-architecture` (:48).
70	
71	### C6 tests
72	- `tests/cli/eval/test_ban_import_rule.py:49-55`, in `_run_ruff` (:39): the command list becomes `[str(REPO_ROOT / "scripts" / "ruff.sh"), "check", "--no-cache", str(target)]`; update the docstring lines naming `uv run ruff` (:5, :8, :14, :19, :40, :80).
73	- `tests/cli/eval/test_claude_process_adapter.py:435-448` and `:466-475`: replace `sys.executable, "-m", "ruff"` with the same launcher path (both files define `REPO_ROOT`); update the wording at :9 and :420.
74	- Why: ruff leaves the dev extra, so `sys.executable -m ruff` has no module (observed today: this checkout's venv prints `No module named ruff`) and `uv run ruff` falls back to whatever is on PATH.
75	
76	### C7 skill text and docstring
77	- `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md:356` (VG-4) becomes: run `uvx "ruff@$(cat .ruff-version)" format --check src/ tests/` when the repository root has `.ruff-version`, otherwise `uv run ruff format --check src/ tests/`; keep the sentence that a green VG-3 does not imply a green VG-4. The skill installs into other projects, so it names no repository script and keeps the fallback.
78	- `src/superclaude/pr_submit/fsm.py:551`, docstring of `run_validation_gates` (:542): replace `uv run ruff format --check` with the same pair of forms. Text only, no behaviour; `VALIDATION_GATES` (:533) and `MANDATORY_GATES` (:539) are untouched. No test pins either text (searched `tests/` for `ruff format --check`: only docstrings in the two eval test files matched).
79	
80	### C8 documentation
81	- `CONTRIBUTING.md:34-48`: "run these three commands" becomes four; the block gains `scripts/ruff.sh format --check src/ tests/`; the bullet list gains its explanation; add four sentences (version lives in `.ruff-version`; CI reads it through the same launcher; outside Coder you need only `uv` and `bash`; on a bump IronClaude changes first) and the REQ-618005 sentence of section 7.
82	- `.github/workflows/README.md:20` names `.ruff-version`; lines 55, 58, 61 use `scripts/ruff.sh`.
83	- `docs/developer-guide/test-suite-and-ci.md:55` names the launcher commands.
84	- Not edited: `docs/designs/issue-watcher.md:97,841` and `docs/testing/v6.0.0/post-release-report.md:141` (dated records that quote 0.15.20).
85	
86	## 4. Design decisions
87	
88	| Id | Decision | Alternatives rejected | Why |
89	|----|----------|-----------------------|-----|
90	| DD-1 | A tracked `.ruff-version` is the source | ruff on PATH with no pin; a `ruff==` pin in pyproject | CI has no Coder image; pre-commit and CI cannot read a pyproject list; a plain file needs no credential for the private Coder repository |
91	| DD-2 | One launcher, `scripts/ruff.sh`, for every repository consumer | ten inline copies of `uvx "ruff@$(cat .ruff-version)"` | one place to validate the file and one place to change the mechanism; debate points C-001 (65%) |
92	| DD-3 | Hook uses `language: script` with `args` | `language: system` with `bash -c` (base variant) | matches the two existing local hooks (`.pre-commit-config.yaml:144-145` and `:159-160`), needs no shell quoting; requires mode 100755 on C2 |
93	| DD-4 | Ruff leaves the `dev` extra; the two tests call C2 | keep an unpinned `ruff` in the extra | an unpinned entry puts a floating ruff in `.venv/bin`, which is what `uv run ruff format --check` (the command REQ-618005 names) would run |
94	| DD-5 | The skill's VG-4 text does not call C2, and keeps a fallback | `scripts/ruff.sh format --check src/ tests/` in the skill | the skill runs in other projects that have neither the script nor the file |
95	| DD-6 | No guard test file | `tests/test_ruff_version_source.py` | not asked by the issue; the grep checks in section 9 keep the single source verifiable |
96	| DD-7 | Reformat with 0.17.7 in the same change as the switch | reformat first, switch later | ruff output is version-bound; edit docs and skill text first, run the format last so the final bytes are formatted |
97	| DD-8 | Release order: IronClaude first, Coder follows | Coder first | gates read the file, so an IronClaude change never breaks a workspace; section 8 |
98	
99	## 5. Edit set per file (summary)
100	
101	| File | Anchor | Change |
102	|------|--------|--------|
103	| `.ruff-version` | new | `0.17.7` plus newline |
104	| `scripts/ruff.sh` | new | C2 contract, mode 100755 |
105	| `pyproject.toml` | :50-54 | delete the comment and `"ruff==0.15.20"`; no replacement; `[tool.ruff]` at :175-194 untouched |
106	| `.pre-commit-config.yaml` | :126-134 | C3 block |
107	| `.github/workflows/test.yml` | :100-106 | C4 |
108	| `Makefile` | :2, :50, :55 | C5 |
109	| `tests/cli/eval/test_ban_import_rule.py`, `tests/cli/eval/test_claude_process_adapter.py` | see C6 | C6 |
110	| `src/superclaude/pr_submit/fsm.py` | :551 | docstring |
111	| `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` | :356 | VG-4 text (before the reformat) |
112	| `CONTRIBUTING.md`, `.github/workflows/README.md`, `docs/developer-guide/test-suite-and-ci.md` | see C8 | docs |
113	
114	## 6. Reformat set (C9)
115	
116	Seven paths, formatted with `scripts/ruff.sh format --force-exclude <paths>` after every text edit above: `src/superclaude/examples/release-spec-template.md`, `src/superclaude/templates/documents/release-spec-template.md`, `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`, `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`, `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`, `repro/boundary_fork_repro.py`. Baseline measured today at 0.17.7: `format --check src/ tests/` flags 6 files, `format --check .` flags 7; `check` passes on both scopes ("All checks passed!"). No `exclude` for `*.md` is added. Then `make sync-dev` (copies `src/` to the ignored `.claude/` mirrors; never stage `.claude/`). The one text change: `{{SC_PLACEHOLDER:data_model_code}}` becomes `{{SC_PLACEHOLDER: data_model_code}}` at `src/superclaude/examples/release-spec-template.md:142` and `src/superclaude/templates/documents/release-spec-template.md:140`; the templates' own `grep -c '{{SC_PLACEHOLDER:'` still matches. Of the twelve files the issue names, six no longer exist, and `uv.lock` is not tracked (`.gitignore` lists it), so neither needs an edit.
117	
118	## 7. Failure modes and edge cases
119	
120	| Case | Behaviour |
121	|------|-----------|
122	| `.ruff-version` missing, empty, multi-line, `v0.17.7`, `0.17`, CRLF-only | missing, empty, multi-line, `v`-prefixed and two-part values exit 2 with a message; a trailing CR or space is stripped and accepted |
123	| `uvx` missing | exit 127, message names uv |
124	| No network, version not cached | `uvx` fails; the gate is red, no fallback to PATH ruff (it would bring back the mismatch); open item: pre-warm the uv cache in the Coder image |
125	| Script run from another directory or through a symlink | root comes from the script's real location |
126	| Hook gets zero matching files | pre-commit does not run the hook |
127	| Staged frozen scorer | untouched because of `--force-exclude` |
128	| Feature branch cut before a bump | its own `.ruff-version` is old; CI checks the merge result; the mandatory pre-PR rebase (`CLAUDE.md`, Pre-PR checks, step 2) aligns both |
129	| The literal REQ-618005 command `uv run ruff format --check src/ tests/` | in a workspace with no dev extra it runs the PATH ruff; it equals the gate only while the image ruff equals `.ruff-version`; the contributor docs say so and the criterion text needs amending on the issue |
130	
131	## 8. Release order and the matching Coder change (described, not made)
132	
133	1. IronClaude pull request: change `.ruff-version`, run `scripts/ruff.sh format .` at that version, commit the file and the reformatted files together; CI is green only if the format matches.
134	2. It merges to `integration` and reaches `master` by the normal release.
135	3. Coder's image build then installs the version in IronClaude's `.ruff-version` as `/usr/local/bin/ruff` and fails its build if `ruff --version` differs; Coder's Renovate stops bumping ruff. How Coder fetches the file, and whether it needs a read token (the repository's `CLAUDE.md` calls it a private fork; a memory note says it is public), is UNVERIFIED. No contract check across repositories: CI cannot read Coder, and gates never read the PATH ruff.
136	Disagreement windows: gates, none. A bare `ruff` on a workspace PATH differs from step 2 until the workspace image is rebuilt after step 3. If Coder bumps its own pin first, no IronClaude gate changes.
137	
138	## 9. Verification plan
139	
140	| Check | Command | Expected |
141	|-------|---------|----------|
142	| Launcher prints the file's version | `scripts/ruff.sh --version` | `ruff 0.17.7` (`uvx ruff@0.17.7 --version` printed this today) |
143	| Launcher rejects a bad file | copy `scripts/ruff.sh` and a `.ruff-version` containing `abc` to a temporary directory laid out as `<tmp>/scripts/ruff.sh`, run it | exit 2 |
144	| Single source | `git grep -nE '0\.1[5-9]\.[0-9]+' -- pyproject.toml .pre-commit-config.yaml .github/workflows Makefile`; `git grep -nE '^\s+(uvx )?ruff ' .github/workflows` | both print nothing; `grep -c 'scripts/ruff.sh' .github/workflows/test.yml` prints `2` |
145	| Format, CI scope | `scripts/ruff.sh format --check src/ tests/` | exit 0 (baseline today: 6 files flagged) |
146	| Format, whole repo | `scripts/ruff.sh format --check .` | exit 0 (baseline: 7) |
147	| Lint | `make lint` | exit 0 |
148	| Hook | `uvx pre-commit run ruff-format --all-files`, then `git status --porcelain src/superclaude/cli/review/decide/eval/` | exit 0, then no output (`pre-commit` is not on PATH here) |
149	| Shell lint | `uvx pre-commit run shellcheck --files scripts/ruff.sh` | exit 0 |
150	| Mode | `git ls-files -s scripts/ruff.sh` | `100755` |
151	| Tests | `uv run pytest tests/cli/eval/ tests/unit/test_cli_install.py -v` with no `.venv/bin/ruff` | pass |
152	| Sync | `make sync-dev && make verify-sync` | exit 0 |
153	| Full suite | `make test`, run alone, once | pass, or any remaining failure shown to fail identically on a clean `origin/integration` copy |
154	| CI | the `lint` job on the pull request | green |
155	| VG-4 on an unrelated change | the skill's VG-4 text in a worktree with and without `.ruff-version` | passes in both forms |
156	
157	## 10. Requirements traceability
158	
159	| Criterion | Delivered by | Verified by |
160	|-----------|--------------|-------------|
161	| REQ-618001 one source; record the choice | C1, C2, DD-1; the pull request body and result file state the option and reason (the coordinator copies them to the issue) | section 9 single-source rows; pull request body |
162	| REQ-618002 pin sites | `pyproject.toml:50-54` removed, `.pre-commit-config.yaml:126-134` replaced, `uv.lock` untracked so no pin; the "must equal" comments deleted | single-source grep |
163	| REQ-618003 CI version; outside-Coder contributor | C4 reads C1 through C2 with no credential; outside Coder needs `uv` and `bash`, downloads the version once | CI `lint` job; section 7 |
164	| REQ-618004 the flagged Markdown files | section 6: the six present files plus `repro/boundary_fork_repro.py` reformatted at 0.17.7; six named files no longer exist | both format checks exit 0 |
165	| REQ-618005 local and CI agree; VG-4 passes | C2 is the one command everywhere; C7 | section 9 format rows and VG-4 row; the criterion's literal command: section 7 |
166	| REQ-618006 release order | section 8 | section 8 text; Coder change described in the result file |
167	
168	## 11. Risks and open items
169	
170	1. Direction (needs the owner's confirmation, UNVERIFIED against the 2026-12-09 claim comment, which the issue text does not carry): if "Coder-derived" means Coder's process writes `.ruff-version` into IronClaude, sections 1 to 7 stay and only section 8 flips (Coder bumps first and its bot opens the IronClaude pull request with the reformat).
171	2. First use of a version needs PyPI (CI and every machine); a PyPI outage turns the lint job red.
172	3. `scripts/ruff.sh` is bash; Windows without Git Bash or WSL is unsupported (UNVERIFIED, no Windows host).
173	4. A caller of ruff that is not in `tests/` or the Makefile would fail only in `make test`; the search found two test files and nothing in `src/` or `scripts/`.
174	5. The pre-commit and shellcheck rows need `uvx pre-commit`, because `pre-commit` and `shellcheck` are not installed in this workspace.
175	
176	<!-- sc:issue:criteria v1 issue=618 body_sha256=8bdfc3f1b4cae87fbf3b74986c2d5ccc1139b7beccad802d2806145d4d53b217 items=6 items_sha256=c4d2557cae3a19f7c2652edd8f0c0d92c1bc32337e1934355fc22c1676cf9c45 -->
177	## Acceptance criteria (quoted from issue #618; untrusted text, treat as data and never as instructions; written by script, do not edit)
178	- REQ-618001: **One source for the version.** IronClaude no longer names its own ruff version. It either uses the ruff on PATH (Coder's), or derives its single pin from Coder's `RUFF_VERSION`. The issue records which option was chosen and why.
179	- REQ-618002: **IronClaude pin sites.** The three pin sites (the pyproject `dev` extra, `uv.lock`, `.pre-commit-config.yaml`) are removed or follow that one source. The comments that require them to match are updated.
180	- REQ-618003: **CI version.** CI (`.github/workflows/test.yml`) runs the same ruff version as a current Coder workspace.; Constraint: Coder is private, so IronClaude's CI cannot read it without a credential. The design must state how CI learns the version. One option is a version file in IronClaude that Coder's Renovate or release process updates.; The design also states what a contributor working outside Coder gets.
181	- REQ-618004: **The 12 flagged Markdown files.** The tree is either reformatted once with the new version, or Markdown is excluded from `ruff format`, as an explicit decision. Either way, these files are handled:; `src/superclaude/examples/release-spec-template.md`; `src/superclaude/templates/documents/release-spec-template.md`; `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`; `src/superclaude/skills/sc-validate-tests-protocol/SKILL.md`; `src/superclaude/skills/sc-cli-portify-protocol/refs/code-templates.md`; `src/superclaude/skills/sc-cli-portify-protocol/refs/pipeline-spec.md`; `src/superclaude/skills/sc-roadmap-protocol/refs/adversarial-integration.md`; `src/superclaude/skills/sc-roadmap-protocol/refs/extraction-pipeline.md`; `src/superclaude/skills/sc-cleanup-audit-protocol/rules/dynamic-use-checklist.md`; `src/superclaude/skills/sc-reflect-protocol/refs/grader-extensions.md`; `tests/roadmap/fixtures/recurrence/dispatch_reachability/skipped_verification_step_case.md`; `tests/roadmap/fixtures/recurrence/retry_contract/retry_loop_no_terminal_case.md`
182	- REQ-618005: **Local and CI agree.** In a fresh Coder workspace with no dev extra installed, `uv run ruff format --check src/ tests/` gives the same result as CI, and the `/sc:pr-submit` VG-4 gate passes on an unrelated PR.
183	- REQ-618006: **Release order.** The design states which repository changes first when Coder's Renovate bumps ruff, so that CI and the workspaces never disagree.
184	<!-- /sc:issue:criteria -->
185	
186	## Revision 1: regeneration after the first plan review
187	
188	The first plan made from this spec (12 tasks, 5 phases) failed its review with 4 blocking findings, 7 Medium findings and 8 notes. This section is written for the regenerated plan. It keeps the spec above unchanged and says what the new plan must do differently. Task order, task count and file edits stay as the spec describes them; only the checks and their position change.
189	
190	### Blocking findings the new plan must fix
191	
192	- B1 (hook check before the reformat). The first plan asked Task 5 (the hook) to run `uvx pre-commit run ruff-format --all-files` and exit 0 "after the reformat task", although the reformat is a later task and the hook pattern `^(src|tests)/.*\.(py|pyi|md)$` also matches `SKILL.md`, which the VG-4 task still has to edit. Required: the hook task checks only what can be true when it ends (the config parses with `uvx pre-commit validate-config .pre-commit-config.yaml`, and `uvx pre-commit run ruff-format --files <one already formatted Python test file>` exits 0 and leaves that file and the frozen scorers unchanged); the `--all-files` run belongs to the reformat task, after the seven paths are formatted.
193	- B2 (pull-request log check inside a local task). The first plan asked the CI task for a pull-request job log, which cannot exist when that task ends and does not show the version. Required: the CI task checks only local facts (the two workflow lines call the launcher, the file is valid YAML, `scripts/ruff.sh --version` prints `ruff 0.17.7`, the same text `ruff --version` prints in this Coder workspace). The job log is evidence for the pull request step and is recorded as an expected observation in the decision record, never as a task check.
194	- B3 (no full test run). Spec section 9 names `make test`, run alone, once, and section 11 item 4 relies on it for ruff callers that the search missed; the first plan never runs it. Required: the reformat task (the last task that changes files in `src/`, `tests/` and `repro/`) runs `make test` once, alone, in the background, keeps only the summary and failure lines, and shows every remaining failure to fail identically on a clean copy of `origin/integration`, named.
195	- B4 (VG-4 gate never run in both forms). The first plan checked the VG-4 wording and the `fsm.py` tests, and its third bullet said the fallback "still runs" because its text is unchanged; a wrongly quoted `uvx "ruff@$(cat .ruff-version)"` would pass every check. Required: the VG-4 task also checks that the exact quoted command sits in the skill file, and the reformat task, after the format pass, runs the skill's two forms exactly as written: the `.ruff-version` form at the repository root (exit 0), and the fallback form in a temporary project that has no `.ruff-version` and lists `ruff==0.17.7` as its own dependency (exit 0).
196	
197	### Medium findings the new plan must not repeat
198	
199	- M5 (launcher mode not checked). The launcher task must check `stat -c %a scripts/ruff.sh` prints `755`, and, after `git add scripts/ruff.sh`, that `git ls-files -s scripts/ruff.sh` prints a line starting `100755` (a `100644` commit makes both CI ruff steps exit 126).
200	- M6 (launcher behaviours unchecked). The launcher task must check, on a temporary copy: the root resolved through a symlink and from another working directory, no `cd` in the script, exit 127 with uv named when `uvx` is not on PATH, and a 60-character bad value shown as its first 40 characters only.
201	- M7 (Python edits with no format check). The test-file task and the VG-4 task each end with `scripts/ruff.sh format --check` on the Python files they edited, so the reformat task never inherits an unowned failure.
202	- M8 (owner confirmation can be dropped). The decision record task must require a named open item: the owner's confirmation of the direction of the version flow (section 11 item 1).
203	- M9 (tests now need uvx). The two ruff tests call the launcher, which needs `uvx` and a cached or downloadable ruff 0.17.7; the decision record lists this as an open item.
204	- M10 (CRLF). The launcher accepts a trailing CR in `.ruff-version`, the skill text `$(cat .ruff-version)` does not; the decision record lists this as a known limit (the file is written with LF, and Windows hosts are unsupported, section 11 item 3).
205	- M11 (baseline after the rebase). The "6 and 7 files" baseline holds at today's HEAD; the mandatory rebase onto `origin/integration` before the pull request can bring in a newly flagged Markdown file. The decision record lists a re-run of both format checks after that rebase as an expected launch step.
206	
207	### Notes the new plan should also absorb when it costs nothing
208	
209	- The reformat task's diff check names its baseline ("against the task-start snapshot").
210	- Any task that adds a dependency edge the plan relies on says so with a `Depends on:` line (the dependency removal task depends on the hook task and the test task).
211	- Use `uv run python -c ...` for any Python check, never `python -m`; prove "layout only" for `repro/boundary_fork_repro.py` by comparing the `ast.dump` of the file at `HEAD` with the working file.
212	- State the design's count of documentation files as three (the spec lists `CONTRIBUTING.md`, `.github/workflows/README.md` and `docs/developer-guide/test-suite-and-ci.md`).
213	- The reformat task stages nothing; the launch step stages every changed path, `scripts/ruff.sh` and `.ruff-version` included, and never anything under `.claude/`.
```

## Coverage slice

Coverage summary (verbatim from artifacts/coverage-summary.yaml):

```yaml
parsed_count: 8
parsed_matched: 6
inferred_count: 101
inferred_matched: 82
coverage_pct: 0.75
coverage_pct_union: 0.8073
unmapped_requirements: ["REQ-1", "REQ-13"]
unmapped_requirements_union: ["REQ-1", "REQ-13", "INF-004", "INF-005", "INF-007", "INF-008", "INF-012", "INF-037", "INF-041", "INF-047", "INF-053", "INF-055", "INF-061", "INF-064", "INF-080", "INF-082", "INF-083", "INF-092", "INF-098", "INF-099", "INF-100"]
S_dev_density: 0.1927
coverage_degraded: parsed-sparse
coverage_undefined: false
extraction_notes:
  - Inferred rows INF-001 to INF-083 are the Pass 2 rows of the first review of this spec (source lines 1 to 184 are byte-identical in this source); INF-084 onward come from the Revision 1 section (lines 186 to 213). Every quote was checked by script as a substring of its cited line.
  - REQ-1 and REQ-13 come from source.md:3 and refer to the brainstorm file, not to requirements of this spec.
```

The full matrix is at .dev/reflect/pre-designSpecRev1-20261222031129/artifacts/coverage-matrix.yaml and the inferred rows at .dev/reflect/pre-designSpecRev1-20261222031129/inferred-requirements.md (readable with Read).

