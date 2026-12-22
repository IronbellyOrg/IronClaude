41c527b03c9a56a7f0f5b89cc16a0434f37121ac
Review one task for spec compliance.

Task brief: ## Task 20: Write the issue criteria coverage map

Depends on: Task 19

Write `.dev/issues/917/criteria-coverage.md`: one row per issue criterion of the criteria block in `.dev/issues/917/criteria.md`, naming for each (a) what plan 1 and this plan build that the criterion relies on (the shared request, result and `decisions[]` formats of the contract; the strict row validation, the first-run version guard and exit codes; the served-model recording; the eval harness and its tests), (b) the part they do not build and the track or plan that does (the card and pack pipeline, the delivery states for cards, the authority labels and owner-origin evidence, and the evidence, classification, debate, verification, sensitivity and recording stages belong to plan 2 under Track B and the merge step), and (c) any contract note for the merge step (requirements section 18, eight notes). The file quotes no private text and states the Phase 2 baseline outcome in one sentence per the study 1 outcome file, including the number of cases the study ran on.

Acceptance criteria:
- `.dev/issues/917/criteria-coverage.md` has one row for each of the seven criteria, each row with the three parts above, and the four card-pipeline criteria (cards that pass both gates, JSON cards with both renders and the delivery states, the seven authority labels with owner-origin evidence, and the staged evidence, classification, debate, verification, sensitivity and recording flow) each state "deferred to plan 2" with the owner of the deferred part.
- The file lists the eight contract notes of the requirements section 18 for the merge step and no row claims a criterion is complete when only its contract-facing part is built.
Notes for the reviewer (facts of this run; verify them, do not trust them): the Phase 2 study is owner30-s4 in place of owner30-s1 (T17 Ruling in progress.md). Check every claim of the file against live source: (a) one row per criterion of .dev/issues/917/criteria.md (7 criteria) with parts (a), (b), (c); (b) the four card-pipeline criteria REQ-917001 to REQ-917004 each state 'deferred to plan 2' with an owner, and every plan 2 Task number and title cited exists in .dev/tasks/to-do/TASK-WF-mergedDesignSpec-20261217-222137/TASK-WF-mergedDesignSpec-20261217-222137.md (grep '^## Task'); (c) the built claims (contract.py exit codes 0, 20, 21, 22, 1, 2; intake --expect-version; call_cap and calls by stage in the result; models.jsonl fields in eval/calls.py; the named tests in tests/review/decide/test_finalize.py, test_intake.py, test_contract.py; the 1880 passed figure is from the Task 17 freeze log ./artifacts/restart-20261220/s4-freeze.log) against the code and tests; (d) the eight contract notes against .dev/issues/917/tracks/track-a/merged-requirements.md section 18 (lines 788-799); (e) the outcome sentence against ./artifacts/study1-outcome.md and .dev/decide-eval/studies/owner30-s4/report-public.md (n, k+, k-, p, the secondary comparisons NO VERDICT, panel-wonsol without offload outcome); (f) no private text; no row claims a criterion complete; the word 'equivalent' absent (grep).

Global constraints: ## Constraints

- Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.


Start sha: 41c527b03c9a56a7f0f5b89cc16a0434f37121ac
Diff against the start snapshot: touched file of the end state (untracked, read it):
- .dev/issues/917/criteria-coverage.md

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

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (<pkg>/artifacts/retries/) or .dev/troubleshoot/. A citation into either makes the verdict cannot-verify.
