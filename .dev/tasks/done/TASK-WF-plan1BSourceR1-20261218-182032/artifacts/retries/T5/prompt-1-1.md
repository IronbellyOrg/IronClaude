37d30a9eed79b7a3005d46dfbc67a4db96085cb3
Review one task for spec compliance.

Task brief: ## Task 5: Choose the limits text by the study's n

Depends on: Task 4

Make the limits text for n = 16. Create `.dev/issues/917/tracks/track-a/section-10-n16.md` and the packaged copy `src/superclaude/cli/review/decide/eval/data/limits-text-n16.md` (byte-identical to each other; the n = 30 file `data/limits-text.md` and requirements section 10 stay untouched). The n = 16 text is the n = 30 text with every figure that depends on n recomputed with `stats.wilson`, `stats.sign_test` and `stats.min_split` of `src/superclaude/cli/review/decide/eval/stats.py`: the single-rate interval sentence uses 8 of 16 (0.28 to 0.72, about ±0.22) and 11 of 16 (0.44 to 0.86); the line "Too small to call" gives the rate gap as about 0.20 (3 of 16 cases); and a new sentence states that at least 6 discordant cases are needed and gives the minimum significant split by discordant total from 6 to 16 (6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2, 12-3, 13-3). Sign-test sentences that do not depend on n (6 to 0 gives 0.031, 8 to 1 gives 0.039, 9 to 1 gives 0.021, 7 to 1 gives 0.070, 10 to 2 gives 0.039) and every other sentence are kept word for word. Write `./artifacts/limits-n16-changes.md` listing each changed figure with its computation and each kept figure with the reason it does not depend on n, written so that Task 14 can repeat the method for another n.

In `src/superclaude/cli/review/decide/eval/report.py` replace the single limits file with a resolver. `limits_file(n)` returns `limits-text.md` for 30 and `limits-text-n<n>.md` for any other n when that file exists in `data/`, and nothing otherwise; `limits_text(n)` reads it; `LIMITS_HEADING` becomes a function `limits_heading(n)` giving "What the eval can and cannot show at n = <n>" (the heading is added by the report, not stored in the data file); `LIMITS_FILE` stays as the n = 30 file name. The caller `_limits_block` takes `n` from the `n` field of `scores.json` (`score.py` writes `"n": len(case_ids)`); when `limits_file(n)` finds nothing, `report` exits 1 with code `E-NO-LIMITS-TEXT`. Callers that must keep working: `render_study` and `report_main`. [R2-M4] `render` prints "The range exceeds 0.20 (6 cases)", an n = 30 figure outside the limits text; derive the case count from `n` as round(0.20 x n).

Tests in `tests/review/decide/eval/test_report.py`: the shared synthetic study (the `build` helper at the top of the file and the `scored` fixture) is a six-case study (`n_cases=6`, with a scenario per case c01 to c06), so its `scores.json` has `n` 6. Keep the six-case scenarios and add an autouse fixture that patches the resolver so that `n` 6 resolves to the n = 30 file, delegating every other n to the real resolver. Update the three tests that call `limits_text` (the pin test, the verbatim test and the cost-word test) and the two lines that use `LIMITS_FILE` and `LIMITS_HEADING` to the new signatures, add a pin of the sha256 of `limits-text-n16.md`, and add a test that every `data/limits-text-n*.md` file equals the file `section-10-n<same n>.md` in `.dev/issues/917/tracks/track-a/`.

Acceptance criteria:
- `limits-text-n16.md` holds the two interval sentences, the rate-gap sentence and the minimum-split sentence named above; `./artifacts/limits-n16-changes.md` lists each changed figure and each kept figure; a test recomputes the interval and split figures with `stats.wilson`, `stats.sign_test` and `stats.min_split` and finds each in the text.
- A report test copies a scored synthetic study and rewrites `n` in its `scores.json` to 16, 30 and 20: the n = 16 copy shows the n = 16 text verbatim under the n = 16 heading in `report.md`, each summary and `report-public.md`, the n = 30 copy shows the old text, and the n = 20 copy exits 1 with `E-NO-LIMITS-TEXT`; a test with a temporary data folder holding a `limits-text-n13.md` shows `n` 13 using it.
- A test shows the range sentence of `render` giving 6 cases at n 30 and 3 cases at n 16 [R2-M4].
- The existing report tests pass with the six-case fixture (through the autouse patch); `uv run pytest tests/review/decide/eval/test_report.py -v` passes; the cost-word check still finds no cost word outside the verbatim limits text.

AC ids (in the order of the Acceptance criteria list): T5.AC1, T5.AC2, T5.AC3, T5.AC4
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: 37d30a9eed79b7a3005d46dfbc67a4db96085cb3
Diff against the start snapshot: diff --git a/.dev/issues/917/tracks/track-a/section-10-n16.md b/.dev/issues/917/tracks/track-a/section-10-n16.md
new file mode 100644
index 000000000..64bf0e2d7
--- /dev/null
+++ b/.dev/issues/917/tracks/track-a/section-10-n16.md
@@ -0,0 +1,21 @@
+**It can show:**
+- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
+- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
+- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
+- Stability: how often an arm's three repeats agree.
+
+**It cannot show:**
+- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 16 is about ±0.22 at 8 of 16 (0.28 to 0.72) and the interval for 11 of 16 is 0.44 to 0.86; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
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
+**Too small to call:** any per-arm rate difference under about 0.20 (3 cases of 16); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above. At n = 16 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 16, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2, 12-3 and 13-3.
diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/limits-n16-changes.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/limits-n16-changes.md
new file mode 100644
index 000000000..3c0c804b1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/limits-n16-changes.md
@@ -0,0 +1,61 @@
+# Limits text at n = 16: what changed and why (Task 5)
+
+Files: `src/superclaude/cli/review/decide/eval/data/limits-text-n16.md` and
+`.dev/issues/917/tracks/track-a/section-10-n16.md` (byte-identical). The n = 30 file
+`data/limits-text.md` and requirements section 10 are untouched. Numbers and rule ids only.
+
+The pinned test `test_n16_text_figures_are_recomputed_with_the_stats_module` in
+`tests/review/decide/eval/test_report.py` recomputes every figure below with
+`stats.wilson`, `stats.sign_test` and `stats.min_split` and finds it in the text.
+`test_n16_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines` shows only lines 8 and 21
+differ from the n = 30 text.
+
+## Changed figures
+
+| # | Where | n = 30 text | n = 16 text | Computation |
+|---|---|---|---|---|
+| 1 | "Equivalence." bullet, interval width | at n = 30 is about ±0.17 at 15 of 30 (0.33 to 0.67) | at n = 16 is about ±0.22 at 8 of 16 (0.28 to 0.72) | `stats.wilson(8, 16)` = 0.280 to 0.720; half-width (0.720 - 0.280) / 2 = 0.22; the point is the middle rate (k/n = 0.5), as 15 of 30 was at n = 30 |
+| 2 | same bullet, second interval | the interval for 20 of 30 is 0.49 to 0.81 | the interval for 11 of 16 is 0.44 to 0.86 | `stats.wilson(11, 16)` = 0.444 to 0.858, rounded to two places; 11 of 16 (0.69) is the n = 16 counterpart of 20 of 30 (0.67) |
+| 3 | "Too small to call", rate gap | about 0.20 (6 cases of 30) | about 0.20 (3 cases of 16) | round(0.20 x 16) = round(3.2) = 3 |
+| 4 | "Too small to call", new sentence at the end | none | "At n = 16 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 16, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2, 12-3 and 13-3." | `stats.min_split(total)` for total 6 to 16 gives (6,0) (7,0) (8,0) (8,1) (9,1) (10,1) (10,2) (11,2) (12,2) (12,3) (13,3); `stats.min_split(5)` is None, so 6 is the floor |
+
+Two arms "2 or 3 cases apart" is a case count, not a rate, so it is kept (see below).
+
+## Kept figures and the reason each does not depend on n
+
+| Sentence or figure | Reason it does not depend on n |
+|---|---|
+| 6 to 0 gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021 | `stats.sign_test(a, b)` takes the two counts only; n is not an input |
+| 7 to 1 gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039 | same: `stats.sign_test(7, 1)` and `stats.sign_test(10, 2)` |
+| "with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077)" | the floor of 6 discordant cases comes from `stats.min_split(5)` being None, not from n |
+| "at least 6 to 9 times one way" | counts of discordant cases, a sign-test threshold |
+| two arms 2 or 3 cases apart cannot be told apart | a case count; at n = 16 it is a gap of 0.125 to 0.19, inside the ±0.22 width of figure 1, so the claim still holds |
+| any `b`, `w`, `e` rate when the repeat's differing count is below 10 (FR-A-073) | rule on the differing count, frozen as `per_repeat_min_differing` 10 |
+| the thresholds above (paired differences) | refers to the sign-test splits, which do not depend on n |
+| every other bullet (judge, truth, ex ante, context, generality, tokens and time, batched use, shared judge errors, write-up, serving, interactive v0) | no figure tied to the case count |
+
+## Report changes tied to the same figure (code, not text)
+
+- The report heading is `limits_heading(n)` = "What the eval can and cannot show at n = <n>"; the
+  heading is added by the report, not stored in the data file.
+- `render` prints "The range exceeds 0.20 (<c> cases)" with c = round(0.20 x n): 6 at n = 30, 3 at
+  n = 16 (the same computation as change 3). Tests: `test_the_range_sentence_gives_the_case_count_of_the_studys_n`.
+
+## Method to repeat for another n (Task 14)
+
+1. Copy `data/limits-text.md` to `data/limits-text-n<n>.md` (the filename carries the new n).
+2. Interval bullet: choose the two rates (the middle one, k = n/2 rounded, and the one near two
+   thirds); compute each with `stats.wilson(k, n)`; print to two places; the "about ±" figure is
+   half the width of the middle interval.
+3. Rate gap: round(0.20 x n) cases of n.
+4. Minimum splits: for each discordant total from 6 up to n, `stats.min_split(total)`; list `a-b`;
+   confirm `stats.min_split(5)` is None (the floor of 6).
+5. Change nothing else; compare with the n = 30 file line by line (only the two lines above differ).
+6. Copy the file byte for byte to `.dev/issues/917/tracks/track-a/section-10-n<n>.md`
+   (`test_every_packaged_n_text_equals_its_section_10_file` checks this), add a sha256 pin, and
+   extend the recompute test with the new figures.
+
+## Packaging
+
+No packaging entry was needed: `pyproject.toml` builds the wheel with `include = ["src/**", ...]`
+and `force-include "src"`, which carries every file in `data/`. `pyproject.toml` is unchanged.
diff --git a/src/superclaude/cli/review/decide/eval/data/limits-text-n16.md b/src/superclaude/cli/review/decide/eval/data/limits-text-n16.md
new file mode 100644
index 000000000..64bf0e2d7
--- /dev/null
+++ b/src/superclaude/cli/review/decide/eval/data/limits-text-n16.md
@@ -0,0 +1,21 @@
+**It can show:**
+- A large difference between two arms. With the paired sign test, 6 cases going one way and none the other gives p = 0.031; 8 to 1 gives p = 0.039; 9 to 1 gives p = 0.021. Only when most of the cases where two arms differ go the same way does a difference register.
+- Gross failure: an arm whose not-worse rate is far below the baseline's, or whose format failure rate is high.
+- Whether an arm that differs from the owner tends to be judged better or worse, when that happens at least 6 to 9 times one way.
+- Stability: how often an arm's three repeats agree.
+
+**It cannot show:**
+- Equivalence. "NOT SHOWN WORSE" means no difference was detected, not that none exists; with fewer than 6 cases differing in direction it prints as UNINFORMATIVE (FR-A-077). The width of a single rate's interval at n = 16 is about ±0.22 at 8 of 16 (0.28 to 0.72) and the interval for 11 of 16 is 0.44 to 0.86; two arms 2 or 3 cases apart cannot be told apart. A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.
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
+**Too small to call:** any per-arm rate difference under about 0.20 (3 cases of 16); any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073); any paired difference whose discordant cases split less lopsidedly than the thresholds above. At n = 16 a paired comparison needs at least 6 discordant cases to reach p below 0.05 at all; the least lopsided split that does, by discordant total from 6 to 16, is 6-0, 7-0, 8-0, 8-1, 9-1, 10-1, 10-2, 11-2, 12-2, 12-3 and 13-3.
diff --git a/src/superclaude/cli/review/decide/eval/report.py b/src/superclaude/cli/review/decide/eval/report.py
index 5f9bc3cea..db4359e3e 100644
--- a/src/superclaude/cli/review/decide/eval/report.py
+++ b/src/superclaude/cli/review/decide/eval/report.py
@@ -15,9 +15,10 @@ Written:
   checkout, so no checkout guard runs on it; the private root is guarded first.
 
 Every file records the scores file's `freeze_root` (M10) and prints the section 10 text from
-`data/limits-text.md` byte for byte. The output is deterministic (no clock, no random order).
+`data/limits-text.md` (n = 30) or `data/limits-text-n<n>.md` (any other n, chosen by the scores
+file's `n`) byte for byte. The output is deterministic (no clock, no random order).
 Exit 0; 1 with a code (`E-NO-SCORES`, `E-NO-FREEZE-ROOT`, `E-FREEZE-ROOT`, `E-SCORES`,
-`E-PILOT`); 2 on usage. Cost warnings never appear; call counts are facts (NFR-A-007).
+`E-PILOT`, `E-NO-LIMITS-TEXT`); 2 on usage. Cost warnings never appear; call counts are facts (NFR-A-007).
 """
 
 from __future__ import annotations
@@ -33,8 +34,9 @@ from typing import Any
 from superclaude.cli.review.decide.eval import leak, score
 
 DATA_DIR = Path(__file__).resolve().parent / "data"
-LIMITS_FILE = "limits-text.md"
-LIMITS_HEADING = "What the eval can and cannot show at n = 30"
+LIMITS_FILE = "limits-text.md"  # the n = 30 text; any other n uses limits-text-n<n>.md
+LIMITS_BASE_N = 30
+RANGE_FLAG = 0.20  # the stability range flag of FR-A-056, printed as a rate and as cases of n
 _ARM_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
 _JUDGE_META = ("split_rate", "combined_equal_share")
 _OUTCOME_KEYS = ("agree", "better", "worse", "equal", "unknown", "failed")
@@ -46,9 +48,30 @@ class ReportError(Exception):
         self.code = code
 
 
-def limits_text() -> str:
-    """The section 10 text, as stored (UTF-8, no newline translation)."""
-    return (DATA_DIR / LIMITS_FILE).read_bytes().decode("utf-8").rstrip("\n")
+def limits_file(n: int) -> str | None:
+    """Name of the section 10 text file for a study of n cases, or None when there is none.
+
+    n = 30 uses `limits-text.md`; any other n uses `limits-text-n<n>.md` when it exists in
+    `DATA_DIR`. No text for an n is a refusal, never a fallback to another n's figures.
+    """
+    if n == LIMITS_BASE_N:
+        return LIMITS_FILE
+    name = f"limits-text-n{n}.md"
+    return name if (DATA_DIR / name).is_file() else None
+
+
+def limits_heading(n: int) -> str:
+    return f"What the eval can and cannot show at n = {n}"
+
+
+def limits_text(n: int) -> str:
+    """The section 10 text for n, as stored (UTF-8, no newline translation)."""
+    name = limits_file(n)
+    if name is None:
+        raise ReportError(
+            f"no limits text for n = {n}: add data/limits-text-n{n}.md", "E-NO-LIMITS-TEXT"
+        )
+    return (DATA_DIR / name).read_bytes().decode("utf-8").rstrip("\n")
 
 
 # ---------------------------------------------------------------- loading
@@ -143,8 +166,16 @@ def _head(title: str, public: Mapping[str, Any]) -> list[str]:
     ]
 
 
+def _study_n(public: Mapping[str, Any]) -> int:
+    n = public.get("n")
+    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
+        raise ReportError("scores.json has no case count n")
+    return n
+
+
 def _limits_block(public: Mapping[str, Any]) -> list[str]:
-    lines = [f"## {LIMITS_HEADING}", "", limits_text(), ""]
+    n = _study_n(public)
+    lines = [f"## {limits_heading(n)}", "", limits_text(n), ""]
     lines += ["### Minimum significant split of each comparison", ""]
     for comp in public.get("comparisons", []):
         total = comp["k_plus"] + comp["k_minus"]
@@ -165,7 +196,7 @@ def _cells(private: Mapping[str, Any], arm: str) -> tuple[int, int]:
 
 
 def _arm_section(
-    arm: Mapping[str, Any], private: Mapping[str, Any], level: str = "###"
+    arm: Mapping[str, Any], private: Mapping[str, Any], n: int, level: str = "###"
 ) -> list[str]:
     q, agree, bwe = arm["q"], arm["agreement"], arm["bwe"]
     inv, stab = arm["invalid"], arm["stability"]
@@ -209,8 +240,8 @@ def _arm_section(
     ]
     if stab.get("range_exceeds_flag"):
         out.append(
-            "  - The range exceeds 0.20 (6 cases): differences between this arm and any "
-            "other below that size cannot be called."
+            f"  - The range exceeds {RANGE_FLAG:.2f} ({round(RANGE_FLAG * n)} cases): "
+            "differences between this arm and any other below that size cannot be called."
         )
     out += [
         f"- Tokens per case: {_f(arm['tokens_per_case'])}; "
@@ -340,7 +371,7 @@ def render_report(
     out += _limits_block(public)
     out += ["## Arms", ""]
     for arm_id in sorted(arms):
-        out += _arm_section(arms[arm_id], private)
+        out += _arm_section(arms[arm_id], private, _study_n(public))
     out += ["## Comparisons", ""]
     for comp in public["comparisons"]:
         out += _comparison_section(comp, arms)
@@ -405,7 +436,7 @@ def render_summary(
 ) -> str:
     arms = {a["arm_id"]: a for a in public["arms"]}
     out = _head(f"Decide eval summary: {arm_id}", public)
-    out += _arm_section(arms[arm_id], private, level="##")
+    out += _arm_section(arms[arm_id], private, _study_n(public), level="##")
     out += _limits_block(public)
     out += ["## Comparisons that name this arm", ""]
     mine = [c for c in public["comparisons"] if arm_id in (c["y"], c["x"])]
diff --git a/tests/review/decide/eval/test_report.py b/tests/review/decide/eval/test_report.py
index 3b4bc8be9..bba228aec 100644
--- a/tests/review/decide/eval/test_report.py
+++ b/tests/review/decide/eval/test_report.py
@@ -20,17 +20,17 @@ sys.path.insert(0, str(Path(__file__).resolve().parent / "fixtures"))
 import synthetic_study as syn  # noqa: E402
 
 from superclaude.cli.main import main  # noqa: E402
-from superclaude.cli.review.decide.eval import report, score  # noqa: E402
+from superclaude.cli.review.decide.eval import report, score, stats  # noqa: E402
 
 NOW = "2026-02-02T00:00:00Z"
 V0, PANEL = "v0-t1b", "panel-small3"
 PLANT_REASON = "PLANTED-REASON the invented queue is full of invented items."
 PLANT_RATIONALE = "PLANTED-RATIONALE the invented arm preferred the invented small queue."
 LIMITS_SHA256 = "b1afad7516d4a6c4e4335d59f44acc936e56b581054bda5aff2a0594d0ef4c7d"
-REQUIREMENTS = (
-    Path(__file__).resolve().parents[4]
-    / ".dev/issues/917/tracks/track-a/merged-requirements.md"
-)
+LIMITS_N16_SHA256 = "2cdc903199a38f952a5b1d8ed8573b73ad95c9a5c7637722d74c135db5dafe46"
+TRACK_A = Path(__file__).resolve().parents[4] / ".dev/issues/917/tracks/track-a"
+REQUIREMENTS = TRACK_A / "merged-requirements.md"
+SIX_CASE_N = 6  # the shared synthetic study has six cases; its text is the n = 30 text
 COST_WORDS = re.compile(r"(?i)\b(cost|costs|price|prices|dollars?|budget|expensive|spend)\b")
 
 
@@ -108,6 +108,31 @@ def scored(tmp_path):
     return build(tmp_path)
 
 
+@pytest.fixture(autouse=True)
+def six_case_study_uses_the_n30_text(monkeypatch):
+    """The shared study has n 6, which has no text file: it reads the n = 30 file. Every other
+    n goes to the real resolver."""
+    real = report.limits_file
+    monkeypatch.setattr(
+        report, "limits_file", lambda n: real(report.LIMITS_BASE_N if n == SIX_CASE_N else n)
+    )
+
+
+def with_n(root: Path, n: int, *, range_flag: bool = False):
+    """A scored synthetic study whose public scores.json says `n` cases (and, on request, flags
+    every arm's stability range). Returns (private root, committed folder)."""
+    root.mkdir()
+    study, committed, _, _ = build(root)
+    path = committed / "scores/scores.json"
+    obj = json.loads(path.read_text(encoding="utf-8"))
+    obj["n"] = n
+    if range_flag:
+        for arm in obj["arms"]:
+            arm["stability"]["range_exceeds_flag"] = True
+    path.write_text(json.dumps(obj), encoding="utf-8")
+    return study, committed
+
+
 def outputs(study: Path, committed: Path) -> dict[str, str]:
     """Every report file by name, after rendering."""
     paths = report.render_study(study, committed)
@@ -148,15 +173,16 @@ def test_limits_data_file_is_pinned_and_matches_the_requirements():
     text = REQUIREMENTS.read_text(encoding="utf-8")
     start = text.index("**It can show:**")
     end = text.index("<!-- Source", start)
-    assert report.limits_text() == text[start:end].rstrip("\n")
+    assert report.limits_text(30) == text[start:end].rstrip("\n")
 
 
 def test_every_report_prints_the_limits_text_verbatim(scored):
     study, committed, _, _ = scored
-    text = report.limits_text()
+    text = report.limits_text(SIX_CASE_N)
+    assert text == report.limits_text(30)
     assert "**Too small to call:**" in text and "Equivalence." in text
     for name, body in outputs(study, committed).items():
-        assert f"## {report.LIMITS_HEADING}\n\n{text}\n" in body, name
+        assert f"## {report.limits_heading(SIX_CASE_N)}\n\n{text}\n" in body, name
         assert "Minimum significant split of each comparison" in body, name
 
 
@@ -182,7 +208,134 @@ def test_no_cost_warning_in_any_output(scored):
     study, committed, _, _ = scored
     for name, body in outputs(study, committed).items():
         # The verbatim section 10 text says tokens and time "are reported, not weighed".
-        assert not COST_WORDS.search(body.replace(report.limits_text(), "")), name
+        assert not COST_WORDS.search(body.replace(report.limits_text(SIX_CASE_N), "")), name
+
+
+# ---------------------------------------------------------------- the limits text by n
+
+
+def n16_text() -> str:
+    return report.limits_text(16)
+
+
+def test_resolver_names_the_file_for_each_n():
+    assert report.LIMITS_FILE == "limits-text.md"
+    assert report.limits_file(30) == "limits-text.md"
+    assert report.limits_file(16) == "limits-text-n16.md"
+    assert report.limits_file(20) is None
+    assert report.limits_heading(16) == "What the eval can and cannot show at n = 16"
+    assert report.limits_heading(30) == "What the eval can and cannot show at n = 30"
+    with pytest.raises(report.ReportError) as info:
+        report.limits_text(20)
+    assert info.value.code == "E-NO-LIMITS-TEXT"
+
+
+def test_n16_limits_file_is_pinned():
+    raw = (report.DATA_DIR / "limits-text-n16.md").read_bytes()
+    assert hashlib.sha256(raw).hexdigest() == LIMITS_N16_SHA256
+
+
+def test_every_packaged_n_text_equals_its_section_10_file():
+    found = sorted(report.DATA_DIR.glob("limits-text-n*.md"))
+    assert found, "no limits-text-n<n>.md in data/"
+    if not TRACK_A.is_dir():
+        pytest.skip("the track-a folder is not in this checkout")
+    for path in found:
+        m = re.fullmatch(r"limits-text-n(\d+)\.md", path.name)
+        assert m, path.name
+        source = TRACK_A / f"section-10-n{m.group(1)}.md"
+        assert source.is_file(), source.name
+        assert path.read_bytes() == source.read_bytes(), path.name
+
+
+def test_n16_text_figures_are_recomputed_with_the_stats_module():
+    text = n16_text()
+    lo, hi = stats.wilson(8, 16)
+    assert f"is about ±{(hi - lo) / 2:.2f} at 8 of 16 ({lo:.2f} to {hi:.2f})" in text
+    lo, hi = stats.wilson(11, 16)
+    assert f"the interval for 11 of 16 is {lo:.2f} to {hi:.2f};" in text
+    assert "(0.28 to 0.72)" in text and "0.44 to 0.86" in text  # the values as computed above
+    assert f"under about 0.20 ({round(0.20 * 16)} cases of 16);" in text
+    # The minimum significant split by discordant total, 6 to 16, and the floor of 6.
+    assert stats.min_split(5) is None
+    splits = [stats.min_split(total) for total in range(6, 17)]
+    assert all(s is not None for s in splits)
+    parts = [f"{a}-{b}" for a, b in splits]
+    assert parts == ["6-0", "7-0", "8-0", "8-1", "9-1", "10-1", "10-2", "11-2", "12-2", "12-3", "13-3"]
+    assert "by discordant total from 6 to 16, is " + ", ".join(parts[:-1]) + " and " + parts[-1] in text
+    assert "needs at least 6 discordant cases" in text
+    # The sign-test sentences that do not depend on n are kept, and their figures hold.
+    for a, b in ((6, 0), (8, 1), (9, 1), (7, 1), (10, 2)):
+        assert f"p = {stats.sign_test(a, b):.3f}" in text, (a, b)
+
+
+def test_n16_text_differs_from_the_n30_text_only_in_the_two_n_dependent_lines():
+    old, new = report.limits_text(30).split("\n"), n16_text().split("\n")
+    assert len(old) == len(new)
+    changed = [i for i, (a, b) in enumerate(zip(old, new, strict=True)) if a != b]
+    assert changed == [7, 20]  # the "Equivalence." bullet and the "Too small to call" line
+    for line in new:
+        assert "n = 30" not in line and "of 30" not in line
+    # Every sentence of the changed lines that does not depend on n is kept word for word.
+    for sentence in (
+        "A 7 to 1 split gives p = 0.070, not enough; 10 to 2 (12 discordant cases) gives p = 0.039.",
+        "two arms 2 or 3 cases apart cannot be told apart.",
+        "any `b`, `w`, `e` rate when the repeat's differing count is below 10 (counts only, FR-A-073);",
+    ):
+        assert sentence in n16_text()
+
+
+def test_n16_study_reports_the_n16_text_under_the_n16_heading(tmp_path):
+    study, committed = with_n(tmp_path / "s16", 16)
+    text = n16_text()
+    body = outputs(study, committed)
+    assert sorted(body) == ["report-public.md", "report.md", f"summary-{PANEL}.md", f"summary-{V0}.md"]
+    for name, text_of in body.items():
+        assert f"## What the eval can and cannot show at n = 16\n\n{text}\n" in text_of, name
+        assert "at n = 30" not in text_of and "(6 cases of 30)" not in text_of, name
+        assert not COST_WORDS.search(text_of.replace(text, "")), name
+
+
+def test_n30_study_reports_the_old_text(tmp_path):
+    study, committed = with_n(tmp_path / "s30", 30)
+    text = report.limits_text(30)
+    for name, text_of in outputs(study, committed).items():
+        assert f"## What the eval can and cannot show at n = 30\n\n{text}\n" in text_of, name
+        assert "n = 16" not in text_of, name
+
+
+def test_n20_study_has_no_text_and_exits_1_with_a_code(tmp_path, capsys):
+    study, committed = with_n(tmp_path / "s20", 20)
+    assert run_main("--study", str(study), "--public-dir", str(committed)) == 1
+    assert "E-NO-LIMITS-TEXT" in capsys.readouterr().err
+    assert not (study / "report.md").exists() and not (committed / "report-public.md").exists()
+
+
+def test_a_temporary_data_folder_with_an_n13_text_serves_n13(tmp_path, monkeypatch):
+    data = tmp_path / "data"
+    data.mkdir()
+    invented = "**It can show:**\n- An invented limits text for thirteen cases.\n"
+    (data / "limits-text-n13.md").write_text(invented, encoding="utf-8")
+    monkeypatch.setattr(report, "DATA_DIR", data)
+    assert report.limits_file(13) == "limits-text-n13.md" and report.limits_file(16) is None
+    study, committed = with_n(tmp_path / "s13", 13)
+    for name, body in outputs(study, committed).items():
+        heading = "## What the eval can and cannot show at n = 13"
+        assert f"{heading}\n\n{invented.rstrip()}\n" in body, name
+
+
+@pytest.mark.parametrize(("n", "cases"), [(30, 6), (16, 3)])
+def test_the_range_sentence_gives_the_case_count_of_the_studys_n(tmp_path, n, cases):
+    study, committed = with_n(tmp_path / f"r{n}", n, range_flag=True)
+    sentence = (
+        f"  - The range exceeds 0.20 ({cases} cases): differences between this arm and any "
+        "other below that size cannot be called."
+    )
+    out = outputs(study, committed)
+    assert out["report.md"].count(sentence) == 2  # one per arm
+    assert out[f"summary-{V0}.md"].count(sentence) == 1
+    assert out["report-public.md"].count(sentence) == 2
+    assert out["report.md"].count("The range exceeds") == 2
 
 
 # ---------------------------------------------------------------- freeze_root (M10)

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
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
