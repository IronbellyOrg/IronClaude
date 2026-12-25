d3bc4a25800202dd4ea8dcc4e2ee7621d240e475
Review one task for spec compliance.

Task brief: 
## Task 2: Rewrite the VAL section of the skill to choose and run the repository's checks

Depends on: Task 1

Covers: REQ-1247001, REQ-1247002, REQ-1247003, REQ-1247004, REQ-1247006

Edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`.

In the section `## VAL — the §10 validation gate list (owned by the SKILL, not the core)` (lines 371-383), add a first step "Choose the validation mode" before the gate list, and keep the six existing gate lines (VG-1 to VG-6) word for word as the Python default:

- Read the base branch once per cycle: `<base>` is the pull request's `baseRefName`. First refresh it with `git fetch origin +refs/heads/<base>:refs/remotes/origin/<base>` (F1). If that fetch (F1) or `git rev-parse -q --verify origin/<base>` fails, validation is `failed` with reason `declaration_unreadable` and nothing is pushed. Test for the declaration with `git cat-file -e origin/<base>:.github/pr-submit-checks.conf` and for the Python marker with `git ls-tree -r --full-tree --name-only origin/<base>` (present when a listed path is `pyproject.toml` or ends in `.py`; a failed listing also fails validation, F2); call `superclaude.pr_submit.fsm.validation_mode(declaration_present, python_marker_present)`. `declaration_present` is true when that file exists, unless `parse_declared_checks` returns `[]` for its `git show` text (F7).
- Mode `python_default`: run VG-1 to VG-6 exactly as today; `validation_status := run_validation_gates(results)`. When it is `failed`, the report also prints the two sentences that mode `none` adds below (N1).
- Mode `declared`: read the text with `git show origin/<base>:.github/pr-submit-checks.conf`, parse it with `parse_declared_checks` (a `ValueError` makes validation `failed` with reason `declaration_invalid`), take the changed paths of this cycle (the same paths the Wave 6 fix commit stages), select with `select_declared_checks`, add the VG-5 command to `selected` when VG-5 applies to those paths (F3), run each selected command from the repository root in order, record each command with its exit code, and set `validation_status := declared_validation_status(selected, results)`. VG-1 to VG-4 are not run in this mode (F3); VG-6 (the PR-target check) always applies.
- Mode `none`: `selected` holds only the VG-5 command, and only when VG-5 applies; run it and set `validation_status := declared_validation_status(selected, results)` (F3).
- Mode `none` or `declared` with nothing selected, VG-5 included (F3): run no command. Never report this as a pass of tests: the report line is exactly "No check command applies to the changed paths; no tests ran." In mode `none` the report adds: "This repository declares no checks (no rule in `.github/pr-submit-checks.conf` on `<base>`). Until it does, run the repository's own checks and every required GitHub check yourself, and record that you did." (F7; the interim rule the source reports for the Coder repository, kept until a declaration is merged there).
- Recording: append `validation_started`, then `validation_completed` with the fields `mode`, `declaration_ref` (`origin/<base>` or null), `commands` (a list of `{command, exit_code}`; for the Python default the gate id is the command label), `no_applicable_command` (true or false) and `validation_status`. The end report prints the same.
- Any non-zero command blocks the push in every mode (the sentence at line 373-374 stays). State that a recorded "no command applies" outcome changes nothing after the push decision: the Wave 8 CI wait still runs, and required GitHub checks still gate the merge, which this skill never performs.
- State the format of the declaration in this section (one rule per line `<path glob> => <command>`, `#` comments, `fnmatch` matching where `*` crosses `/`), with one short example labelled "reported for the Coder repository, not verified". Say that a list with no rule counts as no list, and that one rule replaces the Python gate list for every path, so a Python repository must declare its own Python checks (F7).

In the section `## Worktree binding (--worktree <path>)`, bullet "Every command runs in `$WT`" (line 283), add one clause without removing any existing token: each declared command runs as `(cd "$WT" && <command>)`, and the base-branch reads above are `git` calls and so run as `git -C "$WT" ...` under the existing rule.

Add a test function to `tests/pr_submit/test_static_grep.py` that reads `SKILL.md`, isolates the VAL section, and asserts it contains: `.github/pr-submit-checks.conf`, `git show origin/<base>:.github/pr-submit-checks.conf`, `validation_mode`, `parse_declared_checks`, `select_declared_checks`, `declared_validation_status`, `run_validation_gates`, `no_applicable_command`, `declaration_invalid`, `declaration_unreadable`, the exact sentence "No check command applies to the changed paths; no tests ran.", the six `**VG-N**` labels, and that the Worktree binding section contains `(cd "$WT" && <command>)`.

Acceptance criteria:
- [T2.AC1] The VAL section tells the agent to read the repository's checked-in list from the freshly fetched base branch (a failed fetch fails validation and nothing is pushed, F1), run the applicable commands for the changed paths and record each command and exit code.
- [T2.AC2] A repository with `.py` files, no root `pyproject.toml` and no declaration runs the Python gate list, never no checks (F2).
- [T2.AC3] A list with no rule (empty or comments only) on the base branch leaves a Python repository on the gate list, and the section states that a list with rules replaces it for every path (F7).
- [T2.AC4] The six Python gate lines are unchanged in text (a `git diff` of the section shows them only as context), so the existing default for Python repositories, with separate lint and format gates and the cross-cutting escalation, remains.
- [T2.AC5] The section says that when no command applies the outcome is recorded explicitly, is not a failure caused by missing Python tooling, is not silently skipped, and is never described as tests passing. Its status is `validated` in modes `none` and `declared` alike, so the push is allowed (F6).
- [T2.AC6] The section says a failing applicable command still blocks publication and that required GitHub checks still gate the merge regardless of the local selection or a no-applicable-command outcome. VG-5, when it applies, is judged in every mode, and a cycle in which it ran never reports the no-check sentence (F3).
- [T2.AC7] The section holds the interim rule sentence for a repository that declares nothing (run the repository's own checks plus every required GitHub check and record it), and has the report print it also when the Python gate list fails (N1).
- [T2.AC8] `uv run pytest tests/pr_submit/test_static_grep.py tests/pr_submit/test_worktree_protocol.py tests/pr_submit/test_skill_parse.py -q` passes, including the new test.
- [T2.AC9] After `make sync-dev`, `make verify-sync` exits 0.
- [T2.AC10] Start state: none, launch path unchanged: src/superclaude/commands/pr-submit.md:102

Global constraints: 
## Constraints

- OPEN DECISION A (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration is the file `.github/pr-submit-checks.conf`. Each rule is one line `<path glob> => <command>`. Blank lines and lines starting with `#` are ignored. A glob is matched against each changed repo-relative path with Python `fnmatch.fnmatchcase`, so `*` also crosses `/` and `*.sh` matches at any depth. A repository with no declaration is treated as a Python repository, and keeps today's gate list, when the base branch holds a root `pyproject.toml` or any `.py` file (F2). A repository with no declaration and neither of these has no applicable command; one with only a stray `.py` helper keeps the gate list until it declares checks (F2).
- OPEN DECISION B (proposed here, sent to the coordinator as a question before any build; the tasks below assume the proposal): the declaration and the Python marker (F2) are read from the pull request's base branch (`git show origin/<base>:<path>`, the same way `SKILL.md` already reads `.github/branch-roles.conf`), never from the checkout, after a fetch of that ref in the same cycle; a failed fetch fails validation and nothing is pushed (F1). A pull request therefore cannot change or weaken its own checks; a new or edited declaration takes effect only after it is merged into the base branch. The commands still run against the checkout's files.
- Plan decision (smaller of the two options in the analysis file, finding 4): the outcome "no command applies" (no rule matches and VG-5 does not apply, F3) keeps the status string `validated`, because both push conditions (`src/superclaude/pr_submit/fsm.py:239`, `src/superclaude/pr_submit/conflicts.py:1178`) accept only that string; the `validation_completed` run-log event and the end report carry `no_applicable_command: true` and the fixed sentence "No check command applies to the changed paths; no tests ran." No report text may say tests passed for such a cycle.
- Plan decision (F7): a declaration with no rule counts as no declaration, so the Python marker decides. A declaration with at least one rule replaces the Python gate list (VG-1 to VG-4) for every path, so a path no rule matches gets no command (VG-5 aside), also in a Python repository.
- `src/superclaude/pr_submit/conflicts.py` is not changed: `tests/pr_submit/test_conflicts_core.py:2526` allows it to import only `run_validation_gates` from `fsm`. In declared mode the conflict ref calls the new `fsm` function directly; the Python path keeps `conflict_validation_status`.
- The Python default path stays byte-for-byte in behaviour: `run_validation_gates`, `VALIDATION_GATES`, `MANDATORY_GATES`, `is_cross_cutting` and `conflict_validation_status` are not edited, and every existing test in `tests/pr_submit/` keeps passing unchanged.
- The core stays free of shell execution: new `fsm.py` functions take text, lists and results, and run nothing. No line added to `fsm.py` or to `refs/state-machine.md` may contain the standalone words `gh` or `git` (`tests/pr_submit/test_static_grep.py:136`).
- The PR-target check (VG-6), the Wave 0 plan gate, the Wave 0 evidence range check, the Wave 6 guards and the Wave 8 CI wait are not weakened or made conditional on the validation mode.
- Edit only under `src/superclaude/`, `tests/` and `docs/`; never edit or stage a `.claude/` mirror. Run `make sync-dev` after skill or command edits.
- The facts about IronbellyOrg/Coder are reported and unverified: every example taken from them is labelled "reported, not verified" and is tested only on made-up fixture paths. That repository is not read or changed.
- Not in scope: a cross-cutting escalation rule for declared mode (a repository can declare a `*` rule), per-repository overrides of VG-5 or VG-6, and any change to `--frozen-head` or monitor levels.

Start sha: d3bc4a25800202dd4ea8dcc4e2ee7621d240e475
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
index 81d88847e..856deb769 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
@@ -280,7 +280,7 @@ monitor that could only ever report `polling`. `--monitor 0` skips this prefligh
 This section applies only when `--worktree <path>` is given. Without it, `WT` is the current folder and nothing below changes. The option is for a coordinator that runs for a branch checked out in another linked worktree of the same repository.
 
 - **Resolution (before Wave 0; nothing is created or touched before it passes):** read `WT` with `git -C <path> rev-parse --show-toplevel`. Read the repository's shared data folder of that folder with `git -C "$WT" rev-parse --path-format=absolute --git-common-dir`, and the same read for the current folder. Require `superclaude.pr_submit.fsm.worktree_same_repo(target, current)`. A failed read, an empty `WT` or a False result → HALT with status `terminal_halted`, reason `worktree_invalid`, with no PR, run log, file or reviewer call created, and tell the operator: "`<path>` is not a worktree of this repository. Pass the folder where the PR branch is checked out, or run the command from that folder."
-- **Every command runs in `$WT`:** each `git <args>` written in this skill and its refs runs as `git -C "$WT" <args>`; each `make <target>` as `make -C "$WT" <target>`; each `uv` call as `uv --directory "$WT" run ...`, `uv --directory "$WT" lock` or `uv --directory "$WT" lock --check`; the VG-4 format gate whole, so that both the `.ruff-version` check and read and the `uvx` run happen in `$WT` and never in the folder the command was started from: the file check as `test -f "$WT/.ruff-version"` and the first form as `(cd "$WT" && uvx "ruff@$(cat .ruff-version)" format --check src/ tests/)`, while its second form is a `uv` call and runs as `uv --directory "$WT" run ruff format --check src/ tests/`; the plan gate as `remediate.py gate --root "$WT" ...` (same other arguments); and each start of `scripts/probe-merge.sh` and `scripts/finish-merge.sh`, and each start of the evidence script of the Tier 2 intent step, carries `--worktree "$WT"`. The other scripts read only the origin URL and pin every `gh` call to `--repo "$REPO"`, so they stay as written. The refs that hold these commands say the same in a short preamble.
+- **Every command runs in `$WT`:** each `git <args>` written in this skill and its refs runs as `git -C "$WT" <args>`; each `make <target>` as `make -C "$WT" <target>`; each `uv` call as `uv --directory "$WT" run ...`, `uv --directory "$WT" lock` or `uv --directory "$WT" lock --check`; the VG-4 format gate whole, so that both the `.ruff-version` check and read and the `uvx` run happen in `$WT` and never in the folder the command was started from: the file check as `test -f "$WT/.ruff-version"` and the first form as `(cd "$WT" && uvx "ruff@$(cat .ruff-version)" format --check src/ tests/)`, while its second form is a `uv` call and runs as `uv --directory "$WT" run ruff format --check src/ tests/`; each command of the repository's check list (the VAL section) as `(cd "$WT" && <command>)`, while the base-branch reads of that section are `git` calls and so run as `git -C "$WT" ...` under this rule; the plan gate as `remediate.py gate --root "$WT" ...` (same other arguments); and each start of `scripts/probe-merge.sh` and `scripts/finish-merge.sh`, and each start of the evidence script of the Tier 2 intent step, carries `--worktree "$WT"`. The other scripts read only the origin URL and pin every `gh` call to `--repo "$REPO"`, so they stay as written. The refs that hold these commands say the same in a short preamble.
 - **Python calls into the core:** `worktree_same_repo`, `pr_head_ok`, `lock_trust_findings` and the CI-wait preflight import check run from the invoking folder, with the installed package's interpreter or, in a development checkout, the invoking folder's `.venv/bin/python`. Never run them through `uv` and never under `uv --directory "$WT"`: `$WT` is validated first and its project must not run before that. This replaces the `uv run --no-sync python` advice of the Will Not Do bullet on `uv lock` regeneration for a run with `--worktree`.
 - **Head binding:** the Wave 0 head binding and the Wave 6 pre-push head guard read the checkout with `git -C "$WT" branch --show-current` and `git -C "$WT" rev-parse HEAD`, and still require `pr_head_ok`; a mismatch halts with the unchanged reason `pr_head_mismatch`, and its HALT message names `$WT` where it names your checkout. Nothing about the rule is relaxed: only the folder that is read changes.
 - **Wave 6 in `$WT`:** the pre-push guard, the `OPERATOR_PENDING` snapshot (`git -C "$WT" status --porcelain=v1 -z --untracked-files=all`), the fix commit, the parent check and the Wave 6 push all use `$WT`. The existing `OPERATOR_PENDING` rule is the only refusal for another session's uncommitted changes in `$WT`; this section adds no new rule.
@@ -370,6 +370,10 @@ Wave 8b: (L3, guard on) disposition replies + final release + post-ready window
 
 ## VAL — the §10 validation gate list (owned by the SKILL, not the core)
 
+**Choose the validation mode (once per cycle, before any gate).** `<base>` is the pull request's `baseRefName`. Refresh it first with `git fetch origin +refs/heads/<base>:refs/remotes/origin/<base>`. If that fetch or `git rev-parse -q --verify origin/<base>` fails, validation is `failed` with reason `declaration_unreadable` and nothing is pushed. Test for the repository's check list with `git cat-file -e origin/<base>:.github/pr-submit-checks.conf`, and for the Python marker with `git ls-tree -r --full-tree --name-only origin/<base>`: the marker is present when a listed path is `pyproject.toml` (the root file) or ends in `.py`, and a failed listing also fails validation with `declaration_unreadable`. When the list exists, read its text with `git show origin/<base>:.github/pr-submit-checks.conf` and parse it with `superclaude.pr_submit.fsm.parse_declared_checks`: a `ValueError` makes validation `failed` with reason `declaration_invalid`, and a result of `[]` (an empty or comments-only list) counts as no list, so `declaration_present` is false. Then call `superclaude.pr_submit.fsm.validation_mode(declaration_present, python_marker_present)`. The list and the marker are read from the freshly fetched base branch, never from the checkout: a pull request cannot change which commands are chosen for it, and a new or edited list takes effect only after it is merged into `<base>`. Only the choice of commands is protected: the commands run against the checkout's files, so a pull request can still change a script that a listed command calls.
+
+The gate list below is the Python default (mode `python_default`).
+
 Run IN ORDER, all green ⇒ `validation_status == "validated"` (the INV-016 predicate 2). Any
 non-zero gate blocks the push:
 
@@ -382,6 +386,27 @@ non-zero gate blocks the push:
 
 A validation retry does NOT increment `round_counter`.
 
+**The three modes.**
+
+- **`python_default`** (no list with a rule, Python marker present): run VG-1 to VG-6 exactly as written above; `validation_status := superclaude.pr_submit.fsm.run_validation_gates(results)`. A repository with `.py` files, no root `pyproject.toml` and no list is in this mode: it runs the gate list, never no checks. When the status is `failed`, the report also prints the two interim-rule sentences quoted under "No command applies" below.
+- **`declared`** (the list holds at least one rule): take the changed paths of this cycle (the same paths the Wave 6 fix commit stages), set `selected := superclaude.pr_submit.fsm.select_declared_checks(rules, changed_paths)`, add the VG-5 command to `selected` when VG-5 applies to those paths, run each selected command from the repository root in order, record each command with its exit code, and set `validation_status := superclaude.pr_submit.fsm.declared_validation_status(selected, results)`. VG-1 to VG-4 are not run in this mode; VG-6 (the PR-target check) always applies.
+- **`none`** (no list with a rule, no Python marker): `selected` holds only the VG-5 command, and only when VG-5 applies; run it and set `validation_status := superclaude.pr_submit.fsm.declared_validation_status(selected, results)`.
+
+**No command applies.** In mode `none` or `declared`, when nothing is selected (VG-5 included), run no command. The status is `validated` in both modes alike, so the push is allowed. The outcome is recorded explicitly (`no_applicable_command: true`): it is not a failure caused by missing Python tooling, it is not silently skipped, and it is never described as tests passing. The report line is exactly "No check command applies to the changed paths; no tests ran." A cycle in which VG-5 or any other command ran never prints that line. In mode `none` the report adds the interim rule: "This repository declares no checks (no rule in `.github/pr-submit-checks.conf` on `<base>`). Until it does, run the repository's own checks and every required GitHub check yourself, and record that you did."
+
+**Recording.** Append `validation_started`, then `validation_completed` with the fields `mode`, `declaration_ref` (`origin/<base>`, or null when no list was used), `commands` (a list of `{command, exit_code}`; for the Python default the gate id is the command label), `no_applicable_command` (true or false) and `validation_status`. The end report prints the same.
+
+**What stays the same in every mode.** Any non-zero command blocks the push, and VG-5, when it applies, is run and judged. A recorded "no command applies" outcome changes nothing after the push decision: the Wave 8 CI wait still runs, and required GitHub checks still gate the merge, which this skill never performs.
+
+**The check list format.** `.github/pr-submit-checks.conf` holds one rule per line, `<path glob> => <command>`; blank lines and lines starting with `#` are ignored. A glob is matched against each changed repository-relative path with Python `fnmatch`, where `*` also crosses `/`: `*.sh` matches a shell script at any depth, while `**/*.sh` misses one in the top folder. A list with no rule counts as no list. A list with rules replaces the Python gate list: one rule replaces the Python gate list for every path, so a path that no rule matches gets no command, a partial list switches off the Python checks it does not name, and a Python repository that adds a list must declare its own Python checks in it. Until its list is merged into `<base>`, a repository that is not a Python project but holds a stray `.py` file stays on the Python gate list, so the pull request that adds the list may need its review fixes pushed by hand. Example (reported for the Coder repository, not verified):
+
+```text
+.github/contract-tests/* => bash .github/contract-tests/run-all.sh
+*.sh => shellcheck scripts/*.sh
+*.md => markdownlint .
+scripts/guard/* => bash scripts/test-85
+```
+
 ## Will Do
 
 - Open the PR on the resolved origin repo with `--repo "$REPO"` pinned on every `gh` call (computed from origin, never bare).
diff --git a/tests/pr_submit/test_static_grep.py b/tests/pr_submit/test_static_grep.py
index 022878db1..0b12275cb 100644
--- a/tests/pr_submit/test_static_grep.py
+++ b/tests/pr_submit/test_static_grep.py
@@ -1096,6 +1096,39 @@ def test_the_worktree_flag_still_tells_a_person_to_type_it_again_with_resume():
     )
 
 
+# --- Repository-declared checks in the VAL section (issue 1247)
+
+
+def test_val_section_chooses_the_mode_and_keeps_the_python_gate_list():
+    skill = _SKILL_MD.read_text(encoding="utf-8")
+    val = skill[skill.index("## VAL — the §10 validation gate list") :]
+    val = val[: val.index("\n## Will Do")]
+    for token in (
+        ".github/pr-submit-checks.conf",
+        "git show origin/<base>:.github/pr-submit-checks.conf",
+        "git fetch origin +refs/heads/<base>:refs/remotes/origin/<base>",
+        "validation_mode",
+        "parse_declared_checks",
+        "select_declared_checks",
+        "declared_validation_status",
+        "run_validation_gates",
+        "no_applicable_command",
+        "declaration_invalid",
+        "declaration_unreadable",
+        "No check command applies to the changed paths; no tests ran.",
+        "This repository declares no checks",
+        "A list with no rule counts as no list",
+        "one rule replaces the Python gate list for every path",
+        *(f"**VG-{n}**" for n in range(1, 7)),
+    ):
+        assert token in val, token
+    # The mode choice comes before the gate list.
+    assert val.index("validation_mode") < val.index("**VG-1**")
+    binding = skill[skill.index("## Worktree binding (--worktree <path>)") :]
+    binding = binding[: binding.index("\n## Output Contract")]
+    assert '(cd "$WT" && <command>)' in binding
+
+
 # --- Open check before every remediation push (issue 1153)
 
 

Q2b dependents. Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-25T03:27:04Z. The diff changes no code symbol: it edits skill prose and adds one test function. No dependents outside the touched set.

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
