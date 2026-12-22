996f3eda51af3519205e4d9e9c15148edc655740
Review one task for spec compliance.

Task brief: ## Task 1: Scaffold the decide command group and register it

Create the files that later tasks fill, and register the group, so no later task edits a shared registration file. Add the single name `decide_cmd` to the module tuple in `src/superclaude/cli/review/__init__.py` (lines 19 to 38; the loader imports `<name>_cmd` modules that expose `command` and skips a missing one). Create `src/superclaude/cli/review/decide_cmd.py` (a thin module whose `command` is the click group defined in `decide/commands.py`), `src/superclaude/cli/review/decide/__init__.py`, `decide/commands.py` (group `decide` with subcommands `intake` and `finalize` and the subgroup `eval`), `decide/eval/__init__.py`, `decide/eval/cli.py` (fifteen eval subcommands: `harvest`, `select`, `build-case`, `build-probes`, `leak-check`, `freeze`, `verify`, `leak-guard`, `calibrate`, `run`, `case-audit`, `judge`, `audit`, `score`, `report`), `decide/eval/_proc.py` (the one helper that runs read-only `gh`, `git`, `superclaude review panel resolve` and `claude --version` commands (M15); implemented in this task with a fixed allow-list of leading words and a test), and one near-empty module file for each of: `decide/contract.py`, `decide/eval/{cases,probes,harvest,leak,stats,score,judge,calls,freeze,runner,evidence,proxy,case_audit,report}.py`. Every subcommand body imports exactly one named function from its module (for `calibrate`, `judge` and `score` that module is `runner.py`, which Task 13 owns; F3); until the owning task writes it, that function prints "not built yet" and exits 2 (scaffolding, labelled in its docstring). Layer rule (requirements NFR-A-001): modules of the CORE layer (`cases`, `probes`, `harvest`, `leak`, `stats`, `score`, `judge`, `calls`, `freeze`, `report`) must not import `runner`, `evidence`, `proxy`, `case_audit` or `src/superclaude/cli/pipeline/process.py`, and must not import `subprocess` or `os.system`; they reach `gh`, `git` and `panel resolve` only through `_proc.py`.

Acceptance criteria:
- `uv run superclaude review decide --help` lists `intake`, `finalize` and `eval`, and `uv run superclaude review decide eval --help` lists all fifteen eval subcommands above.
- `tests/review/test_review_cli.py` (`test_review_help_lists_the_subcommands`, which checks that `review --help` names panel, merge, ledger and telemetry) and `src/superclaude/cli/main.py` lines 606 to 608 (which register `review_group`) keep working: `uv run pytest tests/review -q` passes.
- A new test `tests/review/decide/test_layers.py` walks the imports of every CORE module and fails if one imports a LIVE module, `superclaude.cli.pipeline.process` or `subprocess`; a second test shows `_proc.py` refuses a command whose first word is not on its allow-list.
- `uv run ruff check src/superclaude/cli/review tests/review/decide` is clean.

AC ids (in the order of the Acceptance criteria list): T1.AC1, T1.AC2, T1.AC3, T1.AC4
Global constraints: - Scope is Track A only (the v0 baseline and the owner30 eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). The source ends with a Revision 1 section (rules RV-1 to RV-11 and a list of defects not to repeat) written after the review of the first plan; where it differs from the design, the Revision wins for this plan. Task bodies repeat the rules a reviewer needs; the requirements hold the full text.
- Deferred to plan 2 (Tracks B and C), not built here: the card and pack pipeline (cards that pass a script gate and a blind-reader and grader gate, JSON cards with both renders and the delivery states, the seven authority labels with legends and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages), the depth option and review-panel pipeline, the decider agent, and the invocation path and decision sessions. A `Covers:` line in this plan names only what its task builds.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` under that root, never inside a study root's `cases/` folder.
- The contract sections 2 to 5 are not changed beyond the amendments already recorded in sections 5 and 6 of the contract. Eval subcommands use exit codes 0, 1 and 2 only; `/sc:decide`, `intake` and `finalize` use 0, 20, 21, 22, 1 and 2.
- Python work uses `uv run` (for example `uv run pytest tests/review/decide -v`). Primitives are edited under `src/superclaude/` and then `make sync-dev` is run; installed primitives never name a `src/superclaude/` path.
- The live (paid) model runs named in this plan (LR-0 to LR-4) are part of the plan, and LR-5 (the design's Phase 3 run) is named here but run under plan 2 (M13); the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch; if the branch must take `origin/integration` it merges it in and re-checks the freeze order proof.
- Answered by the owner: the repository is treated as public (A-1, stated in the Constraints bullet on committed files) and `glm-5.4` stands for a Tier 2 worker in v0 (A-2).
- Owner questions with defaults in force, none of which blocks a task: whether `freeze` compares the project `.claude/` copy of `refs/v0-prompt.md` instead of the `~/.claude/` copy (default yes, RV-9; the owner may override); and, only if fewer than 30 eligible past decisions exist, whether to run with n equal to that count.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: fewer than 30 eligible cases (Tasks 15 and 18), fewer than 14 eligible decisions available beyond the drawn 30 (Task 15, L6), a smoke failure of the baseline, judge, reader or main-comparison model (Task 17).
- Tasks 2 to 8 and Task 10 write disjoint files and may run in parallel after Task 1 (Task 3 also needs Task 2, and Tasks 12 and 13 need Task 2); Task 9 follows Tasks 7 and 8; Tasks 11 to 14 depend on the scorer, case and contract tasks they import and write disjoint files.
Start sha: 996f3eda51af3519205e4d9e9c15148edc655740
Diff against the start snapshot: diff --git a/src/superclaude/cli/review/__init__.py b/src/superclaude/cli/review/__init__.py
index 75ac37831..22a091fc6 100644
--- a/src/superclaude/cli/review/__init__.py
+++ b/src/superclaude/cli/review/__init__.py
@@ -28,6 +28,7 @@ for _name in (
     "manifest_cmd",
     "safety_cmd",
     "fixcheck_cmd",
+    "decide_cmd",
 ):
     try:
         _module = importlib.import_module(f"{__name__}.{_name}")

New files (untracked; their full contents are on disk at these repo-relative paths under /home/coder/workspaces/worktrees/IronClaude/issue-917, read them with the Read tool; they did not exist at the start snapshot):
- src/superclaude/cli/review/decide/__init__.py
- src/superclaude/cli/review/decide/commands.py
- src/superclaude/cli/review/decide/contract.py
- src/superclaude/cli/review/decide/eval/__init__.py
- src/superclaude/cli/review/decide/eval/_proc.py
- src/superclaude/cli/review/decide/eval/calls.py
- src/superclaude/cli/review/decide/eval/case_audit.py
- src/superclaude/cli/review/decide/eval/cases.py
- src/superclaude/cli/review/decide/eval/cli.py
- src/superclaude/cli/review/decide/eval/evidence.py
- src/superclaude/cli/review/decide/eval/freeze.py
- src/superclaude/cli/review/decide/eval/harvest.py
- src/superclaude/cli/review/decide/eval/judge.py
- src/superclaude/cli/review/decide/eval/leak.py
- src/superclaude/cli/review/decide/eval/probes.py
- src/superclaude/cli/review/decide/eval/proxy.py
- src/superclaude/cli/review/decide/eval/report.py
- src/superclaude/cli/review/decide/eval/runner.py
- src/superclaude/cli/review/decide/eval/score.py
- src/superclaude/cli/review/decide/eval/stats.py
- src/superclaude/cli/review/decide_cmd.py
- tests/review/decide/test_layers.py

Codegraph context: index_state: fresh; checked_at: see below; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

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
