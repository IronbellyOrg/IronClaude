8fe147b3886942a8d4f8ec4d262299929c0cc45a
Review one task for spec compliance.

Task brief: ## Task 7: Write the one result file

Depends on: Task 6

Write `.dev/issues/1731/research/winning-form.md` for the issue 1728 worker and for a reader coming in blind. It opens with `## In plain words` (`Background:`, `What each answer does:`, `Risks:`). Then: the winner or the present-form fallback, with the exact questions, criteria, entry rule, order, batch size and limit; what the trial script must change to use it (for the fallback, its questions must carry the issue line again, the four-copy form, because the script now sends one copy); the figures of every form in both steps; the sizes written before each paid step; the five steps of the issue (M2: define at most six forms and fix the winner rule before any paid call; build the small samples from saved rulings and add offline tests; record each paid step's size and purpose, run one case, project, then run the sample and full-list steps; record the five measures and apply the fixed rule; put the winning form or fallback into the trial script, which the coordinator changed so that this issue only writes it here and the issue 1728 worker puts it in) and their limits, including the one-case projection, with any that did not run and why; the winner rule as frozen. It states that the figures are tuning results on pairs already seen. It gives the measured repeat figures: between identical saved requests a score moved by up to 0.19, and a protected issue's by up to 0.08, so a narrow miss at the limit may be noise. If the winner's limit is above 0.23, it says that the raised limit is tuned on pairs already seen and that the trial stores all scores, so it can be checked.

The trial script and its test are not edited here; the issue 1728 worker does that before the switch-on, so that worker's build is not stopped. End the task by sending the coordinator the file's path and asking that the switch-on wait until the form is in (M5).

Covers: REQ-1731003, REQ-1731001

Acceptance criteria:

- The file holds the exact form and limit in a shape that can be copied into the trial script, and its figures equal those of the `score` output.
- It holds no issue title, body, index line or per-issue score.
- It records each of the five steps with its limits and states the one-case projection, or says why one is missing (M2).
- The estimated tokens of one filing on the full list under the chosen form are stated against the trial script's limits (`FILING_TOKENS`, `REQUEST_TOKENS`, `QUESTION_TOKENS`).
- Every file this task changed is one of the allowed files in Constraints, and `git check-ignore` prints the path of a raw file in `research/data/` (M10).

AC ids: T7.AC1 = bullet 1; T7.AC2 = bullet 2; T7.AC3 = bullet 3; T7.AC4 = bullet 4; T7.AC5 = bullet 5

(Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/TASK-WF-issueSummary-20261224-032925.md)

Explicit instructions on this task from the coordinator, also binding:
# Coordinator message after the sample steps (2026-12-24, verbatim)

"Coordinator (issue 1731): both sample steps are done, 6,596,974 Jev tokens in all, no stop. The frozen rule gives order=[], advance=[], winner=A: no form beats the present one, so nothing goes to the full list. Run score yourself for the figures (B to F passed, but with longer lists: 1101, 1394, 747, 1515 and 771 against 412). Finish Task 5, record Task 6 as 'nothing sent, the present form stays', and write Task 7. Put one fault of my rule in it: the other forms had to take off the 0.08 margin and the present form kept 0.23 without one. I compared all six on equal terms from the saved scores, without a call; script and output: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/investigations/jev-forms-equal-terms-1731-20261224.py and .txt. The result holds: with the same margin the present form lists 510 and the best other one (D) 747; with no margin 379 against 445 (D) and 512 (F). Please check that and give it as exploratory. Say also what it suggests: repeating the issue text in each question seems to lift the weakest matches, and D keeps nearly the same list for about 61 percent of the tokens only if two of the 111 protected issues may be lost. For issue 1728: the trial script needs the four-copy form back; give the exact request shape, limit 0.23, and the token estimate of one filing on today's list against its limits (1,000,000 a filing may be too low). Then the final review; tell me when it has passed."

Global constraints: ## Constraints

- Coordinator direction, 2026-12-24, which narrows ./source.md: "This issue changes no file of issue 1728. Its result is one file with the winning request form (questions, criteria, entry text, order, limit) and the measured figures. The issue 1728 worker, who is building jev_trial.py now, puts the form in and updates the test that pins the wording."
- Coordinator direction, 2026-12-24: the present form is the four-copy form measured by the study of issue 1104. Its saved results are the reference; it is never sent again.
- There are 57 pair runs but 43 different pairs. Tune on the 43 pairs (sets `s0` and `holdout`). Sets `s1k` and `s10k` are never read: they are larger than the real issue list and hold issues of another repository.
- Those 43 pairs are only 31 different checks (one new issue against one issue list: 14 in `s0`, 17 in `holdout`). Send each check once and score all its pairs from it.
- Allowed files: `.dev/issues/1731/research/`, `tests/skills/test_issue_jev_forms*.py`, and this package. The folder `.dev/issues/1104/research/` and the raw data folder of that study (named in ./source.md, "Relevant files and systems") are read-only.
- Paid calls are run only by the coordinator. A task that needs one asks the coordinator with the exact command and waits for the answer. The executor never sends a request to Jev.
- Limits: at most 5 million Jev input tokens per form in the sample step and 40 million in all. No made-up issues, nothing above the real issue list, no retry loop, stop on HTTP 402 or a rate limit.
- No large-model call of any kind, and no GLM model anywhere. Only the saved rulings are used.
- Issue text, raw replies and per-issue scores stay in `.dev/issues/1731/research/data/`, which ignores itself in git. Only counts and totals go into tracked files.
- The Jev address and key are read from the environment variables `JEV_API_URL` and `JEV_API_KEY`. Neither value is printed, logged or written anywhere.
- Results on these pairs are tuning results, never proof of accuracy on new filings.
- Coordinator direction, 2026-12-24, which replaces the winner rule the issue was filed with (reason given: "Jev costs a few cents a filing, the larger model that reads Jev's list is the real cost"): "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."
Start sha: 8fe147b3886942a8d4f8ec4d262299929c0cc45a
Diff against the start snapshot: 
diff --git a/.dev/issues/1731/research/equal_terms.py b/.dev/issues/1731/research/equal_terms.py
new file mode 100644
index 000000000..ab26ff32a
--- /dev/null
+++ b/.dev/issues/1731/research/equal_terms.py
@@ -0,0 +1,95 @@
+"""Exploratory, made after the result was known: all six forms on the same terms.
+
+``equal_terms.py <study data folder>`` reads the saved sample records of this freeze and
+the present form's saved records. It sends nothing and prints counts only.
+"""
+
+from __future__ import annotations
+
+import importlib.util
+import statistics
+import sys
+from pathlib import Path
+
+sys.dont_write_bytecode = True
+HERE = Path(__file__).resolve().parent
+spec = importlib.util.spec_from_file_location("jev1731_score", HERE / "jevscore.py")
+jevscore = importlib.util.module_from_spec(spec)
+sys.modules[spec.name] = jevscore
+spec.loader.exec_module(jevscore)
+study = jevscore.study
+
+
+def main(data: Path) -> None:
+    checks = jevscore.load_checks(data)
+    freeze = study.sha256_file(HERE / "freeze.json")
+    scores = {
+        "A": {
+            (c.key, n): c.present[n]
+            for c in checks
+            for n in jevscore.sample(c)
+            if n in c.present
+        }
+    }
+    for form in jevscore.forms.FORMS:
+        records = jevscore.load_results(
+            HERE / "data/results", form, "sample", checks, freeze
+        )
+        if len(records) != len(checks):
+            raise SystemExit(f"form {form}: {len(records)} of {len(checks)} checks")
+        scores[form] = {
+            (key, int(n)): max(answers.values())
+            for key, record in records.items()
+            for n, answers in record["answers"].items()
+        }
+    protected = [(c.key, n) for c in checks for n in sorted(c.protected)]
+    targets = [(c.key, t) for c in checks for t in c.targets]
+    marked = [(c.key, n) for c in checks for n in sorted(c.marked)]
+
+    def row(form: str, limit: float) -> str:
+        kept = {k for k, s in scores[form].items() if s >= limit}
+        return (
+            f"limit={limit:.2f} list_total={len(kept)} "
+            f"protected_lost={sum(k not in kept for k in protected)} "
+            f"targets={sum(k in kept for k in targets)}/{len(targets)} "
+            f"marked={sum(k in kept for k in marked)}/{len(marked)}"
+        )
+
+    print(f"sample issues={len(scores['B'])} protected={len(protected)}")
+    for margin in (0.08, 0.0):
+        print(f"same margin for all six: {margin:.2f}")
+        rule = jevscore.LIMIT_RULE | {"margin": margin}
+        for form, found in scores.items():
+            limit = study.threshold_for([found[k] for k in protected], rule)
+            print(f"  {form} {row(form, limit)}")
+    print("form D when the weakest protected issues may be lost")
+    weakest = sorted(scores["D"][k] for k in protected)
+    for lose in (1, 2, 3):
+        print(f"  may_lose={lose} {row('D', weakest[lose])}")
+    print("at the present limit 0.23")
+    for form in scores:
+        print(f"  {form} {row(form, jevscore.PRESENT_LIMIT)}")
+
+    # A and B ask the same words; A repeats the issue line in each question. The groups
+    # are picked without favouring either form (the 20 lowest by the two added up).
+    known = [(c.key, n) for c in checks for n in sorted(c.known)]
+    known = [k for k in known if k in scores["A"] and k in scores["B"]]
+    others = [k for k in scores["B"] if k not in set(known) and k in scores["A"]]
+    for name, keys in (
+        (
+            "the 20 weakest targets or saved matches",
+            sorted(known, key=lambda k: scores["A"][k] + scores["B"][k])[:20],
+        ),
+        ("all targets or saved matches", known),
+        ("all other sample issues", others),
+    ):
+        gaps = [scores["A"][k] - scores["B"][k] for k in keys]
+        print(
+            f"A minus B, {name}: issues={len(gaps)} "
+            f"A_higher={sum(g > 0 for g in gaps)} B_higher={sum(g < 0 for g in gaps)} "
+            f"median={statistics.median(gaps):+.2f}"
+        )
+
+
+if __name__ == "__main__":
+    main(Path(sys.argv[1]))
diff --git a/.dev/issues/1731/research/winning-form.md b/.dev/issues/1731/research/winning-form.md
new file mode 100644
index 000000000..9c621f432
--- /dev/null
+++ b/.dev/issues/1731/research/winning-form.md
@@ -0,0 +1,168 @@
+# Request form for the duplicate check: the present form stays
+
+## In plain words
+
+Background: issue 1731 tried five other ways of asking Jev (TypeSafe's decision model, `jev-1.14.0`) which existing issues match a new one. None beat the present way.
+What each answer does: No answer needed. The issue 1728 worker puts the present form back into the trial script (section "What the trial script must change") before the trial is switched on.
+Risks: the script's 1,000,000 token limit per filing is close: today's list is estimated at about 911,000, and the script would refuse every filing at about 750 issues. All figures are tuning results on pairs already seen, not proof of accuracy on new filings.
+
+## Result
+
+No form advanced from the sample step, so nothing was sent on the full list. The present form `A` stays, at score limit 0.23.
+
+Why: under the frozen rule a form with a longer list than the present form cannot win, and all five had longer lists on the sample (1,101, 1,394, 747, 1,515 and 771 issues, against 412).
+
+## The form to use
+
+This is the four-copy form measured by the study of issue 1104: the issue's line is repeated inside each of its four questions.
+
+One request:
+
+```json
+{
+  "model": "jev-1.14.0",
+  "state": {"new_issue": "<the description without its heading line>"},
+  "questions": {
+    "i<number>_shared_work": {
+      "type": "noul",
+      "instructions": {"existing_issue": "<that issue's index line>", "question": "<question text>"},
+      "criteria": {"true": "<true text>", "false": "<false text>"}
+    }
+  }
+}
+```
+
+Each issue has four such entries, with the ids `i<number>_shared_work`, `i<number>_same_code`, `i<number>_needs_existing` and `i<number>_needed_by_existing`.
+
+The texts, word for word:
+
+| Name | Question | True means | False means |
+|---|---|---|---|
+| `shared_work` | Would finishing `existing_issue` also finish part of the work that `new_issue` asks for? | Some of what `new_issue` asks for would then already be done. | All of what `new_issue` asks for would still be left to do. |
+| `same_code` | Would the work in `existing_issue` change a command, file or component that the work in `new_issue` also changes? | Both name, or clearly need to change, one particular command, file or component. | They change different things, or share only general words such as issue, agent, skill, test or docs. |
+| `needs_existing` | Does the work in `new_issue` have to wait for the work in `existing_issue`? | `new_issue` uses something that `existing_issue` has still to build, fix or decide. | `new_issue` can be done today without anything from `existing_issue`. |
+| `needed_by_existing` | Does the work in `existing_issue` have to wait for the work in `new_issue`? | `existing_issue` uses something that `new_issue` has still to build, fix or decide. | `existing_issue` can be done today without anything from `new_issue`. |
+
+- **Entry rule:** each issue's line is `index_line(record)` from `fetch_candidates.py`, unchanged. A line that `kinds_found` flags as secret-like is left out.
+- **Order:** ascending issue number.
+- **Batch size:** 32 issues (128 questions) a request.
+- **Limit:** an issue is on Jev's list when any of its four answers is 0.23 or more.
+
+## What the trial script must change
+
+`jev_trial.py` now sends each issue line once, in the request's state, and each question points to it. That is form `B`, which lost. It must send the four-copy form again:
+
+1. In `build_requests`, make the state `{"new_issue": new_issue}` only, with no `existing_issues`.
+2. In `_question`, put the issue's index line itself in `instructions.existing_issue`, not the pointer `existing_issues.i<number>`.
+3. Keep `QUESTIONS`, `entry_text`, `BATCH = 32`, `LIMIT = 0.23` and the withheld rule as they are.
+4. Update the test in `tests/skills/test_issue_jev_trial.py` that pins the request shape.
+
+## Size of one filing against the script's limits
+
+Worked out without any request, with the script's own estimate (request bytes divided by 3.5), on the study's saved list of today's issues (658).
+
+| Limit in the script | Value | Four-copy form on 658 issues |
+|---|---|---|
+| `FILING_TOKENS` | 1,000,000 | about 875,000 (21 requests) |
+| `REQUEST_TOKENS` | 60,000 | largest request about 47,200 |
+| `QUESTION_TOKENS` | 28,000 | state plus the longest question about 800 |
+
+The repository had 685 issues on 2026-12-24, which scales to about 911,000. The script refuses a filing (`over_token_limit`) above 1,000,000, which this form reaches at about 750 issues. Raising `FILING_TOKENS` to 2,000,000 covers about 1,500 issues. That is a change for the coordinator or owner to decide. The study's reported use was about 1,305 tokens an issue, so the estimate is close to real use. The one-copy form would be about 451,000.
+
+## Figures of every form
+
+A *check* is one new issue against one issue list. The 43 pairs make 31 checks. A *target* is the existing issue of a pair. A *saved match* is an issue the study's large model ruled Overlap or Duplicate. A *protected* issue is a target or saved match that the present form keeps.
+
+### Sample step (1,973 sampled issues over 31 checks)
+
+| Form | What it changes | Targets kept | Saved matches kept | List median | List total | Jev tokens | Screen seconds | Limit | Result |
+|---|---|---|---|---|---|---|---|---|---|
+| `A` present | nothing (saved results, not sent again) | 42/43 | 95/96 | 12 | 412 | 21,558,442 (full list) | 50.9 (full list) | 0.23 | pass |
+| `B` one copy | each issue line sent once | 43/43 | 96/96 | 34 | 1,101 | 1,308,775 | 7.2 | 0.10 | pass |
+| `C` three questions | `B` without `needs_existing` | 43/43 | 96/96 | 47 | 1,394 | 1,110,932 | 7.5 | 0.08 | pass |
+| `D` shared work first | `B` in two passes; the other three questions only if the first answer is 0.05 or more | 43/43 | 96/96 | 23 | 747 | 1,578,896 | 13.6 | 0.13 | pass |
+| `E` richer entry | `B` with the body's list items in the line | 43/43 | 96/96 | 51 | 1,515 | 1,378,381 | 8.0 | 0.08 | pass |
+| `F` shorter wording | `B` with shorter texts | 43/43 | 96/96 | 23 | 771 | 1,219,990 | 6.9 | 0.19 | pass |
+
+"Pass" means every check is complete and every protected issue reaches the form's limit. It does not mean the form can win.
+
+### Full list
+
+| Form | Targets kept | Saved matches kept | List median | List total | Jev tokens | Screen seconds | Limit | Result |
+|---|---|---|---|---|---|---|---|---|
+| `A` present (saved) | 42/43 | 95/96 | 82 | 2,531 | 21,558,442 | 50.9 | 0.23 | pass, stays |
+| `B` to `F` | not sent | not sent | not sent | not sent | not sent | not sent | not set | no form advanced |
+
+## Sizes written before each paid step
+
+| Step | Forms | Checks | Requests | Estimated tokens | Decision it could change |
+|---|---|---|---|---|---|
+| Sample, first check | `B` to `F` | 1 | 12 | 214,133 | which forms are worth sampling, and whether one or two can fit on the full list |
+| Sample, the rest | `B` to `F` | 30 | 396 | 6,709,460 | which one or two forms go to the full list |
+| Full list | none | 0 | 0 | 0 | nothing sent |
+
+Reported use of both sample sends together: 6,596,974 tokens. No send stopped.
+
+## The one-check projection
+
+Worked out afterwards from the saved record of the first check, with the frozen projection rule.
+
+| Form | Tokens of that check | Projected sample step | Projected full list |
+|---|---|---|---|
+| `B` | 39,996 | 1,293,641 | 10,820,557 |
+| `C` | 33,896 | 1,096,341 | 9,170,257 |
+| `D` | 49,848 | 1,619,910 | 13,471,056 |
+| `E` | 42,480 | 1,373,984 | 11,492,581 |
+| `F` | 37,251 | 1,204,856 | 10,077,922 |
+
+The plan asked for this projection to be recorded before the second send was asked for. That did not happen: the second send followed step 2 of `RUNBOOK.md`, and the projection was recorded after it. So it did not decide what was sampled. It could not have changed the choice: the highest projected sample was 1,619,910, against a limit of 5,000,000. After the whole sample the full-list projections were `B` 10,956,688, `C` 9,300,994, `D` 13,098,626, `E` 11,531,297 and `F` 10,214,053.
+
+## The five steps of the issue
+
+| Step | State | Limit that applied |
+|---|---|---|
+| 1. Define at most six forms and fix the winner rule before any paid call | done; frozen in `freeze.json` (sha256 `803bf16a790fb8060d73c3f6f8d8167f05e82342b32e8fe4267ce10edfb9e9d0`) before the first request | six forms |
+| 2. Build small samples from saved rulings and add offline tests | done; per check every target and saved match plus 60 others; tests in `tests/skills/test_issue_jev_forms*.py` | no paid large-model call |
+| 3. Record each paid step's size and purpose, run one case, project, then run the sample and full-list steps | sample step done, but the one-case projection was recorded only after the second send, not before it; full-list step not run, because no form advanced | 5,000,000 a form in the sample step, 40,000,000 in all |
+| 4. Record the five measures and apply the fixed rule | done; winner `A` | the frozen rule |
+| 5. Put the winning form or fallback into the trial script | changed by the coordinator: this issue only writes it here; the issue 1728 worker puts it in; not yet done | no file of issue 1728 changed here |
+
+## The winner rule as frozen
+
+The coordinator's words, 2026-12-24: "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."
+
+Two rulings added before the freeze, the coordinator's words: "1) If the first form's projection does not fit the 40 million, it is skipped and the next form in the order that does fit goes. 2) The present form takes part in the 5 percent tie: a form whose total list is within 5 percent of the present form's wins only with fewer Jev tokens than it; otherwise the present form stays."
+
+## A fault in that rule
+
+The coordinator named it on 2026-12-24: the other forms had to take off the 0.08 margin, and the present form kept 0.23 without one. The rule therefore compared the five forms on harder terms than the present form. The protected set also favours the present form, because it holds only what that form keeps at 0.23.
+
+## Same terms for all six (exploratory)
+
+Made after the result was known, so it does not replace the frozen rule. It uses only saved scores on the sample. Script: `equal_terms.py` beside this file.
+
+| Form | List with the 0.08 margin (limit) | List with no margin (limit) | List at 0.23 | Protected lost at 0.23 (of 111) |
+|---|---|---|---|---|
+| `A` | 510 (0.18) | 379 (0.26) | 412 | 0 |
+| `B` | 1,101 (0.10) | 533 (0.18) | 404 | 3 |
+| `C` | 1,394 (0.08) | 577 (0.16) | 397 | 2 |
+| `D` | 747 (0.13) | 445 (0.21) | 402 | 2 |
+| `E` | 1,515 (0.08) | 608 (0.16) | 429 | 2 |
+| `F` | 771 (0.19) | 512 (0.27) | 613 | 0 |
+
+The result holds: on the same terms the present form still lists the fewest.
+
+## What this suggests, not what it shows
+
+- **Repeating the issue line may help the weakest matches.** `A` and `B` ask the same words, and only `A` repeats the line in every question. `A` keeps all protected issues at 0.26, `B` only at 0.18. Over all 113 targets and saved matches `A` scored higher 61 times and `B` 44; over the other 1,860 sampled issues `B` scored higher 1,141 times and `A` 523. But among the 20 weakest matches each was higher 10 times, and `F`, with one copy and shorter texts, reaches 0.27. So the wording matters too.
+- **`D` comes close for about 61 percent of the tokens, at a price.** At 0.23 it lists 402 against 412 and loses 2 of the 111 protected issues. At 0.22 it lists 427, about 4 percent longer, and loses 1. Its projected full list is 13,098,626 tokens against the present form's reported 21,558,442.
+
+## How far to trust the figures
+
+- These are tuning results on pairs already seen, never proof of accuracy on new filings.
+- Each form was sent once. Between identical saved requests a score moved by up to 0.19, and a protected issue's by up to 0.08, so a narrow miss at a limit may be noise.
+- The present form's figures come from the study's run; the other forms were measured later.
+
+## Files
+
+All under `.dev/issues/1731/research/`: `jevforms.py` (the forms), `jevscore.py` (rule and scorer), `jevrun.py` (runner), `RUNBOOK.md`, `freeze.json`, `sizes.jsonl`, `equal_terms.py`, this file. Raw replies and scores are in `data/`, which git ignores.
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-checks.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-checks.log
new file mode 100644
index 000000000..0a7f9cb78
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-checks.log
@@ -0,0 +1,16 @@
+git check-ignore on a raw file (M10):
+.dev/issues/1731/research/data/ledger.jsonl
+.dev/issues/1731/research/data/results/B/sample/holdout-1104.json
+files changed since the start of task 7 (git diff --name-only, untracked included):
+.dev/issues/1731/research/equal_terms.py
+.dev/issues/1731/research/winning-form.md
+.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/retries/T7/q0-head
+.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-checks.log
+.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-equal-terms.log
+.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-filing-size.log
+.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-filing-size.py
+.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/progress.md
+uv run ruff check .dev/issues/1731/research tests/skills:
+All checks passed!
+uv run pytest tests/skills/test_issue_jev_forms*.py:
+64 passed, 1 warning in 2.44s
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-equal-terms.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-equal-terms.log
new file mode 100644
index 000000000..f1db52348
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-equal-terms.log
@@ -0,0 +1,29 @@
+sample issues=1973 protected=111
+same margin for all six: 0.08
+  A limit=0.18 list_total=510 protected_lost=0 targets=42/43 marked=95/96
+  B limit=0.10 list_total=1101 protected_lost=0 targets=43/43 marked=96/96
+  C limit=0.08 list_total=1394 protected_lost=0 targets=43/43 marked=96/96
+  D limit=0.13 list_total=747 protected_lost=0 targets=43/43 marked=96/96
+  E limit=0.08 list_total=1515 protected_lost=0 targets=43/43 marked=96/96
+  F limit=0.19 list_total=771 protected_lost=0 targets=43/43 marked=96/96
+same margin for all six: 0.00
+  A limit=0.26 list_total=379 protected_lost=0 targets=42/43 marked=95/96
+  B limit=0.18 list_total=533 protected_lost=0 targets=42/43 marked=96/96
+  C limit=0.16 list_total=577 protected_lost=0 targets=42/43 marked=96/96
+  D limit=0.21 list_total=445 protected_lost=0 targets=42/43 marked=96/96
+  E limit=0.16 list_total=608 protected_lost=0 targets=42/43 marked=96/96
+  F limit=0.27 list_total=512 protected_lost=0 targets=42/43 marked=96/96
+form D when the weakest protected issues may be lost
+  may_lose=1 limit=0.22 list_total=427 protected_lost=1 targets=41/43 marked=96/96
+  may_lose=2 limit=0.26 list_total=367 protected_lost=2 targets=41/43 marked=95/96
+  may_lose=3 limit=0.31 list_total=319 protected_lost=3 targets=40/43 marked=94/96
+at the present limit 0.23
+  A limit=0.23 list_total=412 protected_lost=0 targets=42/43 marked=95/96
+  B limit=0.23 list_total=404 protected_lost=3 targets=41/43 marked=94/96
+  C limit=0.23 list_total=397 protected_lost=2 targets=41/43 marked=95/96
+  D limit=0.23 list_total=402 protected_lost=2 targets=41/43 marked=95/96
+  E limit=0.23 list_total=429 protected_lost=2 targets=41/43 marked=94/96
+  F limit=0.23 list_total=613 protected_lost=0 targets=42/43 marked=96/96
+A minus B, the 20 weakest targets or saved matches: issues=20 A_higher=10 B_higher=10 median=+0.00
+A minus B, all targets or saved matches: issues=113 A_higher=61 B_higher=44 median=+0.01
+A minus B, all other sample issues: issues=1860 A_higher=523 B_higher=1141 median=-0.01
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-filing-size.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-filing-size.log
new file mode 100644
index 000000000..c919194d7
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-filing-size.log
@@ -0,0 +1,11 @@
+uv run python -I .dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t7-filing-size.py (builds requests, sends none)
+issues 658 sent 658 withheld 0
+description chars median 693 max 753
+median fixed 32 requests 21 issues_per_request [18, 32] filing_estimate 875357 max_request 47164 max_state_plus_question 785
+median study batches requests 21 issues_per_request [18, 32] filing_estimate 875357 max_request 47164 max_state_plus_question 785
+median one-copy filing_estimate 451154
+longest fixed 32 requests 21 issues_per_request [18, 32] filing_estimate 875767 max_request 47183 max_state_plus_question 805
+longest study batches requests 21 issues_per_request [18, 32] filing_estimate 875767 max_request 47183 max_state_plus_question 805
+longest one-copy filing_estimate 451573
+measured tokens per issue 1304.9 checks 17 list sizes 657 657 scaled to today's list 858607
+gh issue list --repo IronbellyOrg/IronClaude --state all --limit 5000 --json number --jq length (2026-12-24): 685

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/issues/1731/research/winning-form.md b/.dev/issues/1731/research/winning-form.md
index 06a4b319d..9c621f432 100644
--- a/.dev/issues/1731/research/winning-form.md
+++ b/.dev/issues/1731/research/winning-form.md
@@ -115,7 +115,7 @@ Worked out afterwards from the saved record of the first check, with the frozen
 | `E` | 42,480 | 1,373,984 | 11,492,581 |
 | `F` | 37,251 | 1,204,856 | 10,077,922 |
 
-No projection passed 5,000,000 for the sample step, so all five were sampled. After the whole sample the full-list projections were `B` 10,956,688, `C` 9,300,994, `D` 13,098,626, `E` 11,531,297 and `F` 10,214,053.
+The plan asked for this projection to be recorded before the second send was asked for. That did not happen: the second send followed step 2 of `RUNBOOK.md`, and the projection was recorded after it. So it did not decide what was sampled. It could not have changed the choice: the highest projected sample was 1,619,910, against a limit of 5,000,000. After the whole sample the full-list projections were `B` 10,956,688, `C` 9,300,994, `D` 13,098,626, `E` 11,531,297 and `F` 10,214,053.
 
 ## The five steps of the issue
 
@@ -123,7 +123,7 @@ No projection passed 5,000,000 for the sample step, so all five were sampled. Af
 |---|---|---|
 | 1. Define at most six forms and fix the winner rule before any paid call | done; frozen in `freeze.json` (sha256 `803bf16a790fb8060d73c3f6f8d8167f05e82342b32e8fe4267ce10edfb9e9d0`) before the first request | six forms |
 | 2. Build small samples from saved rulings and add offline tests | done; per check every target and saved match plus 60 others; tests in `tests/skills/test_issue_jev_forms*.py` | no paid large-model call |
-| 3. Record each paid step's size and purpose, run one case, project, then run the sample and full-list steps | sample step done; full-list step not run, because no form advanced | 5,000,000 a form in the sample step, 40,000,000 in all |
+| 3. Record each paid step's size and purpose, run one case, project, then run the sample and full-list steps | sample step done, but the one-case projection was recorded only after the second send, not before it; full-list step not run, because no form advanced | 5,000,000 a form in the sample step, 40,000,000 in all |
 | 4. Record the five measures and apply the fixed rule | done; winner `A` | the frozen rule |
 | 5. Put the winning form or fallback into the trial script | changed by the coordinator: this issue only writes it here; the issue 1728 worker puts it in; not yet done | no file of issue 1728 changed here |
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T7.AC3 at=.dev/issues/1731/research/winning-form.md:118 anchor=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log:18 chk=n,y,n,n family=projection-order fix=in the projection section and the step 3 row, say the projection was recorded only after the second send, so it did not decide what was sampled, and could not have changed the choice (highest projected sample 1,619,910); remove "so all five were sampled" covers="states the one-case projection" first=A1 origin=new: the file says no projection passed the limit, so all five were sampled, while the run log says the projection was written after the second send.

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
