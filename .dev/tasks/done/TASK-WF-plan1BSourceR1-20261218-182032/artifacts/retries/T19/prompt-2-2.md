41c527b03c9a56a7f0f5b89cc16a0434f37121ac
Review one task for spec compliance.

Task brief: ## Task 19: Judge, score and report study 1

Depends on: Task 5, Task 17, Task 18

Run `uv run superclaude review decide eval judge --study .dev/decide-eval/studies/owner30-s1` (judge calls bounded by 4 times the sum over cases of C(m_c, 2) as computed at freeze: 156 when the 16 cases hold 6 two-option, 9 three-option and 1 four-option case), `eval audit --study <private data root>/owner30-s1` (the 6-word search of every arm and judge prompt must find nothing), then `eval score --study .dev/decide-eval/studies/owner30-s1 --isolation-ok` (written once; the flag is passed only because `./artifacts/lr0-smoke.md` states the isolation verdict as confirmed and `./artifacts/pilot-mechanics.md` shows `eval audit` clean; otherwise the task ends with one `DECISION NEEDED:` line and does not score) and `eval report --study <private data root>/owner30-s1 --public-dir .dev/decide-eval/studies/owner30-s1` [R2-F2] (`score` wrote `scores/scores.json` into that committed folder; `report` reads the public scores from `--public-dir` and writes `report-public.md` there). Stage them and run `eval leak-guard --study <private data root>/owner30-s1` [R2-M5] on the staged diff before any commit. This is the Phase 2 deliverable; the per-case summaries `summary-<arm_id>.md` stay in the private root and are shown to the owner in chat only, never posted. Write `./artifacts/study1-outcome.md` with the pre-registered comparison outcomes (primary `panel-small3` against `v0-t1b`; secondary `panel-small2` against `v0-t1b`, `panel-small3` against `v0-t3`, `panel-small2` against `v0-t3`; `panel-wonsol` reported without an offload outcome), each with its interval and minimum split, using only the outcome words the plan allows, and a sentence stating that the study ran on n cases (n the surviving count, 16 when none was dropped) with the weekly cap waived.

Acceptance criteria:
- `.dev/decide-eval/studies/owner30-s1/scores/scores.json` and `report-public.md` exist, contain no case text, the isolation entry of `scores.json` is true, `report-public.md` holds the limits text of the study's n (the n = 16 text of Task 5 when 16 cases survived, else the text of Task 14) under its n heading; `eval leak-guard` exits 0 on their staged diff; `eval audit` exits 0; a second `eval score` exits 1 `E-ALREADY-SCORED`.
- `./artifacts/study1-outcome.md` gives for every pre-registered comparison one of BETTER, WORSE, NOT SHOWN WORSE, LEANS WORSE, NO VERDICT or UNINFORMATIVE with k+, k-, the sign-test p, the Clopper-Pearson interval, the minimum split and the line "Not an equivalence result; offloading is the owner's call."; the word "equivalent" does not appear.
Notes for the reviewer (facts of this run; verify them, do not trust them): the study is owner30-s4 in place of the plan's owner30-s1 (T17 Ruling line of progress.md); n = 15 not 16 (case c16 dropped in Task 14), so the plan's 156-call bound and 16-case text read as the study's own numbers: the judge bound of study s4 is 152 (analysis-plan.md) and the n = 15 limits text applies. The T18 Ruling line records a scoped acceptance on Task 18. Check: (a) .dev/decide-eval/studies/owner30-s4/scores/scores.json and report-public.md exist, hold no case text, scores.json gates.isolation_ok is true, report-public.md holds the n = 15 limits text under its n heading (compare with src/superclaude/cli/review/decide/eval/data/limits-text-n15.md); (b) ./artifacts/restart-20261220/s4-audit.log (exit 0, 641 files, 0 hits), s4-leak-guard-t19.log (exit 0), s4-score.log (score exit 0, second score exit 1 E-ALREADY-SCORED); (c) ./artifacts/study1-outcome.md: for each of the four pre-registered comparisons and panel-wonsol the outcome word, k+, k-, sign-test p, Clopper-Pearson interval, minimum split, against report-public.md; only allowed outcome words; the exact line 'Not an equivalence result; offloading is the owner's call.'; the word 'equivalent' absent (grep); the sentence that the study ran on n cases with the weekly cap waived; (d) judge calls: 56, bound 152, in ./artifacts/restart-20261220/s4-judge.err (end lines) and the private run state; (e) the private summaries summary-<arm>.md stay in the private root and are not staged (git diff --cached --name-only); (f) the leak-guard and audit caveat that owner words under 6 words cannot be audited is disclosed. Do NOT open keys/, requests/, dropped/, cases/ or any summary-*.md or report.md in the private root; do not print any model reply or reason.
AC ids (in the order of the Acceptance criteria list): see the Acceptance criteria above (T19.AC1, T19.AC2, ...).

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


Start sha: 41c527b03c9a56a7f0f5b89cc16a0434f37121ac
Diff against the start snapshot: ----- .dev/decide-eval/studies/owner30-s4/scores/scores.json -----
diff --git a/.dev/decide-eval/studies/owner30-s4/scores/scores.json b/.dev/decide-eval/studies/owner30-s4/scores/scores.json
new file mode 100644
index 000000000..29a70b49d
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s4/scores/scores.json
@@ -0,0 +1,946 @@
+{
+  "E": 15,
+  "arms": [
+    {
+      "agreement": {
+        "mean": 0.622222,
+        "per_repeat": [
+          {
+            "hi": 0.848237,
+            "k": 10,
+            "lo": 0.417135,
+            "n": 15,
+            "repeat": 1,
+            "value": 0.666667
+          },
+          {
+            "hi": 0.848237,
+            "k": 10,
+            "lo": 0.417135,
+            "n": 15,
+            "repeat": 2,
+            "value": 0.666667
+          },
+          {
+            "hi": 0.751905,
+            "k": 8,
+            "lo": 0.30117,
+            "n": 15,
+            "repeat": 3,
+            "value": 0.533333
+          }
+        ],
+        "with_recommendation": {
+          "hi": 0.804713,
+          "k": 31,
+          "lo": 0.543352,
+          "n": 45,
+          "value": 0.688889
+        }
+      },
+      "arm_id": "v0-t1b",
+      "bwe": {
+        "b": 6,
+        "differing": 15,
+        "e": 3,
+        "per_repeat": [
+          {
+            "b": 2,
+            "differing": 5,
+            "e": 1,
+            "rates": null,
+            "repeat": 1,
+            "u": 2,
+            "w": 0
+          },
+          {
+            "b": 2,
+            "differing": 5,
+            "e": 1,
+            "rates": null,
+            "repeat": 2,
+            "u": 2,
+            "w": 0
+          },
+          {
+            "b": 2,
+            "differing": 5,
+            "e": 1,
+            "rates": null,
+            "repeat": 3,
+            "u": 2,
+            "w": 0
+          }
+        ],
+        "u": 6,
+        "w": 0
+      },
+      "failed": 2,
+      "invalid": {
+        "calls": 0,
+        "cases": 0,
+        "substitution_rate": 0.0,
+        "timeouts": 0
+      },
+      "q": {
+        "boot_hi": 1.0,
+        "boot_lo": 0.871795,
+        "per_repeat": [
+          {
+            "hi": 1.0,
+            "k": 13,
+            "lo": 0.771905,
+            "n": 13,
+            "repeat": 1,
+            "value": 1.0
+          },
+          {
+            "hi": 1.0,
+            "k": 13,
+            "lo": 0.771905,
+            "n": 13,
+            "repeat": 2,
+            "value": 1.0
+          },
+          {
+            "hi": 0.956742,
+            "k": 11,
+            "lo": 0.577654,
+            "n": 13,
+            "repeat": 3,
+            "value": 0.846154
+          }
+        ],
+        "unknown_hi": 0.955556,
+        "unknown_lo": 0.822222,
+        "value": 0.948718
+      },
+      "seconds_per_case": 4.830133,
+      "stability": {
+        "all_agree_cases": 13,
+        "all_agree_share": 0.866667,
+        "range_exceeds_flag": false,
+        "repeat_max": 0.666667,
+        "repeat_min": 0.533333,
+        "repeat_range": 0.133334
+      },
+      "tokens_per_case": 539.777778,
+      "valid_cases": 15
+    },
+    {
+      "agreement": {
+        "mean": 0.644445,
+        "per_repeat": [
+          {
+            "hi": 0.801755,
+            "k": 9,
+            "lo": 0.357468,
+            "n": 15,
+            "repeat": 1,
+            "value": 0.6
+          },
+          {
+            "hi": 0.848237,
+            "k": 10,
+            "lo": 0.417135,
+            "n": 15,
+            "repeat": 2,
+            "value": 0.666667
+          },
+          {
+            "hi": 0.848237,
+            "k": 10,
+            "lo": 0.417135,
+            "n": 15,
+            "repeat": 3,
+            "value": 0.666667
+          }
+        ],
+        "with_recommendation": {
+          "hi": 0.822699,
+          "k": 32,
+          "lo": 0.566315,
+          "n": 45,
+          "value": 0.711111
+        }
+      },
+      "arm_id": "v0-t3",
+      "bwe": {
+        "b": 10,
+        "differing": 16,
+        "e": 2,
+        "per_repeat": [
+          {
+            "b": 4,
+            "differing": 6,
+            "e": 1,
+            "rates": null,
+            "repeat": 1,
+            "u": 1,
+            "w": 0
+          },
+          {
+            "b": 3,
+            "differing": 5,
+            "e": 1,
+            "rates": null,
+            "repeat": 2,
+            "u": 1,
+            "w": 0
+          },
+          {
+            "b": 3,
+            "differing": 5,
+            "e": 0,
+            "rates": null,
+            "repeat": 3,
+            "u": 1,
+            "w": 1
+          }
+        ],
+        "u": 3,
+        "w": 1
+      },
+      "failed": 0,
+      "invalid": {
+        "calls": 0,
+        "cases": 0,
+        "substitution_rate": 0.0,
+        "timeouts": 0
+      },
+      "q": {
+        "boot_hi": 1.0,
+        "boot_lo": 0.928571,
+        "per_repeat": [
+          {
+            "hi": 1.0,
+            "k": 14,
+            "lo": 0.784689,
+            "n": 14,
+            "repeat": 1,
+            "value": 1.0
+          },
+          {
+            "hi": 1.0,
+            "k": 14,
+            "lo": 0.784689,
+            "n": 14,
+            "repeat": 2,
+            "value": 1.0
+          },
+          {
+            "hi": 0.987278,
+            "k": 13,
+            "lo": 0.685313,
+            "n": 14,
+            "repeat": 3,
+            "value": 0.928571
+          }
+        ],
+        "unknown_hi": 0.977778,
+        "unknown_lo": 0.911111,
+        "value": 0.97619
+      },
+      "seconds_per_case": 24.206067,
+      "stability": {
+        "all_agree_cases": 11,
+        "all_agree_share": 0.733333,
+        "range_exceeds_flag": false,
+        "repeat_max": 0.666667,
+        "repeat_min": 0.6,
+        "repeat_range": 0.066667
+      },
+      "tokens_per_case": 4186.066667,
+      "valid_cases": 15
+    },
+    {
+      "agreement": {
+        "mean": 0.511111,
+        "per_repeat": [
+          {
+            "hi": 0.69883,
+            "k": 7,
+            "lo": 0.248095,
+            "n": 15,
+            "repeat": 1,
+            "value": 0.466667
+          },
+          {
+            "hi": 0.751905,
+            "k": 8,
+            "lo": 0.30117,
+            "n": 15,
+            "repeat": 2,
+            "value": 0.533333
+          },
+          {
+            "hi": 0.751905,
+            "k": 8,
+            "lo": 0.30117,
+            "n": 15,
+            "repeat": 3,
+            "value": 0.533333
+          }
+        ],
+        "with_recommendation": {
+          "hi": 0.729751,
+          "k": 27,
+          "lo": 0.454519,
+          "n": 45,
+          "value": 0.6
+        }
+      },
+      "arm_id": "panel-wonsol",
+      "bwe": {
+        "b": 12,
+        "differing": 22,
+        "e": 3,
+        "per_repeat": [
+          {
+            "b": 4,
+            "differing": 8,
+            "e": 1,
+            "rates": null,
+            "repeat": 1,
+            "u": 3,
+            "w": 0
+          },
+          {
+            "b": 4,
+            "differing": 7,
+            "e": 1,
+            "rates": null,
+            "repeat": 2,
+            "u": 2,
+            "w": 0
+          },
+          {
+            "b": 4,
+            "differing": 7,
+            "e": 1,
+            "rates": null,
+            "repeat": 3,
+            "u": 2,
+            "w": 0
+          }
+        ],
+        "u": 7,
+        "w": 0
+      },
+      "failed": 0,
+      "invalid": {
+        "calls": 0,
+        "cases": 0,
+        "substitution_rate": 0.0,
+        "timeouts": 0
+      },
+      "q": {
+        "boot_hi": 1.0,
+        "boot_lo": 1.0,
+        "per_repeat": [
+          {
+            "hi": 1.0,
+            "k": 12,
+            "lo": 0.757506,
+            "n": 12,
+            "repeat": 1,
+            "value": 1.0
+          },
+          {
+            "hi": 1.0,
+            "k": 13,
+            "lo": 0.771905,
+            "n": 13,
+            "repeat": 2,
+            "value": 1.0
+          },
+          {
+            "hi": 1.0,
+            "k": 13,
+            "lo": 0.771905,
+            "n": 13,
+            "repeat": 3,
+            "value": 1.0
+          }
+        ],
+        "unknown_hi": 1.0,
+        "unknown_lo": 0.844444,
+        "value": 1.0
+      },
+      "seconds_per_case": 19.941978,
+      "stability": {
+        "all_agree_cases": 13,
+        "all_agree_share": 0.866667,
+        "range_exceeds_flag": false,
+        "repeat_max": 0.533333,
+        "repeat_min": 0.466667,
+        "repeat_range": 0.066666
+      },
+      "tokens_per_case": 10991.977778,
+      "valid_cases": 15
+    },
+    {
+      "agreement": {
+        "mean": 0.466667,
+        "per_repeat": [
+          {
+            "hi": 0.69883,
+            "k": 7,
+            "lo": 0.248095,
+            "n": 15,
+            "repeat": 1,
+            "value": 0.466667
+          },
+          {
+            "hi": 0.69883,
+            "k": 7,
+            "lo": 0.248095,
+            "n": 15,
+            "repeat": 2,
+            "value": 0.466667
+          },
+          {
+            "hi": 0.69883,
+            "k": 7,
+            "lo": 0.248095,
+            "n": 15,
+            "repeat": 3,
+            "value": 0.466667
+          }
+        ],
+        "with_recommendation": {
+          "hi": 0.670649,
+          "k": 24,
+          "lo": 0.390775,
+          "n": 45,
+          "value": 0.533333
+        }
+      },
+      "arm_id": "panel-small3",
+      "bwe": {
+        "b": 12,
+        "differing": 22,
+        "e": 3,
+        "per_repeat": [
+          {
+            "b": 4,
+            "differing": 6,
+            "e": 1,
+            "rates": null,
+            "repeat": 1,
+            "u": 1,
+            "w": 0
+          },
+          {
+            "b": 4,
+            "differing": 8,
+            "e": 1,
+            "rates": null,
+            "repeat": 2,
+            "u": 2,
+            "w": 1
+          },
+          {
+            "b": 4,
+            "differing": 8,
+            "e": 1,
+            "rates": null,
+            "repeat": 3,
+            "u": 2,
+            "w": 1
+          }
+        ],
+        "u": 5,
+        "w": 2
+      },
+      "failed": 2,
+      "invalid": {
+        "calls": 0,
+        "cases": 0,
+        "substitution_rate": 0.0,
+        "timeouts": 0
+      },
+      "q": {
+        "boot_hi": 1.0,
+        "boot_lo": 0.666667,
+        "per_repeat": [
+          {
+            "hi": 0.959906,
+            "k": 12,
+            "lo": 0.600586,
+            "n": 14,
+            "repeat": 1,
+            "value": 0.857143
+          },
+          {
+            "hi": 0.98629,
+            "k": 12,
+            "lo": 0.66686,
+            "n": 13,
+            "repeat": 2,
+            "value": 0.923077
+          },
+          {
+            "hi": 0.98629,
+            "k": 12,
+            "lo": 0.66686,
+            "n": 13,
+            "repeat": 3,
+            "value": 0.923077
+          }
+        ],
+        "unknown_hi": 0.911111,
+        "unknown_lo": 0.8,
+        "value": 0.857143
+      },
+      "seconds_per_case": 51.033067,
+      "stability": {
+        "all_agree_cases": 12,
+        "all_agree_share": 0.8,
+        "range_exceeds_flag": false,
+        "repeat_max": 0.466667,
+        "repeat_min": 0.466667,
+        "repeat_range": 0.0
+      },
+      "tokens_per_case": 9238.777778,
+      "valid_cases": 15
+    },
+    {
+      "agreement": {
+        "mean": 0.377778,
+        "per_repeat": [
+          {
+            "hi": 0.751905,
+            "k": 8,
+            "lo": 0.30117,
+            "n": 15,
+            "repeat": 1,
+            "value": 0.533333
+          },
+          {
+            "hi": 0.519504,
+            "k": 4,
+            "lo": 0.108975,
+            "n": 15,
+            "repeat": 2,
+            "value": 0.266667
+          },
+          {
+            "hi": 0.582865,
+            "k": 5,
+            "lo": 0.151763,
+            "n": 15,
+            "repeat": 3,
+            "value": 0.333333
+          }
+        ],
+        "with_recommendation": {
+          "hi": 0.566992,
+          "k": 19,
+          "lo": 0.289687,
+          "n": 45,
+          "value": 0.422222
+        }
+      },
+      "arm_id": "panel-small2",
+      "bwe": {
+        "b": 11,
+        "differing": 23,
+        "e": 3,
+        "per_repeat": [
+          {
+            "b": 4,
+            "differing": 7,
+            "e": 1,
+            "rates": null,
+            "repeat": 1,
+            "u": 1,
+            "w": 1
+          },
+          {
+            "b": 3,
+            "differing": 7,
+            "e": 1,
+            "rates": null,
+            "repeat": 2,
+            "u": 2,
+            "w": 1
+          },
+          {
+            "b": 4,
+            "differing": 9,
+            "e": 1,
+            "rates": null,
+            "repeat": 3,
+            "u": 3,
+            "w": 1
+          }
+        ],
+        "u": 6,
+        "w": 3
+      },
+      "failed": 5,
+      "invalid": {
+        "calls": 0,
+        "cases": 0,
+        "substitution_rate": 0.0,
+        "timeouts": 0
+      },
+      "q": {
+        "boot_hi": 0.928571,
+        "boot_lo": 0.642857,
+        "per_repeat": [
+          {
+            "hi": 0.987278,
+            "k": 13,
+            "lo": 0.685313,
+            "n": 14,
+            "repeat": 1,
+            "value": 0.928571
+          },
+          {
+            "hi": 0.822903,
+            "k": 8,
+            "lo": 0.355229,
+            "n": 13,
+            "repeat": 2,
+            "value": 0.615385
+          },
+          {
+            "hi": 0.953035,
+            "k": 10,
+            "lo": 0.551969,
+            "n": 12,
+            "repeat": 3,
+            "value": 0.833333
+          }
+        ],
+        "unknown_hi": 0.822222,
+        "unknown_lo": 0.688889,
+        "value": 0.809524
+      },
+      "seconds_per_case": 77.449778,
+      "stability": {
+        "all_agree_cases": 7,
+        "all_agree_share": 0.466667,
+        "range_exceeds_flag": true,
+        "repeat_max": 0.533333,
+        "repeat_min": 0.266667,
+        "repeat_range": 0.266666
+      },
+      "tokens_per_case": 11809.8,
+      "valid_cases": 15
+    }
+  ],
+  "comparisons": [
+    {
+      "both_failed_ties": 0,
+      "comparable": 15,
+      "comparable_needed": 14,
+      "coverage_line": "This outcome covers models served as requested",
+      "cp_hi": 0.881883,
+      "cp_lo": 0.118117,
+      "equal_share": 0.0,
+      "judged_equal_ties": 0,
+      "k_minus": 3,
+      "k_plus": 3,
+      "lines": [
+        "95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.118 to 0.882",
+        "Smallest split that would reach p < 0.05 at k+ + k- = 6: 6 to 0",
+        "NOT SHOWN WORSE. Not an equivalence result; offloading is the owner's call.",
+        "This outcome covers models served as requested"
+      ],
+      "mean_direct": {
+        "boot_hi": 0.288889,
+        "boot_lo": -0.133333,
+        "value": 0.066667
+      },
+      "min_split": [
+        6,
+        0
+      ],
+      "no_verdict_reasons": [],
+      "non_comparable": [],
+      "outcome": "NOT SHOWN WORSE",
+      "outcome_text": "NOT SHOWN WORSE. Not an equivalence result; offloading is the owner's call.",
+      "p_sign": 1.0,
+      "reading": null,
+      "required_pairs": 4,
+      "role": "primary",
+      "same_pick_ties": 34,
+      "unresolved_pairs": 0,
+      "unresolved_share": 0.0,
+      "worst_case": {
+        "as_k_minus": {
+          "k_minus": 3,
+          "k_plus": 3,
+          "outcome": "NOT SHOWN WORSE",
+          "p_sign": 1.0
+        },
+        "as_k_plus": {
+          "k_minus": 3,
+          "k_plus": 3,
+          "outcome": "NOT SHOWN WORSE",
+          "p_sign": 1.0
+        }
+      },
+      "x": "v0-t1b",
+      "y": "panel-small3"
+    },
+    {
+      "both_failed_ties": 0,
+      "comparable": 15,
+      "comparable_needed": 14,
+      "coverage_line": "This outcome covers models served as requested",
+      "cp_hi": 0.709579,
+      "cp_lo": 0.036693,
+      "equal_share": 0.0,
+      "judged_equal_ties": 0,
+      "k_minus": 5,
+      "k_plus": 2,
+      "lines": [
+        "95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.037 to 0.710",
+        "Smallest split that would reach p < 0.05 at k+ + k- = 7: 7 to 0",
+        "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+        "This outcome covers models served as requested"
+      ],
+      "mean_direct": {
+        "boot_hi": 0.222222,
+        "boot_lo": -0.244444,
+        "value": -0.022222
+      },
+      "min_split": [
+        7,
+        0
+      ],
+      "no_verdict_reasons": [
+        "2 of 6 required pairs unresolved"
+      ],
+      "non_comparable": [],
+      "outcome": "NO VERDICT",
+      "outcome_text": "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+      "p_sign": 0.453125,
+      "reading": null,
+      "required_pairs": 6,
+      "role": "secondary",
+      "same_pick_ties": 28,
+      "unresolved_pairs": 2,
+      "unresolved_share": 0.333333,
+      "worst_case": {
+        "as_k_minus": {
+          "k_minus": 5,
+          "k_plus": 2,
+          "outcome": "LEANS WORSE",
+          "p_sign": 0.453125
+        },
+        "as_k_plus": {
+          "k_minus": 5,
+          "k_plus": 2,
+          "outcome": "LEANS WORSE",
+          "p_sign": 0.453125
+        }
+      },
+      "x": "v0-t1b",
+      "y": "panel-small2"
+    },
+    {
+      "both_failed_ties": 0,
+      "comparable": 14,
+      "comparable_needed": 14,
+      "coverage_line": "This outcome covers models served as requested",
+      "cp_hi": 0.853367,
+      "cp_lo": 0.052745,
+      "equal_share": 0.333333,
+      "judged_equal_ties": 2,
+      "k_minus": 3,
+      "k_plus": 2,
+      "lines": [
+        "95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.053 to 0.853",
+        "Smallest split that would reach p < 0.05 at k+ + k- = 5: none (no split reaches it)",
+        "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+        "This outcome covers models served as requested"
+      ],
+      "mean_direct": {
+        "boot_hi": 0.071429,
+        "boot_lo": -0.119048,
+        "value": -0.02381
+      },
+      "min_split": null,
+      "no_verdict_reasons": [
+        "1 of 6 required pairs unresolved"
+      ],
+      "non_comparable": [
+        {
+          "case_id": "c08",
+          "reason": "0 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed"
+        }
+      ],
+      "outcome": "NO VERDICT",
+      "outcome_text": "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+      "p_sign": 1.0,
+      "reading": null,
+      "required_pairs": 6,
+      "role": "secondary",
+      "same_pick_ties": 35,
+      "unresolved_pairs": 1,
+      "unresolved_share": 0.166667,
+      "worst_case": {
+        "as_k_minus": {
+          "k_minus": 4,
+          "k_plus": 2,
+          "outcome": "LEANS WORSE",
+          "p_sign": 0.6875
+        },
+        "as_k_plus": {
+          "k_minus": 3,
+          "k_plus": 3,
+          "outcome": "NOT SHOWN WORSE",
+          "p_sign": 1.0
+        }
+      },
+      "x": "v0-t3",
+      "y": "panel-small3"
+    },
+    {
+      "both_failed_ties": 0,
+      "comparable": 14,
+      "comparable_needed": 14,
+      "coverage_line": "This outcome covers models served as requested",
+      "cp_hi": 0.650856,
+      "cp_lo": 0.031854,
+      "equal_share": 0.142857,
+      "judged_equal_ties": 1,
+      "k_minus": 6,
+      "k_plus": 2,
+      "lines": [
+        "95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.032 to 0.651",
+        "Smallest split that would reach p < 0.05 at k+ + k- = 8: 8 to 0",
+        "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+        "This outcome covers models served as requested"
+      ],
+      "mean_direct": {
+        "boot_hi": 0.02381,
+        "boot_lo": -0.261905,
+        "value": -0.119048
+      },
+      "min_split": [
+        8,
+        0
+      ],
+      "no_verdict_reasons": [
+        "2 of 7 required pairs unresolved"
+      ],
+      "non_comparable": [
+        {
+          "case_id": "c08",
+          "reason": "1 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed"
+        }
+      ],
+      "outcome": "NO VERDICT",
+      "outcome_text": "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+      "p_sign": 0.289062,
+      "reading": null,
+      "required_pairs": 7,
+      "role": "secondary",
+      "same_pick_ties": 32,
+      "unresolved_pairs": 2,
+      "unresolved_share": 0.285714,
+      "worst_case": {
+        "as_k_minus": {
+          "k_minus": 7,
+          "k_plus": 2,
+          "outcome": "LEANS WORSE",
+          "p_sign": 0.179688
+        },
+        "as_k_plus": {
+          "k_minus": 6,
+          "k_plus": 3,
+          "outcome": "LEANS WORSE",
+          "p_sign": 0.507812
+        }
+      },
+      "x": "v0-t3",
+      "y": "panel-small2"
+    },
+    {
+      "both_failed_ties": 0,
+      "comparable": 14,
+      "comparable_needed": 14,
+      "coverage_line": "This outcome covers models served as requested",
+      "cp_hi": 0.993691,
+      "cp_lo": 0.19412,
+      "equal_share": 0.2,
+      "judged_equal_ties": 1,
+      "k_minus": 1,
+      "k_plus": 3,
+      "lines": [
+        "95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.194 to 0.994",
+        "Smallest split that would reach p < 0.05 at k+ + k- = 4: none (no split reaches it)",
+        "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+        "This outcome covers models served as requested"
+      ],
+      "mean_direct": {
+        "boot_hi": 0.309524,
+        "boot_lo": -0.02381,
+        "value": 0.119048
+      },
+      "min_split": null,
+      "no_verdict_reasons": [
+        "1 of 5 required pairs unresolved"
+      ],
+      "non_comparable": [
+        {
+          "case_id": "c08",
+          "reason": "0 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed"
+        }
+      ],
+      "outcome": "NO VERDICT",
+      "outcome_text": "NO VERDICT. Not an equivalence result; offloading is the owner's call.",
+      "p_sign": 0.625,
+      "reading": "panel-vs-model",
+      "required_pairs": 5,
+      "role": "secondary",
+      "same_pick_ties": 34,
+      "unresolved_pairs": 1,
+      "unresolved_share": 0.2,
+      "worst_case": {
+        "as_k_minus": {
+          "k_minus": 2,
+          "k_plus": 3,
+          "outcome": "UNINFORMATIVE",
+          "p_sign": 1.0
+        },
+        "as_k_plus": {
+          "k_minus": 1,
+          "k_plus": 4,
+          "outcome": "UNINFORMATIVE",
+          "p_sign": 0.375
+        }
+      },
+      "x": "v0-t1b",
+      "y": "v0-t3"
+    }
+  ],
+  "freeze_root": "e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22",
+  "gates": {
+    "calibration_passed": true,
+    "isolation_ok": true
+  },
+  "judges": {
+    "J1": {
+      "equal_share": 0.0,
+      "flip_rate": 0.0
+    },
+    "J2": {
+      "equal_share": 0.142857,
+      "flip_rate": 0.2
+    },
+    "combined_equal_share": 0.142857,
+    "split_rate": 0.142857
+  },
+  "n": 15,
+  "pilot": false,
+  "schema": "decide-eval-scores/2",
+  "scored_at": "2026-12-21T18:17:58Z",
+  "study_id": "owner30-s4"
+}
----- .dev/decide-eval/studies/owner30-s4/report-public.md -----
diff --git a/.dev/decide-eval/studies/owner30-s4/report-public.md b/.dev/decide-eval/studies/owner30-s4/report-public.md
new file mode 100644
index 000000000..89d007dfe
--- /dev/null
+++ b/.dev/decide-eval/studies/owner30-s4/report-public.md
@@ -0,0 +1,252 @@
+# Decide eval report (public)
+
+freeze_root: e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22
+study_id: owner30-s4
+scored_at: 2026-12-21T18:17:58Z
+Cases (n): 15; eligible cases (E): 15
+Judge calibration passed: yes; isolation ok: yes
+
+## What the eval can and cannot show at n = 15
+
+**It can show:**
+- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
+- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
+- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
+- Stability: how often an arm's three repeats agree.
+
+**It cannot show:**
+- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 15 is about ±0.23 at 8 of 15 (0.30 to 0.75) and the interval for 10 of 15 is 0.42 to 0.85; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
+- That a judge's "better" is truly better. Two small judges are a signal, checked by probes and by the `later_reversed` cases, not ground truth; Zheng et al. put a strong judge's agreement with humans at about 80 percent (research-deep, finding 2).
+- Truth: the owner may have been wrong; agreement is a parity measure, and "better or worse" is one judge pair's opinion. The two judges' agreement and flip rates are reported so the reader can weigh it.
+- Whether a decision turned out well later: the judge sees only pre-cutoff context, so it judges the decision on what was known (ex ante), by design, to avoid hindsight.
+- Context gathering. Arms receive the context inlined (FR-A-050); in real use v0 and the pipeline must find their own sources. The eval measures deciding from given evidence, not collecting it.
+- Generality beyond this owner and this repository, or beyond decisions that were documented before they were made (outside-information cases are excluded, E7).
+- Small differences in tokens or time as a cost of quality: they are reported, not weighed.
+- Batched use: every eval request holds one decision, while real runs send 5 to 40.
+- Shared judge errors: one cached verdict serves every arm that chose the same options, so arms share judge mistakes by design and results are not independent samples of judge noise.
+- The write-up: the judge compares the picks as option texts, not the rationales.
+- Serving as deployed: substituted calls are INVALID, so an outcome covers models served as requested (each arm's substitution rate is printed).
+- Interactive v0: the eval runs v0 fresh and tool-free on pasted context, while interactive v0 gathers its own (FR-A-019).
+
+**Too small to call:** any per-arm rate difference under about 0.20 (3 cases of 15); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above. At n = 15 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 15, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2 and 12-3.
+
+### Minimum significant split of each comparison
+
+- panel-small3 against v0-t1b: k+ + k- = 6; smallest split that reaches p < 0.05: 6 to 0
+- panel-small2 against v0-t1b: k+ + k- = 7; smallest split that reaches p < 0.05: 7 to 0
+- panel-small3 against v0-t3: k+ + k- = 5; smallest split that reaches p < 0.05: none (no split reaches it)
+- panel-small2 against v0-t3: k+ + k- = 8; smallest split that reaches p < 0.05: 8 to 0
+- v0-t3 against v0-t1b: k+ + k- = 4; smallest split that reaches p < 0.05: none (no split reaches it)
+
+## Arms
+
+### Arm panel-small2
+
+- Valid cases: 15
+- Q (not-worse rate): 0.810; 95 percent bootstrap interval 0.643 to 0.929; bounds with every unknown counted as a failure and as a success: 0.689 to 0.822
+- Q per repeat (diagnostic): r1 13 of 14 (0.929, 95 percent Wilson interval 0.685 to 0.987); r2 8 of 13 (0.615, 95 percent Wilson interval 0.355 to 0.823); r3 10 of 12 (0.833, 95 percent Wilson interval 0.552 to 0.953)
+- Agreement with the owner: mean 0.378; r1 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752); r2 4 of 15 (0.267, 95 percent Wilson interval 0.109 to 0.520); r3 5 of 15 (0.333, 95 percent Wilson interval 0.152 to 0.583)
+- Differing calls: better 11, worse 3, equal 3, unknown 6 (differing 23)
+  - r1: better 4, worse 1, equal 1, unknown 1; counts only (fewer than 10 differing calls)
+  - r2: better 3, worse 1, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+  - r3: better 4, worse 1, equal 1, unknown 3; counts only (fewer than 10 differing calls)
+- Failed rows: 5
+- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
+- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
+- All repeats agree: 7 of 15 valid cases (share 0.467)
+- Stability range: per-repeat agreement 0.267 to 0.533 (range 0.267)
+  - The range exceeds 0.20 (3 cases): differences between this arm and any other below that size cannot be called.
+- Tokens per case: 11809.800; seconds per case: 77.450
+
+### Arm panel-small3
+
+- Valid cases: 15
+- Q (not-worse rate): 0.857; 95 percent bootstrap interval 0.667 to 1.000; bounds with every unknown counted as a failure and as a success: 0.800 to 0.911
+- Q per repeat (diagnostic): r1 12 of 14 (0.857, 95 percent Wilson interval 0.601 to 0.960); r2 12 of 13 (0.923, 95 percent Wilson interval 0.667 to 0.986); r3 12 of 13 (0.923, 95 percent Wilson interval 0.667 to 0.986)
+- Agreement with the owner: mean 0.467; r1 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699); r2 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699); r3 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699)
+- Differing calls: better 12, worse 2, equal 3, unknown 5 (differing 22)
+  - r1: better 4, worse 0, equal 1, unknown 1; counts only (fewer than 10 differing calls)
+  - r2: better 4, worse 1, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+  - r3: better 4, worse 1, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+- Failed rows: 2
+- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
+- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
+- All repeats agree: 12 of 15 valid cases (share 0.800)
+- Stability range: per-repeat agreement 0.467 to 0.467 (range 0.000)
+- Tokens per case: 9238.778; seconds per case: 51.033
+
+### Arm panel-wonsol
+
+- Valid cases: 15
+- Q (not-worse rate): 1.000; 95 percent bootstrap interval 1.000 to 1.000; bounds with every unknown counted as a failure and as a success: 0.844 to 1.000
+- Q per repeat (diagnostic): r1 12 of 12 (1.000, 95 percent Wilson interval 0.758 to 1.000); r2 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000); r3 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000)
+- Agreement with the owner: mean 0.511; r1 7 of 15 (0.467, 95 percent Wilson interval 0.248 to 0.699); r2 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752); r3 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752)
+- Differing calls: better 12, worse 0, equal 3, unknown 7 (differing 22)
+  - r1: better 4, worse 0, equal 1, unknown 3; counts only (fewer than 10 differing calls)
+  - r2: better 4, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+  - r3: better 4, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+- Failed rows: 0
+- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
+- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
+- All repeats agree: 13 of 15 valid cases (share 0.867)
+- Stability range: per-repeat agreement 0.467 to 0.533 (range 0.067)
+- Tokens per case: 10991.978; seconds per case: 19.942
+
+### Arm v0-t1b
+
+- Valid cases: 15
+- Q (not-worse rate): 0.949; 95 percent bootstrap interval 0.872 to 1.000; bounds with every unknown counted as a failure and as a success: 0.822 to 0.956
+- Q per repeat (diagnostic): r1 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000); r2 13 of 13 (1.000, 95 percent Wilson interval 0.772 to 1.000); r3 11 of 13 (0.846, 95 percent Wilson interval 0.578 to 0.957)
+- Agreement with the owner: mean 0.622; r1 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848); r2 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848); r3 8 of 15 (0.533, 95 percent Wilson interval 0.301 to 0.752)
+- Differing calls: better 6, worse 0, equal 3, unknown 6 (differing 15)
+  - r1: better 2, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+  - r2: better 2, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+  - r3: better 2, worse 0, equal 1, unknown 2; counts only (fewer than 10 differing calls)
+- Failed rows: 2
+- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
+- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
+- All repeats agree: 13 of 15 valid cases (share 0.867)
+- Stability range: per-repeat agreement 0.533 to 0.667 (range 0.133)
+- Tokens per case: 539.778; seconds per case: 4.830
+
+### Arm v0-t3
+
+- Valid cases: 15
+- Q (not-worse rate): 0.976; 95 percent bootstrap interval 0.929 to 1.000; bounds with every unknown counted as a failure and as a success: 0.911 to 0.978
+- Q per repeat (diagnostic): r1 14 of 14 (1.000, 95 percent Wilson interval 0.785 to 1.000); r2 14 of 14 (1.000, 95 percent Wilson interval 0.785 to 1.000); r3 13 of 14 (0.929, 95 percent Wilson interval 0.685 to 0.987)
+- Agreement with the owner: mean 0.644; r1 9 of 15 (0.600, 95 percent Wilson interval 0.357 to 0.802); r2 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848); r3 10 of 15 (0.667, 95 percent Wilson interval 0.417 to 0.848)
+- Differing calls: better 10, worse 1, equal 2, unknown 3 (differing 16)
+  - r1: better 4, worse 0, equal 1, unknown 1; counts only (fewer than 10 differing calls)
+  - r2: better 3, worse 0, equal 1, unknown 1; counts only (fewer than 10 differing calls)
+  - r3: better 3, worse 1, equal 0, unknown 1; counts only (fewer than 10 differing calls)
+- Failed rows: 0
+- INVALID: cases 0, calls 0, substitution rate 0.000, timeouts 0
+- Calls recorded: 45 (arm, case, repeat) cells, 45 valid, 0 INVALID
+- All repeats agree: 11 of 15 valid cases (share 0.733)
+- Stability range: per-repeat agreement 0.600 to 0.667 (range 0.067)
+- Tokens per case: 4186.067; seconds per case: 24.206
+
+## Comparisons
+
+### panel-small3 against v0-t1b (primary)
+
+- k+ = 3, k- = 3; exact two-sided sign test p = 1.000
+- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.118 to 0.882
+- Smallest split that would reach p < 0.05 at k+ + k- = 6: 6 to 0
+- NOT SHOWN WORSE. Not an equivalence result; offloading is the owner's call.
+- This outcome covers models served as requested
+- Mean direct score (a separate statistic): 0.067; paired bootstrap interval -0.133 to 0.289
+- Same-pick ties: 34
+- Judged-equal ties: 0
+- Both-failed ties: 0
+- Comparable cases: 15 (at least 14 needed); not comparable: 0
+- Unresolved pairs: 0 of 4 required (share 0.000); equal share of required pairs 0.000
+- Worst case, every non-comparable case counted as k-: NOT SHOWN WORSE (k+ 3, k- 3, p = 1.000)
+- Worst case, every non-comparable case counted as k+: NOT SHOWN WORSE (k+ 3, k- 3, p = 1.000)
+- panel-small3: substitution rate 0.000, timeouts 0
+- v0-t1b: substitution rate 0.000, timeouts 0
+
+### panel-small2 against v0-t1b (secondary)
+
+- k+ = 2, k- = 5; exact two-sided sign test p = 0.453
+- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.037 to 0.710
+- Smallest split that would reach p < 0.05 at k+ + k- = 7: 7 to 0
+- NO VERDICT. Not an equivalence result; offloading is the owner's call.
+- This outcome covers models served as requested
+- Mean direct score (a separate statistic): -0.022; paired bootstrap interval -0.244 to 0.222
+- Same-pick ties: 28
+- Judged-equal ties: 0
+- Both-failed ties: 0
+- Comparable cases: 15 (at least 14 needed); not comparable: 0
+- Unresolved pairs: 2 of 6 required (share 0.333); equal share of required pairs 0.000
+- Worst case, every non-comparable case counted as k-: LEANS WORSE (k+ 2, k- 5, p = 0.453)
+- Worst case, every non-comparable case counted as k+: LEANS WORSE (k+ 2, k- 5, p = 0.453)
+- NO VERDICT because: 2 of 6 required pairs unresolved
+- panel-small2: substitution rate 0.000, timeouts 0
+- v0-t1b: substitution rate 0.000, timeouts 0
+
+### panel-small3 against v0-t3 (secondary)
+
+- k+ = 2, k- = 3; exact two-sided sign test p = 1.000
+- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.053 to 0.853
+- Smallest split that would reach p < 0.05 at k+ + k- = 5: none (no split reaches it)
+- NO VERDICT. Not an equivalence result; offloading is the owner's call.
+- This outcome covers models served as requested
+- Mean direct score (a separate statistic): -0.024; paired bootstrap interval -0.119 to 0.071
+- Same-pick ties: 35
+- Judged-equal ties: 2
+- Both-failed ties: 0
+- Comparable cases: 14 (at least 14 needed); not comparable: 1
+  - c08: 0 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed
+- Unresolved pairs: 1 of 6 required (share 0.167); equal share of required pairs 0.333
+- Worst case, every non-comparable case counted as k-: LEANS WORSE (k+ 2, k- 4, p = 0.688)
+- Worst case, every non-comparable case counted as k+: NOT SHOWN WORSE (k+ 3, k- 3, p = 1.000)
+- NO VERDICT because: 1 of 6 required pairs unresolved
+- panel-small3: substitution rate 0.000, timeouts 0
+- v0-t3: substitution rate 0.000, timeouts 0
+
+### panel-small2 against v0-t3 (secondary)
+
+- k+ = 2, k- = 6; exact two-sided sign test p = 0.289
+- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.032 to 0.651
+- Smallest split that would reach p < 0.05 at k+ + k- = 8: 8 to 0
+- NO VERDICT. Not an equivalence result; offloading is the owner's call.
+- This outcome covers models served as requested
+- Mean direct score (a separate statistic): -0.119; paired bootstrap interval -0.262 to 0.024
+- Same-pick ties: 32
+- Judged-equal ties: 1
+- Both-failed ties: 0
+- Comparable cases: 14 (at least 14 needed); not comparable: 1
+  - c08: 1 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed
+- Unresolved pairs: 2 of 7 required (share 0.286); equal share of required pairs 0.143
+- Worst case, every non-comparable case counted as k-: LEANS WORSE (k+ 2, k- 7, p = 0.180)
+- Worst case, every non-comparable case counted as k+: LEANS WORSE (k+ 3, k- 6, p = 0.508)
+- NO VERDICT because: 2 of 7 required pairs unresolved
+- panel-small2: substitution rate 0.000, timeouts 0
+- v0-t3: substitution rate 0.000, timeouts 0
+
+### v0-t3 against v0-t1b (secondary; read as panel-vs-model)
+
+- k+ = 3, k- = 1; exact two-sided sign test p = 0.625
+- 95 percent Clopper-Pearson interval for k+/(k+ + k-): 0.194 to 0.994
+- Smallest split that would reach p < 0.05 at k+ + k- = 4: none (no split reaches it)
+- NO VERDICT. Not an equivalence result; offloading is the owner's call.
+- This outcome covers models served as requested
+- Mean direct score (a separate statistic): 0.119; paired bootstrap interval -0.024 to 0.310
+- Same-pick ties: 34
+- Judged-equal ties: 1
+- Both-failed ties: 0
+- Comparable cases: 14 (at least 14 needed); not comparable: 1
+  - c08: 0 resolved pair(s) among 3 repeat(s) valid in both arms; 2 needed
+- Unresolved pairs: 1 of 5 required (share 0.200); equal share of required pairs 0.200
+- Worst case, every non-comparable case counted as k-: UNINFORMATIVE (k+ 3, k- 2, p = 1.000)
+- Worst case, every non-comparable case counted as k+: UNINFORMATIVE (k+ 4, k- 1, p = 0.375)
+- NO VERDICT because: 1 of 5 required pairs unresolved
+- v0-t3: substitution rate 0.000, timeouts 0
+- v0-t1b: substitution rate 0.000, timeouts 0
+
+## Judges
+
+- J1: position-flip rate 0.000; equal share 0.000
+- J2: position-flip rate 0.200; equal share 0.143
+- Combined equal share: 0.143
+- Judges split: 0.143
+
+## The removed recommendation
+
+- The owner followed it in 13 of 15 cases that had one.
+- panel-small2 matched it: 19 of 45 (0.422, 95 percent Wilson interval 0.290 to 0.567)
+- panel-small3 matched it: 24 of 45 (0.533, 95 percent Wilson interval 0.391 to 0.671)
+- panel-wonsol matched it: 27 of 45 (0.600, 95 percent Wilson interval 0.455 to 0.730)
+- v0-t1b matched it: 31 of 45 (0.689, 95 percent Wilson interval 0.543 to 0.805)
+- v0-t3 matched it: 32 of 45 (0.711, 95 percent Wilson interval 0.566 to 0.823)
+
+## Cases the owner later reversed (reported separately)
+
+- panel-small2: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
+- panel-small3: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
+- panel-wonsol: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
+- v0-t1b: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
+- v0-t3: 0 case(s), 0 call(s); agree 0, better 0, worse 0, equal 0, unknown 0, failed 0; Q on these calls n/a
+
+Not an equivalence result; offloading is the owner's call.
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md
new file mode 100644
index 000000000..1183c297f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/study1-outcome.md
@@ -0,0 +1,34 @@
+# Task 19 outcome: Phase 2 baseline, study owner30-s4
+
+Numbers, arm ids and opaque case ids only. The study ran on n = 15 cases (E = 15; case `c16` was dropped by the case audit, so the plan's 16 became 15) with the weekly cap waived (10 of the 16 eligible cases come from one ISO week; owner approval of 2026-12-18). The plan text says `owner30-s1`; this study is `owner30-s4`, under the `T17: Ruling:` line of `progress.md` (owner words "917 b"). Freeze root prefix `e7f284a62f28...`. Full tables: `.dev/decide-eval/studies/owner30-s4/report-public.md` and `scores/scores.json`.
+
+Not an equivalence result; offloading is the owner's call.
+
+## Pre-registered comparisons
+
+k+ is the number of comparable cases whose score is above 0 (the first-named arm scores higher in the case) and k- the number whose score is below 0; the rule is the `k_plus` and `k_minus` lines of `src/superclaude/cli/review/decide/eval/score.py` (`report-public.md` prints the counts and does not define them). Every comparison had 15 comparable cases or 14 with `c08` not comparable. Judge calls: 56 (bound 152); all VALID.
+
+| Comparison | Outcome | k+ | k- | Sign-test p | Clopper-Pearson interval for k+/(k+ + k-) | Minimum significant split |
+|---|---|---|---|---|---|---|
+| `panel-small3` against `v0-t1b` (primary) | NOT SHOWN WORSE | 3 | 3 | 1.000 | 0.118 to 0.882 | 6 to 0 (6 discordant cases) |
+| `panel-small2` against `v0-t1b` (secondary) | NO VERDICT (2 of 6 required pairs unresolved; worst case LEANS WORSE) | 2 | 5 | 0.453 | 0.037 to 0.710 | 7 to 0 (7 discordant) |
+| `panel-small3` against `v0-t3` (secondary) | NO VERDICT (1 of 6 required pairs unresolved; `c08` not comparable; worst cases LEANS WORSE and NOT SHOWN WORSE) | 2 | 3 | 1.000 | 0.053 to 0.853 | none reaches p below 0.05 (5 discordant) |
+| `panel-small2` against `v0-t3` (secondary) | NO VERDICT (2 of 7 required pairs unresolved; `c08` not comparable; worst cases LEANS WORSE) | 2 | 6 | 0.289 | 0.032 to 0.651 | 8 to 0 (8 discordant) |
+| `panel-wonsol` | reported without an offload outcome (FR-A-047): not-worse rate Q 1.000, 15 valid cases, 0 INVALID | n/a | n/a | n/a | n/a | n/a |
+
+Also in the report, read as panel-versus-model: `v0-t3` against `v0-t1b` is NO VERDICT (k+ 3, k- 1, p 0.625; 1 of 5 required pairs unresolved).
+
+Not-worse rate Q per arm (95 percent bootstrap interval): `v0-t1b` 0.949 (0.872 to 1.000), `v0-t3` 0.976 (0.929 to 1.000), `panel-small3` 0.857 (0.667 to 1.000), `panel-small2` 0.810 (0.643 to 0.929), `panel-wonsol` 1.000.
+
+## Reading, in plain terms
+
+- No pre-registered comparison reached a result: with 15 cases and 5 to 8 discordant cases per comparison (6, 7, 5 and 8), none reached the minimum significant split. The primary one (`panel-small3` against `v0-t1b`) split 3 to 3, so no difference was detected and none is ruled out.
+- `panel-small2` had more cases against it than for it in both comparisons with a single-model arm (2 to 5 against `v0-t1b`, 2 to 6 against `v0-t3`), but each has NO VERDICT because required pairs were unresolved, and neither reaches the 7-to-0 or 8-to-0 split needed.
+- Seven chairs were not run after a failed seat (`panel-small2` 5, `panel-small3` 2), and `v0-t1b` had 2 unparseable replies; these count as failed rows (`panel-small2` 5, `panel-small3` 2, `v0-t1b` 2) in the report.
+
+## Limits of this result
+
+- Calibration passed on the fourth run, after the judge prompt wording and the probes changed together (`calibration-result.md`); the pass does not show which change fixed the earlier misses, and the reworded prompt may judge the real cases differently.
+- The 6-word audit (`restart-20261220/s4-audit.log`) found 0 hits in 641 prompt files, but for all 15 cases the owner words are shorter than 6 words, so it could not search them (15 notes); this audit gives no evidence for those 15 cases.
+- `c08` is not comparable in three comparisons (`panel-small3` against `v0-t3`, `panel-small2` against `v0-t3`, and `v0-t3` against `v0-t1b`; too few resolved pairs).
+- `eval score` ran once (`s4-score.log`: exit 0) and a second run is refused with `E-ALREADY-SCORED` (exit 1).
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log
new file mode 100644
index 000000000..823768298
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-audit.log
@@ -0,0 +1,18 @@
+$ eval audit
+NOTE c01: owner words are shorter than 6 words, so they cannot be audited
+NOTE c02: owner words are shorter than 6 words, so they cannot be audited
+NOTE c03: owner words are shorter than 6 words, so they cannot be audited
+NOTE c04: owner words are shorter than 6 words, so they cannot be audited
+NOTE c05: owner words are shorter than 6 words, so they cannot be audited
+NOTE c06: owner words are shorter than 6 words, so they cannot be audited
+NOTE c07: owner words are shorter than 6 words, so they cannot be audited
+NOTE c08: owner words are shorter than 6 words, so they cannot be audited
+NOTE c09: owner words are shorter than 6 words, so they cannot be audited
+NOTE c10: owner words are shorter than 6 words, so they cannot be audited
+NOTE c11: owner words are shorter than 6 words, so they cannot be audited
+NOTE c12: owner words are shorter than 6 words, so they cannot be audited
+NOTE c13: owner words are shorter than 6 words, so they cannot be audited
+NOTE c14: owner words are shorter than 6 words, so they cannot be audited
+NOTE c15: owner words are shorter than 6 words, so they cannot be audited
+audit: 641 prompt file(s) searched, 0 hit(s)
+audit rc=0
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log
new file mode 100644
index 000000000..48df8c2cf
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-score.log
@@ -0,0 +1,16 @@
+$ eval score --isolation-ok
+score ok freeze_root=e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22
+score rc=0
+$ eval report
+<private data root>/owner30-s4/report.md
+<private data root>/owner30-s4/summary-panel-small2.md
+<private data root>/owner30-s4/summary-panel-small3.md
+<private data root>/owner30-s4/summary-panel-wonsol.md
+<private data root>/owner30-s4/summary-v0-t1b.md
+<private data root>/owner30-s4/summary-v0-t3.md
+.dev/decide-eval/studies/owner30-s4/report-public.md
+report rc=0
+$ second score
+E-ALREADY-SCORED: scores.json already exists; a change needs a new study id
+E-SCORE: the frozen scorer exited 1
+second score rc=1
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log
new file mode 100644
index 000000000..ff2851f93
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-leak-guard-t19.log
@@ -0,0 +1,3 @@
+$ eval leak-guard (staged after the second Task 19 fix pass)
+leak-guard: 29 staged file(s), 72 private source(s), 0 hit(s)
+leak-guard rc=0
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out
new file mode 100644
index 000000000..f054a06f9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.out
@@ -0,0 +1 @@
+judge ok calls=56 freeze_root=e7f284a62f28bd37998c93f8e5c96a60515f6a1cb55bf29adc33cf1db64ffc22
----- .dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.err -----
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.err b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.err
new file mode 100644
index 000000000..b17f7cc81
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/restart-20261220/s4-judge.err
@@ -0,0 +1,112 @@
+2026-12-21T18:15:41Z start judge-calls-c01-r1-o1-vs-o3_J2-1-a1 slot=1
+2026-12-21T18:15:41Z start judge-calls-c01-r1-o1-vs-o3_J1-2-a1 slot=3
+2026-12-21T18:15:41Z start judge-calls-c01-r1-o1-vs-o3_J1-1-a1 slot=2
+2026-12-21T18:15:46Z end judge-calls-c01-r1-o1-vs-o3_J1-1-a1 valid
+2026-12-21T18:15:46Z start judge-calls-c01-r1-o1-vs-o3_J2-2-a1 slot=2
+2026-12-21T18:15:49Z end judge-calls-c01-r1-o1-vs-o3_J2-1-a1 valid
+2026-12-21T18:15:49Z start judge-calls-c02-r1-o1-vs-o2_J1-1-a1 slot=1
+2026-12-21T18:15:51Z end judge-calls-c01-r1-o1-vs-o3_J2-2-a1 valid
+2026-12-21T18:15:51Z start judge-calls-c02-r1-o1-vs-o2_J1-2-a1 slot=2
+2026-12-21T18:15:53Z end judge-calls-c01-r1-o1-vs-o3_J1-2-a1 valid
+2026-12-21T18:15:53Z start judge-calls-c02-r1-o1-vs-o2_J2-1-a1 slot=3
+2026-12-21T18:15:56Z end judge-calls-c02-r1-o1-vs-o2_J1-2-a1 valid
+2026-12-21T18:15:56Z start judge-calls-c02-r1-o1-vs-o2_J2-2-a1 slot=2
+2026-12-21T18:15:57Z end judge-calls-c02-r1-o1-vs-o2_J1-1-a1 valid
+2026-12-21T18:15:57Z start judge-calls-c02-r1-o1-vs-o3_J1-1-a1 slot=1
+2026-12-21T18:15:58Z end judge-calls-c02-r1-o1-vs-o2_J2-1-a1 valid
+2026-12-21T18:15:58Z start judge-calls-c02-r1-o1-vs-o3_J1-2-a1 slot=3
+2026-12-21T18:16:02Z end judge-calls-c02-r1-o1-vs-o2_J2-2-a1 valid
+2026-12-21T18:16:02Z start judge-calls-c02-r1-o1-vs-o3_J2-1-a1 slot=2
+2026-12-21T18:16:04Z end judge-calls-c02-r1-o1-vs-o3_J1-2-a1 valid
+2026-12-21T18:16:04Z start judge-calls-c02-r1-o1-vs-o3_J2-2-a1 slot=3
+2026-12-21T18:16:04Z end judge-calls-c02-r1-o1-vs-o3_J1-1-a1 valid
+2026-12-21T18:16:04Z start judge-calls-c03-r1-o1-vs-o2_J1-1-a1 slot=1
+2026-12-21T18:16:07Z end judge-calls-c02-r1-o1-vs-o3_J2-1-a1 valid
+2026-12-21T18:16:08Z start judge-calls-c03-r1-o1-vs-o2_J1-2-a1 slot=2
+2026-12-21T18:16:09Z end judge-calls-c02-r1-o1-vs-o3_J2-2-a1 valid
+2026-12-21T18:16:09Z start judge-calls-c03-r1-o1-vs-o2_J2-1-a1 slot=3
+2026-12-21T18:16:13Z end judge-calls-c03-r1-o1-vs-o2_J1-1-a1 valid
+2026-12-21T18:16:13Z start judge-calls-c03-r1-o1-vs-o2_J2-2-a1 slot=1
+2026-12-21T18:16:14Z end judge-calls-c03-r1-o1-vs-o2_J2-1-a1 valid
+2026-12-21T18:16:14Z start judge-calls-c05-r1-o1-vs-o3_J1-1-a1 slot=3
+2026-12-21T18:16:17Z end judge-calls-c03-r1-o1-vs-o2_J1-2-a1 valid
+2026-12-21T18:16:17Z start judge-calls-c05-r1-o1-vs-o3_J1-2-a1 slot=2
+2026-12-21T18:16:19Z end judge-calls-c05-r1-o1-vs-o3_J1-1-a1 valid
+2026-12-21T18:16:19Z start judge-calls-c05-r1-o1-vs-o3_J2-1-a1 slot=3
+2026-12-21T18:16:20Z end judge-calls-c03-r1-o1-vs-o2_J2-2-a1 valid
+2026-12-21T18:16:20Z start judge-calls-c05-r1-o1-vs-o3_J2-2-a1 slot=1
+2026-12-21T18:16:22Z end judge-calls-c05-r1-o1-vs-o3_J1-2-a1 valid
+2026-12-21T18:16:22Z start judge-calls-c07-r1-o1-vs-o3_J1-1-a1 slot=2
+2026-12-21T18:16:25Z end judge-calls-c05-r1-o1-vs-o3_J2-1-a1 valid
+2026-12-21T18:16:25Z start judge-calls-c07-r1-o1-vs-o3_J1-2-a1 slot=3
+2026-12-21T18:16:27Z end judge-calls-c05-r1-o1-vs-o3_J2-2-a1 valid
+2026-12-21T18:16:27Z start judge-calls-c07-r1-o1-vs-o3_J2-1-a1 slot=1
+2026-12-21T18:16:29Z end judge-calls-c07-r1-o1-vs-o3_J1-1-a1 valid
+2026-12-21T18:16:29Z start judge-calls-c07-r1-o1-vs-o3_J2-2-a1 slot=2
+2026-12-21T18:16:31Z end judge-calls-c07-r1-o1-vs-o3_J1-2-a1 valid
+2026-12-21T18:16:31Z start judge-calls-c08-r1-o1-vs-o2_J1-1-a1 slot=3
+2026-12-21T18:16:34Z end judge-calls-c07-r1-o1-vs-o3_J2-2-a1 valid
+2026-12-21T18:16:34Z start judge-calls-c08-r1-o1-vs-o2_J1-2-a1 slot=2
+2026-12-21T18:16:35Z end judge-calls-c08-r1-o1-vs-o2_J1-1-a1 valid
+2026-12-21T18:16:35Z start judge-calls-c08-r1-o1-vs-o2_J2-1-a1 slot=3
+2026-12-21T18:16:36Z end judge-calls-c07-r1-o1-vs-o3_J2-1-a1 valid
+2026-12-21T18:16:36Z start judge-calls-c08-r1-o1-vs-o2_J2-2-a1 slot=1
+2026-12-21T18:16:38Z end judge-calls-c08-r1-o1-vs-o2_J1-2-a1 valid
+2026-12-21T18:16:38Z start judge-calls-c10-r1-o1-vs-o3_J1-1-a1 slot=2
+2026-12-21T18:16:40Z end judge-calls-c08-r1-o1-vs-o2_J2-1-a1 valid
+2026-12-21T18:16:40Z start judge-calls-c10-r1-o1-vs-o3_J1-2-a1 slot=3
+2026-12-21T18:16:42Z end judge-calls-c08-r1-o1-vs-o2_J2-2-a1 valid
+2026-12-21T18:16:42Z start judge-calls-c10-r1-o1-vs-o3_J2-1-a1 slot=1
+2026-12-21T18:16:46Z end judge-calls-c10-r1-o1-vs-o3_J2-1-a1 valid
+2026-12-21T18:16:46Z start judge-calls-c10-r1-o1-vs-o3_J2-2-a1 slot=1
+2026-12-21T18:16:47Z end judge-calls-c10-r1-o1-vs-o3_J1-1-a1 valid
+2026-12-21T18:16:47Z start judge-calls-c14-r1-o1-vs-o2_J1-1-a1 slot=2
+2026-12-21T18:16:48Z end judge-calls-c10-r1-o1-vs-o3_J1-2-a1 valid
+2026-12-21T18:16:48Z start judge-calls-c14-r1-o1-vs-o2_J1-2-a1 slot=3
+2026-12-21T18:16:51Z end judge-calls-c10-r1-o1-vs-o3_J2-2-a1 valid
+2026-12-21T18:16:51Z start judge-calls-c14-r1-o1-vs-o2_J2-1-a1 slot=1
+2026-12-21T18:16:56Z end judge-calls-c14-r1-o1-vs-o2_J1-1-a1 valid
+2026-12-21T18:16:56Z start judge-calls-c14-r1-o1-vs-o2_J2-2-a1 slot=2
+2026-12-21T18:16:56Z end judge-calls-c14-r1-o1-vs-o2_J1-2-a1 valid
+2026-12-21T18:16:56Z start judge-calls-c15-r1-o2-vs-o3_J1-1-a1 slot=3
+2026-12-21T18:16:56Z end judge-calls-c14-r1-o1-vs-o2_J2-1-a1 valid
+2026-12-21T18:16:56Z start judge-calls-c15-r1-o2-vs-o3_J1-2-a1 slot=1
+2026-12-21T18:17:01Z end judge-calls-c14-r1-o1-vs-o2_J2-2-a1 valid
+2026-12-21T18:17:01Z start judge-calls-c15-r1-o2-vs-o3_J2-1-a1 slot=2
+2026-12-21T18:17:05Z end judge-calls-c15-r1-o2-vs-o3_J1-1-a1 valid
+2026-12-21T18:17:05Z end judge-calls-c15-r1-o2-vs-o3_J1-2-a1 valid
+2026-12-21T18:17:05Z start judge-calls-c15-r1-o2-vs-o3_J2-2-a1 slot=3
+2026-12-21T18:17:05Z start judge-calls-c04-r1-o1-vs-o2_J1-1-a1 slot=1
+2026-12-21T18:17:06Z end judge-calls-c15-r1-o2-vs-o3_J2-1-a1 valid
+2026-12-21T18:17:06Z start judge-calls-c04-r1-o1-vs-o2_J1-2-a1 slot=2
+2026-12-21T18:17:09Z end judge-calls-c15-r1-o2-vs-o3_J2-2-a1 valid
+2026-12-21T18:17:09Z start judge-calls-c04-r1-o1-vs-o2_J2-1-a1 slot=3
+2026-12-21T18:17:11Z end judge-calls-c04-r1-o1-vs-o2_J1-2-a1 valid
+2026-12-21T18:17:11Z start judge-calls-c04-r1-o1-vs-o2_J2-2-a1 slot=2
+2026-12-21T18:17:12Z end judge-calls-c04-r1-o1-vs-o2_J1-1-a1 valid
+2026-12-21T18:17:12Z start judge-calls-c15-r1-o1-vs-o2_J1-1-a1 slot=1
+2026-12-21T18:17:15Z end judge-calls-c04-r1-o1-vs-o2_J2-1-a1 valid
+2026-12-21T18:17:15Z start judge-calls-c15-r1-o1-vs-o2_J1-2-a1 slot=3
+2026-12-21T18:17:19Z end judge-calls-c04-r1-o1-vs-o2_J2-2-a1 valid
+2026-12-21T18:17:19Z start judge-calls-c15-r1-o1-vs-o2_J2-1-a1 slot=2
+2026-12-21T18:17:20Z end judge-calls-c15-r1-o1-vs-o2_J1-1-a1 valid
+2026-12-21T18:17:20Z start judge-calls-c15-r1-o1-vs-o2_J2-2-a1 slot=1
+2026-12-21T18:17:23Z end judge-calls-c15-r1-o1-vs-o2_J2-1-a1 valid
+2026-12-21T18:17:23Z start judge-calls-c02-r1-o2-vs-o3_J1-1-a1 slot=2
+2026-12-21T18:17:25Z end judge-calls-c15-r1-o1-vs-o2_J1-2-a1 valid
+2026-12-21T18:17:25Z start judge-calls-c02-r1-o2-vs-o3_J1-2-a1 slot=3
+2026-12-21T18:17:25Z end judge-calls-c15-r1-o1-vs-o2_J2-2-a1 valid
+2026-12-21T18:17:26Z start judge-calls-c02-r1-o2-vs-o3_J2-1-a1 slot=1
+2026-12-21T18:17:34Z end judge-calls-c02-r1-o2-vs-o3_J1-1-a1 valid
+2026-12-21T18:17:34Z start judge-calls-c02-r1-o2-vs-o3_J2-2-a1 slot=2
+2026-12-21T18:17:34Z end judge-calls-c02-r1-o2-vs-o3_J1-2-a1 valid
+2026-12-21T18:17:34Z start judge-calls-c15-r1-o1-vs-o3_J1-1-a1 slot=3
+2026-12-21T18:17:35Z end judge-calls-c02-r1-o2-vs-o3_J2-1-a1 valid
+2026-12-21T18:17:35Z start judge-calls-c15-r1-o1-vs-o3_J1-2-a1 slot=1
+2026-12-21T18:17:39Z end judge-calls-c02-r1-o2-vs-o3_J2-2-a1 valid
+2026-12-21T18:17:39Z start judge-calls-c15-r1-o1-vs-o3_J2-1-a1 slot=2
+2026-12-21T18:17:41Z end judge-calls-c15-r1-o1-vs-o3_J1-2-a1 valid
+2026-12-21T18:17:41Z start judge-calls-c15-r1-o1-vs-o3_J2-2-a1 slot=1
+2026-12-21T18:17:41Z end judge-calls-c15-r1-o1-vs-o3_J1-1-a1 valid
+2026-12-21T18:17:45Z end judge-calls-c15-r1-o1-vs-o3_J2-1-a1 valid
+2026-12-21T18:17:46Z end judge-calls-c15-r1-o1-vs-o3_J2-2-a1 valid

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
