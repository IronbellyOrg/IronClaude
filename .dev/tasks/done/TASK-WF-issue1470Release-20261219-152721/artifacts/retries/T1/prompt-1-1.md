5682e4af323abf960ff6473eee408a33a878e1e0
Review one task for spec compliance.

Task brief: ## Task 1: Replace the three-candidate printer in scripts/release_prep.py with the rule

Edit `scripts/release_prep.py` only.

- Add `import gen_retired_install_data as gen` beside the other imports. The script is run as `python scripts/release_prep.py`, so its folder is on the import path.
- Add a constant `LABELS = ("Breaking", "New", "Changed", "Removed", "Fixed")`, the number `LARGE = 20`, and a pattern that matches a heading starting `### <label>:`.
- Add `_heads(text, name)` (the `###` lines of `_section(text, name)`) and `_unlabelled(heads)` (the headings that do not match the pattern).
- Add `_shipped(ref)` that returns the commands, skills and agents names at a ref as three sets, using `gen._shipped_files(gen.REPO, gen.COMMANDS_DIR, gen.COMMAND_EXCLUDE, ref)`, `gen._shipped_skills(gen.REPO, ref)` and `gen._shipped_files(gen.REPO, gen.AGENTS_DIR, gen.AGENT_EXCLUDE, ref)`. No new `git` or `gh` call is added to the script.
- Add `_pick(newest, then, now, heads)` that returns the version, the part (`X`, `Y` or `Z`) and the reasons, by the rule in the source: X for a removed command, a removed skill whose name does not end in `-protocol`, a heading starting `Breaking:`, or `LARGE` or more headings that do not start with `Fixed`; otherwise Y for any added command, skill or agent, any removed agent or `-protocol` skill, or any heading that does not start with `Fixed`; otherwise Z. The version is `(a+1,0,0)`, `(a,b+1,0)` or `(a,b,c+1)` from the newest tag as integers, so 6.9.0 followed by a minor part gives 6.10.0 with no roll over. The reasons name the removed or added names (at most five of each, then a count) and the count of non-`Fixed` headings against 20.
- Replace `_facts` (it has the one caller `cmd_propose`) with a function that reads `CHANGELOG.md` at `origin/<base>` through `_show`, reads the shipped names at the newest tag (`v<newest>`) and at `origin/<base>` through `_shipped`, and prints one line `proposed X.Y.Z (part P): <reasons>`. In `cmd_propose` the no-version branch then ends with `emit("PROPOSED", ..., version=<picked>, base=base)` whose next text says to run `/sc:release-prep` with that version to start prep. A failed `_shipped` read (a `subprocess.CalledProcessError`) is refused through `_git_failed`.
- Before any version is picked, if `_unlabelled` finds a heading under `[Unreleased]` at `origin/<base>`, print each one and end with `refuse("unlabelled_heading", ...)` that tells the person to label them; no version is printed.
- In `_leg_entries_kept`, read the base `[Unreleased]` headings with `_heads` and fail the leg when `_unlabelled` finds any, adding their names to the detail line. The leg's other results stay as they are.
- Update the module docstring: `propose` with no version picks one version by the rule, and the one import beside the standard library is the sibling generator.

Acceptance criteria:
- T1.AC1: Start state: none, reads no runtime id at start: scripts/release_prep.py:683
- T1.AC2: `propose` with no version prints one line holding the version, the part (X, Y or Z) and the reasons, then the last line `RELEASE_PREP PROPOSED version=<picked> ...`; the words `candidates:` and the function `_facts` are gone from `scripts/release_prep.py`.
- T1.AC3: With an unlabelled heading under `[Unreleased]`, `propose` prints that heading, ends with `REFUSED token=unlabelled_heading`, and prints no picked version; `check ... --base <ref>` fails the `entries_kept` leg and names the heading.
- T1.AC4: Callers still work: `cmd_propose` is the only caller of the replaced printer; `_leg_entries_kept` is reached through the `LEGS` table of `_run_legs`; `scripts/release_prep_write.py` still imports `release_prep` by name; `release.sh` and `promote.sh` still run the candidate's own `scripts/release_prep.py check --at` from a private checkout, which has `scripts/gen_retired_install_data.py` beside it.
- T1.AC5: `uv run --no-project python scripts/release_prep.py propose` run in this checkout starts and prints a `RELEASE_PREP` last line, with no import error.

Global constraints: ## Constraints
- Build small (Clay's order in the source): reuse `_section`, `_vt`, `_show`, `refuse`, `emit` of `scripts/release_prep.py` and `_shipped_files` and `_shipped_skills` of `scripts/gen_retired_install_data.py` by import; copy none of them. Delete first: the three-candidate printer and the tests and prose that pin it go away.
- Keep the change to `propose` and the label check. Do not add a second check mode, a flag, a configuration value or a new rules file. A typed version still works and must be above the newest tag, as it does today.
- One small test per behaviour in the existing files of `tests/release_prep/`. No test pins skill or command wording, no test per refusal code, no edge-case matrix, no recorded fixture.
- Plain English and no em or en dashes in every changed text. Every heading added to `CHANGELOG.md` under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.
- Edit `src/superclaude/` and the repository files only. Do not stage anything under `.claude/`; run `make sync-dev` if a local copy is wanted.
- The commit and pull request step rebases the branch on `integration` first, and the pull request body states the lines added and removed with code and tests apart and names what was reused.
Start sha: 5682e4af323abf960ff6473eee408a33a878e1e0
Diff against the start snapshot: The full diff of this task (git diff of the start snapshot against the worktree, scripts/release_prep.py only, no untracked files in the touched set) is the file /home/coder/workspaces/worktrees/IronClaude/issue-1470/.dev/tasks/to-do/TASK-WF-issue1470Release-20261219-152721/artifacts/diffs/T1-1-1.diff . Read it. The live file is /home/coder/workspaces/worktrees/IronClaude/issue-1470/scripts/release_prep.py .

Codegraph context
index_state: fresh
checked_at: 2026-12-19T15:30:05Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1470
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1470
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (from Grep, Q2b): `_facts` had one caller, `cmd_propose`, inside the diff; `_leg_entries_kept` is reached only through the `LEGS` table (scripts/release_prep.py), and its tests are in tests/release_prep/test_check.py, which the plan assigns to Task 2; `tests/release_prep/conftest.py` loads the script by path and Task 2 adds `scripts/` to `sys.path` there, so the import line is not yet exercised by the tests; `tests/release_prep/test_script_rules.py:141` pins the import list and Task 2 adds `gen_retired_install_data`. Task 2 is a later task, so those are not unmet acceptance criteria of Task 1.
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
