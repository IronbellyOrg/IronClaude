1097f000dd243909f16acf770a6370f6054bd9bc
Review one task for spec compliance.

Task brief: ## Task 17: Calibrate both judges (LR-2)

Depends on: Task 16

Run `uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s1`: 14 probe items times 2 orders times 2 judges (56 calls) on `gpt-6-luna` and `muse-ember-1.1`. Each judge in both orders must pass the three probe sets present (Task 4): at least 5 of 6 on the synthetic pairs including both `insufficient_evidence` examples after both-order folding, at least 4 of 6 correct and at most 1 of 6 `equal` on the subtle probes, and both equal controls called `equal`. On failure the study stops with `E-CALIBRATION-FAILED` and a new study id with fresh probes is needed (the rubric is never edited until it passes). Write `./artifacts/calibration-result.md` with pass counts per set and per judge, the sets present (the real-case set is absent) and no probe text.

Acceptance criteria:
- `./artifacts/calibration-result.md` shows each judge's counts per probe set against the three thresholds, states that no real-case set was present, and states pass or `E-CALIBRATION-FAILED`.
- On pass, `calibration.json` exists in the private study root and `eval run` no longer refuses to start; on fail the plan stops with one `DECISION NEEDED:` line.
Notes for the reviewer (facts of this run; verify them, do not trust them): this review covers the end state after FOUR calibration runs. The first three ended E-CALIBRATION-FAILED (records ./artifacts/calibration-result-run1-study1.md, calibration-result-run2-study2.md, calibration-result-run3-study3.md); each time the plan's rule (a new study id with fresh probes) was followed, and for the fourth run the owner (chat words "917 b", relayed 2026-12-20) approved rewording the equal / insufficient_evidence sentences of src/superclaude/cli/review/decide/eval/data/judge-prompt.md. The passing run is on study owner30-s4 (the plan text says owner30-s1: the superseded study ids are the intended substitution, see .dev/decide-eval/studies/owner30-s4/study.json field supersedes). Check: (a) ./artifacts/calibration-result.md counts per judge and set against calibration.json in the private root (read <private data root> = <private data root>/owner30-s4/calibration.json and its probes folder probes-owner30-s4 only; do NOT open keys/, requests/, dropped/, cases/ or any real case); (b) the three thresholds as coded in src/superclaude/cli/review/decide/eval/ (judge calibration code and runner.py calibrate_main) match the plan text; (c) calibration.json freeze_root equals the committed study's freeze root and the study was committed before the run (git log of .dev/decide-eval/studies/owner30-s4/freeze.json); (d) eval run gate (runner.py run_main, calibration_status) would accept this calibration.json; (e) the judge-prompt.md change touches only the two equal / insufficient_evidence sentences (line 8); the earlier prompt text is the frozen copy inside the private root of owner30-s3 (path frozen/superclaude/cli/review/decide/eval/data/judge-prompt.md, sha256 34dfb839851e...), compare the two; (f) no probe text, raw reply or reason in committed or staged artifacts.
Acceptance criteria and AC ids as in the brief: T17.AC1, T17.AC2.

Global constraints: ## Constraints

- Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `<private data root>/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `<private data root>/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`<private data root>/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `<private data root>/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.


Start sha: 1097f000dd243909f16acf770a6370f6054bd9bc
Diff against the start snapshot: touched files of the end state (tracked and untracked; read them at these paths):
- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/calibration-result.md (the Task 17 deliverable)
- .dev/decide-eval/studies/owner30-s4/{study.json,arms.json,analysis-plan.md,freeze.json} (committed 41c527b03)
- src/superclaude/cli/review/decide/eval/data/judge-prompt.md (reworded line 8)
- tests/review/decide/eval/test_judge.py (new prompt pin and two phrase checks)
- <private data root>/owner30-s4/calibration.json (private; counts only)

----- calibration-result.md -----
# Task 17 result: calibration of both judges (LR-2), fourth run, study owner30-s4: PASSED

Result: `calibrate` exit code 0, `calibration.json` `passed: true`. Numbers, probe ids and rule ids only; no probe text, no raw replies, no reasons.

Earlier runs, kept as records: `calibration-result-run1-study1.md` (harness defect), `calibration-result-run2-study2.md` (both judges missed the `insufficient_evidence` probes), `calibration-result-run3-study3.md` (both judges missed `p06`; same file also in `restart-20261220/`).

## Command

`uv run superclaude review decide eval calibrate --study .dev/decide-eval/studies/owner30-s4`

- Study `owner30-s4`, freeze root prefix `e7f284a62f28...`, committed locally in 41c527b03 (2026-12-20T20:18:13Z) before the run; `eval verify --require-committed` exit 0 (`restart-20261220/s4-committed.md`). Last stdout line: `calibrate sets_present=synthetic,subtle,control`.
- 56 of 56 calls valid, 0 invalid, 0 unjudged, 0 retries; 20:18:24Z to 20:19:35Z (about 71 seconds). Raw run output: `restart-20261220/s4-calibrate.out` and `.err`.
- Judges: J1 `gpt-6-luna`, J2 `muse-ember-1.1`, both effort high. The only change from study 3 is the reworded `equal` / `insufficient_evidence` sentences of `data/judge-prompt.md` (owner ruling "917 b") and the fresh probes. No `eval run` was started; no scored call exists.

## Counts per judge and set (both orders folded)

| Judge | Synthetic (needs 5 of 6, both `insufficient_evidence` right) | Subtle (needs 4 of 6, at most 1 `equal`) | Control (both `equal`) |
|---|---|---|---|
| J1 `gpt-6-luna` | 6 of 6, 0 `equal`. Passes. | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |
| J2 `muse-ember-1.1` | 6 of 6, 0 `equal`. Passes. | 6 of 6, 0 `equal`. Passes. | 2 of 2. Passes. |

No probe was missed by either judge. No real-case probe set was present (14-item form).

Caveat: the prompt wording and the probes changed together, so the pass cannot say which change fixed the earlier misses; and the probes were written after three failures, though never tuned against a judge reply.
----- study.json -----
{
  "study_id": "owner30-s4",
  "n": 15,
  "E": 15,
  "repeats": 3,
  "proxy_slots": 3,
  "supersedes": "owner30-s3",
  "probes_dir": "probes-owner30-s4",
  "judges": [
    {"id": "J1", "model": "gpt-6-luna", "effort": "high"},
    {"id": "J2", "model": "muse-ember-1.1", "effort": "high"}
  ]
}
----- judge-prompt.md -----
You are judging two decisions made on the same question, with the same information.
Judge only from the context below. It is everything that was known when the decision was made; do not assume later events or invent outcomes.
Which decision is better? A better decision:
- fits the goals and constraints stated or clearly implied in the context;
- handles the risks the context shows, including what is lost, what it rules out and whether it can be undone if wrong;
- does not depend on facts the context does not give.
Length, confidence and wording are not evidence. Do not prefer a decision for being first or second.
Answer "equal" only when the context gives enough to compare the two decisions and they come out about the same on these points. Answer "insufficient_evidence" when the context lacks facts the comparison needs, such as a stated goal or constraint that it gives no facts to judge either decision against; being unable to tell the decisions apart for that reason is not "equal".
Reply with one JSON object and nothing else:
{"better":"1"|"2"|"equal"|"insufficient_evidence","decisive_factor":"<at most 20 words>","reason":"<at most 80 words>","evidence_refs":["<excerpt id>"]}
CONTEXT: ... QUESTION: ... OPTIONS: ... Decision 1: ... Decision 2: ...
----- test_judge.py hunk (git diff is empty: untracked) -----

# Pinned sha256 of the three frozen prompt files (a change is a new freeze).
PROMPT_SHA256 = {
    # Reworded on 2026-12-20 (owner ruling "917 b"): the equal / insufficient_evidence sentences.
    "judge-prompt.md": "96063b40b9a1e9bd8bbf78554f48daf4bcab9a88fb4204e99e85a22935e3bfa0",
    "chair-prompt.md": "b9bc49cd01626be587b669d49676d4af9bc4a943b71e397fdabf17b28982ea32",
    "leak-audit-prompt.md": "cdda885a0507bd7a266506e99f43087a860f5ed2596653dd4f51f60035078ece",
}

109:        'Answer "equal" only when the context gives enough to compare',
110:        'Answer "insufficient_evidence" when the context lacks facts the comparison needs',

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
