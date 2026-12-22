# Reviewer brief: UC-1 pre-execution audit of a regenerated plan

You are an independent reviewer. Audit the plan below against the spec below. This is the SECOND plan for this spec: the first plan was reviewed and failed (4 blocking, 7 Medium, 8 Note findings, report at /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/reflect/pre-designSpec-20261222022423/REPORT.md, rows D-1 to D-19). The spec now ends with a "Revision 1" section (spec:186-213) saying what the regenerated plan must do differently.
Your job: (1) for each of the 4 blocking and 7 Medium findings of the first review (spec:192-205 restates them as B1-B4 and M5-M11), decide whether the new plan resolves it, with plan line evidence; (2) find NEW defects of the new plan: acceptance checks that cannot run or cannot pass at the point where their task ends, requirements or verification rows of the spec that no task delivers or checks, contradictions inside the plan, wrong line numbers or file names, dependency lines that disagree with what a task needs, commands that would not work as written. Find defects, not confirmations; a result of zero findings is valid only if you state what you checked.
You are read-only: Read, Grep and Glob only; run nothing. Citation shorthand: plan:N is line N of /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/TASK-WF-designSpecRev1-20261222-030727.md; spec:N is line N of /home/coder/workspaces/worktrees/IronClaude/issue-618/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261222-030727/source.md. Other repository files are under /home/coder/workspaces/worktrees/IronClaude/issue-618. Every claim needs a plan:N or spec:N (or file:line) citation you actually read.
Grading (the grade is the first word(s) of the "What diverged" cell): "Blocking (Decision)" when correcting the text would change a named decision, recommendation, required behaviour, outcome, acceptance check or quoted number that the plan rests on, or a check that cannot run or pass at its scheduled point; "Blocking (Missing)" when a required deliverable, section, behaviour or step named by the spec or acceptance criteria is absent in substance; "Blocking (Safety)" when following the text would lose or expose data or a secret, break a safety boundary or act outside the declared scope; "Medium:" a real weakness that nothing named rests on; "Note:" a defect of form only (wording, a wrong label or line number on a true statement). Category column is Drift for every row. Severity column: HIGH, MEDIUM or LOW (information only).
Return format: a Markdown report headed "# Reflect Reviewer - Deviation Findings" with a header block (persona, grounding root, diff scope "Pre-execution audit of the regenerated plan against its source spec; no implementation diff supplied", timestamp, total deviations), then "## Deviations" as a table with columns "| # | Category | Location | What diverged | Evidence (file:line) | Severity |", then "## Adherence summary" (spec units audited; for each of the 11 earlier blocking/Medium findings: resolved, partly resolved or open, one line each), then "## Notes". Tag any claim without a citation with [INFERRED]. Do not write any file; the orchestrator saves your reply.

Persona for this brief: analyzer (root cause and deviation lens). Work the deviation and dependency surface: order of tasks, what each check needs, what each command does.

## T1 card excerpt

## Candidate deviations (analyzer view)

- F1. Contradiction inside the plan: the Constraints bullet at plan:28 says "No task stages or commits anything", while Task 2's first acceptance bullet at plan:59 runs `git add scripts/ruff.sh` to prove the recorded mode (spec:199 itself asks for that `git add` check, and spec:213 only says the reformat task stages nothing). Either the constraint or the check has to give way. Grade candidate: Medium.
- F2. Task 8 (plan:164) depends only on Task 1, but its acceptance bullet at plan:174 runs `scripts/ruff.sh format --check src/superclaude/pr_submit/fsm.py`, which needs the launcher of Task 2. Source order saves it; the dependency line is incomplete. Grade candidate: Note.
- F3. Task 6's bullet at plan:142 states an environment fact as an acceptance claim (`command -v uvx` prints `/usr/local/bin/uvx` here); on another machine the path differs. Grade candidate: Note.
- F4. Task 11 bundles seven checks (plan:217-223) including the full suite; a failure of `make test` at plan:223 leaves no partial path for the earlier six. This is a sizing remark, not a defect: the spec's verification plan puts them together (spec:145-153). Grade candidate: Note.
- F5. Task 2's check for exit 127 (plan:64) asks for "a temporary directory with symlinks only to the executables the script itself calls" without naming them; the executor has to read the script to know. Grade candidate: Note.
- F6. The reformat task's placeholder guard at plan:218 greps only `*.py` files for `SC_PLACEHOLDER`; Markdown skills or templates that rely on the exact old text `{{SC_PLACEHOLDER:data_model_code}}` (spec:11, spec:116) are not searched. Grade candidate: Medium (a consumer of the changed text may exist; the first review did not raise it).

## Recommendations

- R1. Reword plan:28 to "No task commits anything; Task 2 stages `scripts/ruff.sh` once to prove its recorded mode" (resolves F1).
- R2. Add `Depends on: Task 2` to Task 8 (resolves F2).
- R3. Drop the machine-specific path from plan:142 (resolves F3).
- R4. Search the whole `src/` and `tests/` trees (not only `*.py`) for the exact old placeholder text, and name the result in the Task 11 check (resolves F6).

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

## Coverage slice

| Revision requirement (spec line) | Plan location | Status |
|---|---|---|
| B1 hook check before reformat (spec:192) | plan:122-124 (Task 5), plan:220 (Task 11) | covered |
| B2 pull-request log check (spec:193) | plan:83 (Task 3) | covered |
| B3 full suite (spec:194) | plan:223 (Task 11) | covered |
| B4 VG-4 gate in both forms (spec:195) | plan:173 (Task 8), plan:221 (Task 11) | covered |
| M5 launcher mode (spec:199) | plan:59 (Task 2) | covered |
| M6 launcher behaviours (spec:200) | plan:62-64 (Task 2) | covered |
| M7 format check of edited Python files (spec:201) | plan:144, plan:174 | covered |
| M8-M11 decision record items (spec:202-205) | plan:229 (body), plan:235 (open-items check) (Task 12) | covered |
| notes (spec:209-213) | plan:218, plan:148, plan:219, plan:212 | covered |

