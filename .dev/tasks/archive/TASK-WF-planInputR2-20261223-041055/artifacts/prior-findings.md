```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.67
citations_total: 75
citations_revalidated: 75
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: a second independent check of the rebuilt plan for the four-way test of the related-issue check (issue 1104), before anything is built.
What each answer does: No answer needed. The listed problems are repaired in the plan before it is shown.
Risks: without the 6 blocking repairs a substitute model could be scored as the panel, and the 1,000-issue result could be read as a harder test than it is.

## Coverage

All 8 numbered requirements are named on a task (coverage_pct 1.0). With 42 further requirement sentences the word-matching figure is 0.8; the 10 unmatched sentences are covered in other words or by the findings below.

| Requirement | Tasks | Method |
|---|---|---|
| REQ-1104001 | 4, 10, 11 | exact |
| REQ-1104002 | 1, 5, 9 | exact |
| REQ-1104003 | 5, 9, 10 | exact |
| REQ-1104004 | 1, 3, 8, 10 | exact |
| REQ-1104005 | 6 | exact |
| REQ-1104006 | 2, 7 | exact |
| REQ-1104007 | 9, 10 | exact |
| REQ-1104008 | 2, 5, 11 | exact |

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | "Only these paths: `.dev/issues/1104/research/**` and the new test file `tests/skills/test_issue_research_runner.py`." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:13 | task 2 |
| INF-002 | "No GitHub write. No new dependency." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:13 | none |
| INF-003 | "`research/data/` (fetched and extracted issue text and model replies; holds its own `.gitignore` with `*`, so no issue body is ever committed)." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:15 | task 1 |
| INF-004 | "check the archive tar hash, extract the 963 `candidates.json`, `prepare.py`, `results.json`; read IronClaude issues (reuse `fetch_candidates.read_issues`); read distractors" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:21 | task 1 |
| INF-005 | "candidate hold-out pairs from explicit body markers (duplicate of, overlaps, covered by, supersedes); prints numbers only" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:22 | task 3 |
| INF-006 | "one trivial call per requested model and one synthetic Jev question; records served model ids and that usage fields are present" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:23 | task 2 |
| INF-007 | "two independent Bash-free readers per candidate pair; a pair enters the hold-out only when both say yes" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:24 | task 3 |
| INF-008 | "writes `freeze.json`: sha256 of run.py, score.py, manifest.json, prompts, agent text, every case file, the panel resolution; refuses to overwrite" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:25 | task 4 |
| INF-009 | "runs one arm on one set; refuses when any frozen hash differs; resumable per pair; never overwrites a finished record" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:26 | task 4 |
| INF-010 | "re-checks hashes, completeness, measured/projected separation, no secret-like text and no issue body in committed files" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:28 | task 10 |
| INF-011 | "new pairs (target 20 to 30; report the real count, never pad)" | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:33 | none |
| INF-012 | "NEVER read from `SuperClaude-Org/SuperClaude_Framework` (repo rule: no interaction with upstream); the runner refuses that repository name." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:34 | none |
| INF-013 | "Measured: all four arms on `s0`, `holdout`, `s1k`." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:35 | task 9 |
| INF-014 | "A seat that cannot be served or whose served model is unknown is recorded as unavailable, never as a miss or zero." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:41 | task 8 |
| INF-015 | "Flag at probability >= 0.3 (fixed before freeze, not tuned)." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:42 | task 7 |
| INF-016 | "Spend is bounded: the runner stops before the Jev list-price estimate ($0.042 per million input tokens) passes 5 USD, inside the owner's 50 USD cap." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:42 | task 7 |
| INF-017 | "This differs from production, where the judge is a subagent: state it in the report." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:46 | none |
| INF-018 | "`probe` must confirm the fields before `freeze`; if a field is missing the arm is blocked, not guessed." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:46 | none |
| INF-019 | "A candidate passes overall only if it passes every set it was measured on. An arm with missing or failed records on a set cannot pass it." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:52 | task 9 |
| INF-020 | "arms run one after another, concurrency is fixed in the manifest (8 parallel calls) and recorded." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:53 | none |
| INF-021 | "After `freeze`, any change to scorer, arms or cases means a new freeze in a new results folder and a rerun. Old records are never rescored under a new rule." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:54 | none |
| INF-022 | "The runner reads them from the environment, never prints or saves a value, and prints only which names are missing." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:58 | task 2 |
| INF-023 | "Regression gate: `uv run pytest tests/skills/ -q`, `uv run pytest -q`, `make lint`, `make verify-sync`." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:64 | task 11 |
| INF-024 | "The branch must be updated to it before `freeze`, so the frozen commit is current." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:68 | task 11 |
| INF-025 | "the hold-out, distractors and freeze add to it. Say the new figure." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:69 | task 10 |
| INF-026 | "Pass, fail and ranking use `s0`, `holdout` and `s1k` only. A candidate passes overall only if it passes all three. Ranking adds input tokens, then time, over those three sets. `s10k` is reported and never decides." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:89 | task 9 |
| INF-027 | "A set gives no pass or fail when any `baseline` record on it is failed, missing or unavailable, or when the baseline found no target on it." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:90 | task 9 |
| INF-028 | "An `unavailable` candidate record counts like a failed one." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:91 | task 7 |
| INF-029 | "A record is finished when it succeeded, or when a reply was still invalid after the one allowed retry. A network, gateway or timeout failure is not finished: a rerun of the same command retries it and keeps the tokens of every attempt." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:95 | task 4 |
| INF-030 | "Every freeze has a unique id (UTC time plus a short hash). `freeze --replace` keeps the old file as `freeze-<old id>.json` and writes a new one; without `--replace` a second freeze is refused." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:96 | task 4 |
| INF-031 | "`probe` records pass or fail per arm, with the usage fields seen. A failed `baseline` probe stops `freeze`. A failed candidate arm is frozen as blocked, `measure` refuses it, and the report names it as a blocker; the other arms go on." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:100 | none |
| INF-032 | "`probe` proves that the supplied agent text is the one that runs: an agent supplied with `--agents` tells the model to answer with a marker word, and the reply must hold it." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:101 | task 2 |
| INF-033 | "`probe` records the served model id for each requested id. Every call sets the model itself. A later call served by a different id gives an `unavailable` record." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:102 | task 2 |
| INF-034 | "The branch holds the current head of `origin/integration` before `probe`, not only before `freeze`, because `probe` saves the panel seats." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:103 | none |
| INF-035 | "Jev token counts come only from the usage figures of its replies. A reply without them gives an `unavailable` record; an estimate is never stored as a measured count." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:107 | task 7 |
| INF-036 | "The 5 USD limit adds an estimate for every request sent, kept in one running total over all freezes, apart from the reported usage." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:108 | task 7 |
| INF-037 | "Claude child processes get `JEV_API_KEY` and `JEV_API_URL` as empty values." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:109 | task 2 |
| INF-038 | "`prepare` writes `research/data/.gitignore` (content `*`) on every run, before it writes any other data." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:113 | task 1 |
| INF-039 | "Distractors are read from open and closed issues. When too few are left, `prepare` stops and prints the count." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:114 | task 1 |
| INF-040 | "For a word-ranking pair whose target falls outside the lists, the union is still screened and judged, and those tokens count." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:115 | task 6 |
| INF-041 | "The runbook says that committing `research/` (never `data/`) needs the coordinator's go." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:116 | task 11 |
| INF-042 | "`run.py` loads `score.py` by file path, because `python -I` does not put the script folder on the import path." | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:117 | none |

## Findings (gap registry)

6 blocking, 6 medium, 1 note. Best-practice compliance grade: 4 of 5.

| Id | Grade | Task | Defect | Plan change | Citation |
|---|---|---|---|---|---|
| M-01 | Blocking (Decision) | 2, 8 | `probe` accepts a substitute model, or one model behind two panel seats | `probe` fails the panel arm when a seat is served by a model other than the one requested (compared after the gateway name is mapped) or two seats share a served model; tier names used by other arms are recorded as served | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:56; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:41 |
| M-02 | Blocking (Decision) | 2 | A probe reply without usage counts or served model does not fail the arm | `probe` fails an arm when any of the four usage counts or the served model is missing, with a test | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:56; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:63; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:46 |
| M-03 | Blocking (Decision) | 9 | No projected 10,000-issue row for the Review Panel | Add a panel row marked `projected`: the current check's projection times the number of seats | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:181; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:35 |
| M-04 | Blocking (Decision) | 3 | A network, gateway or timeout failure while labelling can drop a hold-out pair for good | Such a failure records no verdict; a rerun of `label` asks that reader again | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:80; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:95 |
| M-05 | Blocking (Decision) | 11 | The unchanged-code check compares against the moved integration branch and fails on correct work | Use `git status --short -- src/superclaude` and `git diff origin/integration...HEAD -- src/superclaude`; both print nothing | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:224; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:68 |
| M-06 | Blocking (Decision) | 10, 11 | In the 1,000-issue set the parts of 100 that hold the small set are unchanged, except that the last one gains about 19 filler issues, and nothing says so | The report and runbook state that for the current check and the panel a target in a full part is read in the same part as in the small set (one in the last part gains about 19 filler issues), so `s1k` mostly measures added cost, added flags and ranking competition, not a harder screen | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:36; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:109; src/superclaude/skills/sc-issue-protocol/scripts/fetch_candidates.py:155 |
| M-07 | Medium: | 8 | No mapping from panel seat names to the model ids requested | Request each seat through its gateway model id, saved in the resolution; `probe` tests it | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:163; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:41 |
| M-08 | Medium: | 9 | Unclear whether failed-attempt tokens count in the ranking | Ranking counts only the attempts that produced a finished record; failed-attempt tokens are shown apart | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:181; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:95 |
| M-09 | Medium: | 2 | The panel environment is not named, so Claude stand-ins can be chosen | `probe` passes `--env gateway` to the panel resolve | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:56; src/superclaude/cli/review/panel.py:505 |
| M-10 | Medium: | 4, 5 | Installed rule file, template and user settings used by calls are not frozen | `freeze` also hashes the installed copies and the user settings file (hashes only) | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:92; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:109; src/superclaude/agents/issue-judge-t2.md:25 |
| M-11 | Medium: | 4 | `comment_scan.py` is not frozen | Add it to the freeze list | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:92; src/superclaude/skills/sc-issue-protocol/scripts/validate_related_issues.py:54 |
| M-12 | Medium: | 10 | The served-model check reads only Claude's own output | State the limit in the report | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/TASK-WF-planInputR2-20261223-035838.md:54; src/superclaude/cli/review/decide/eval/evidence.py:20 |
| M-13 | Note: | review | The review's extracted requirement list is incomplete | No plan change | .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:32; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:39; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:40; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:50; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:51; .dev/tasks/to-do/TASK-WF-planInputR2-20261223-035838/source.md:62 |

## How this was checked

Two read-only reviewers on different models, each calibrated blind (0.76 and 0.74), then two advocates, one rebuttal and fault probe (agreement 0.82; the two splits, on M-04 and M-05, went to the two advocates). Not checked: any live model or Jev call, and the contents of the newer integration branch.
