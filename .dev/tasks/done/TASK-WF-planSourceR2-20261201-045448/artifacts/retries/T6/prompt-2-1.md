Review one task for spec compliance.

Task brief: ## Task 6: Score the 36 items, fit the bands and add the band rule

Depends on: Task 4, Task 5

First check that the sha256 in `./artifacts/ledger.txt` still matches `./artifacts/reference-bands.md`. Then, before anything else, the main agent writes `./artifacts/issue-inputs.json` from `facts.json` (fields number, title, type, labels, body size, referenced issues, `areas_named`) plus the raw issue body fetched with the read-only `gh issue view <N> --json body` for each of the 36 items, with no `pr` block, no closing text, no state reason and no comment count (M-02). It then hands scoring to a fresh subagent that receives only `issue-inputs.json` and the factor definitions of the framework document, and that writes `./artifacts/scores.md`: one row per item with the seven factor scores and a `fields used` column (Breadth is scored from `areas_named`). `scores.md` lists the files that scorer read; blindness is instructed, not enforced, and the framework document says so (M-02). Append the sha256 of `scores.md` to `./artifacts/ledger.txt`. Then fit the band thresholds and override rules on the 24 `fit` items against their reference bands, freeze them, and report agreement on the 12 `holdout` items without changing the thresholds. Add `band(scores)` to `scripts/complexity_facts.py` implementing the final rule (sum thresholds plus overrides, Trivial floor), and add to the framework document the sections Bands (exact thresholds, overrides, Trivial) and Labelled set (a table with columns item, kind, outcome, the seven scores, sum, computed band, reference band, split and evidence). A computed Trivial counts as agreeing with a reference Simple and is reported separately. Report agreement as counts for all items, for fit and holdout, for items with and without a closing pull request, and for the `answered-no` items, list every disagreeing row, and state that one agent made all labels, that the thresholds are provisional, that bodies may have been edited after filing (8 of the 36 were: 517, 780, 607, 523, 323, 571, 574, 575) and agreement is reported for those items separately, that referenced issues feed both the bands of items without a pull request and the scores (M-02), that the fields are present-day values and not reconstructed filing-time evidence, and that Clay or a reviewer must re-score 5 items to within one band.

Acceptance criteria:
T6.AC1: The ledger shows the reference-bands hash unchanged and the `scores.md` hash logged before the Bands section exists in the document; `./artifacts/scores.md` has a `fields used` column that names no `pr` field and lists the files the scorer read (M-02).
T6.AC2: The framework's Labelled set table has 36 rows with at least 5 per kind, and the document states the agreement counts listed above and every disagreeing row.
T6.AC3: `band` in `scripts/complexity_facts.py` returns, for every Labelled set row, the computed band the table shows.
Global constraints: - Python only through UV (`uv run pytest`, `uv run python`, `uv run ruff`). No live Jev call and no paid model run.
- GitHub is read-only: `gh issue view`, `gh issue list`, `gh pr view` and `gh api` GET calls on IronbellyOrg/IronClaude are allowed on any issue whatever its state (the sibling issues 721, 898, 899, 930, 921, the evidence issues 923, 520, 549, 611, 346, and the labelled items). No comment, label, edit, close or any other write. Open issues are read, never scored or relabelled; the labelled set uses closed issues only.
- Do not edit the claim rubric (`src/superclaude/skills/sc-issue-protocol/refs/claim.md`), the Complexity field logic (`refs/labels.md`), any issue template, or any file of the sibling issues 721, 898, 899, 930 and 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged, and so is `.dev/issues/923/` (M-01). Review folders under `.dev/reflect/` stay on disk, are not staged and are not part of the change set.
- Delivery files: `scripts/complexity_facts.py`, `tests/complexity_facts/__init__.py`, `tests/complexity_facts/test_complexity_facts.py`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`. Evidence goes under `./artifacts/` of this package.
- The area rule is one rule, defined in Task 1 and stated in Task 5: product areas only. `src/superclaude/skills/<name>/...` is `skills/<name>`; `src/superclaude/cli/<name>/...` is `cli/<name>`; every other file under `src/superclaude/` (flat folders agents, commands, core, hooks, and the top-level files of skills and cli) is `<first folder under src/superclaude>`; `docs/...` is `docs`; `scripts/...` is `scripts`; any other first segment (for example `.github`) is its own area; paths under `tests/` are reported as `tests`, paths under `.dev/` and `plugins/` and files at the repository root as `meta`, and `tests` and `meta` never count as an area.
Start sha: 26afcc986704aed15608783b960a740d6908f92c
Diff against the start snapshot: Changed file scripts/complexity_facts.py (diff against the start snapshot):
diff --git a/scripts/complexity_facts.py b/scripts/complexity_facts.py
index a97478c5d..22c02ff88 100644
--- a/scripts/complexity_facts.py
+++ b/scripts/complexity_facts.py
@@ -75,6 +75,47 @@ def paths_named(text: str) -> list[str]:
     return list(found)
 
 
+FACTORS = (
+    "Size",
+    "Breadth",
+    "Unknowns",
+    "Consequence",
+    "Coupling",
+    "Authority",
+    "Options",
+)
+# Cutoffs fitted on the 24 fit items of the labelled set (docs/reference/complexity-framework.md, "Bands").
+TRIVIAL_MAX_SUM = 3
+SIMPLE_MAX_SUM = 6
+MEDIUM_MAX_SUM = 14
+
+
+def band(scores: Mapping[str, int]) -> str:
+    """Band of the seven factor scores: Trivial, Simple, Medium or Complex (the rule of "Bands")."""
+    missing = [f for f in FACTORS if f not in scores]
+    if missing:
+        raise ValueError(f"missing factor scores: {', '.join(missing)}")
+    if any(scores[f] not in (0, 1, 2, 3) for f in FACTORS):
+        raise ValueError("every factor score must be 0, 1, 2 or 3")
+    total = sum(scores[f] for f in FACTORS)
+    if (
+        total <= TRIVIAL_MAX_SUM
+        and scores["Consequence"] == 0
+        and scores["Authority"] <= 1
+    ):
+        return "Trivial"
+    if total <= SIMPLE_MAX_SUM:
+        result = "Simple"
+    elif total <= MEDIUM_MAX_SUM:
+        result = "Medium"
+    else:
+        result = "Complex"
+    # override: a change with Consequence 3 (data loss, security, spend, cannot be undone) is never Simple
+    if scores["Consequence"] == 3 and result == "Simple":
+        result = "Medium"
+    return result
+
+
 def referenced_issues(text: str, own: int | None = None) -> list[int]:
     """Distinct issue or pull request numbers a text refers to, own number excluded."""
     seen = {int(m) for m in _ISSUE_REF.findall(text or "")}

Changed file docs/reference/complexity-framework.md (sections Bands, Labelled set, Agreement and the Tier rule section, full text):
## Bands

The band is computed from the seven scores by `band` in `scripts/complexity_facts.py`. The cutoffs are on the sum (0 to 21):

| Band | Rule |
|---|---|
| Trivial | Sum 3 or less, and Consequence 0, and Authority 1 or less. A floor below Simple: no template and no plan are needed. In the GitHub Complexity field it is Simple. |
| Simple | Sum 6 or less (and not Trivial) |
| Medium | Sum 7 to 14 |
| Complex | Sum 15 or more |

Override: Consequence 3 makes a Simple result Medium (a change that can lose data, open a security hole, spend real money or cannot be undone is never Simple). Nothing else overrides the sum.

How the cutoffs were set, in this order:

1. Reference bands for the 36 labelled items were written first, from outcome evidence only (the pull request size and areas, comment and review counts and the closing text), and frozen: `artifacts/reference-bands.md`, with its sha256 in `artifacts/ledger.txt`. Every third item is a `holdout` item (12), the rest are `fit` items (24).
2. The main agent wrote `artifacts/issue-inputs.json` from the facts: number, title, kind, labels, body size, referenced issues, the areas the body names and the raw body. It holds no pull request block, no closing text, no state reason and no comment count.
3. A fresh subagent, given only that file and the factor definitions, scored the seven factors of every item (`artifacts/scores.md`, hash in the ledger). That file lists what the scorer read and names the fields it used for each row; none is a pull request field. Blindness is an instruction to the scorer, not something enforced: the scorer had shell tools and says in its file that it kept to the instruction. The body of an item can still tell how it ended (an issue may name its own fix).
4. The cutoffs were fitted on the 24 fit items only, by trying every pair of sum cutoffs and keeping the pair with the most items in their reference band. The best pair agreed on 12 of 24 fit items, and several Medium cutoffs (12, 14, 15, 19, 20) tied; 14 was chosen so that Complex starts at 15 of 21. The 12 holdout items were then checked and the cutoffs were not changed.
5. One thing went against the order above: while fitting, the listing of all 36 sums was printed once next to the reference bands, so the holdout reference bands were seen before the cutoffs were chosen. The choice itself came from the fit-only search.

The Trivial floor is the same condition as the tier None below, so Trivial and None are one rule. No labelled item has a sum under 4, so the floor is not tested by any example, and the Consequence override changes no labelled item. Both are reasoned, not validated.

## Labelled set

36 closed issues of this repository, 8 bugs, 9 features, 6 tasks, 7 decisions and 6 questions, picked from the closed issues for the five kinds. The kind follows the rule of the plan (see `artifacts/facts-notes.md`). `outcome` is `done` or `answered-no` (a decision or question closed as not planned, where the closure is the answer). The `evidence` column names the criterion that fixed the reference band; the full evidence of each row is in `artifacts/reference-bands.md`. The scores are the scorer's, unchanged.

| item | kind | outcome | Size | Breadth | Unknowns | Consequence | Coupling | Authority | Options | sum | computed band | reference band | split | evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 545 | bug | done | 1 | 3 | 0 | 0 | 1 | 0 | 0 | 5 | Simple | Simple | fit | none reached |
| 404 | bug | done | 1 | 2 | 1 | 1 | 1 | 0 | 0 | 6 | Simple | Simple | fit | none reached |
| 387 | bug | done | 2 | 1 | 1 | 2 | 2 | 0 | 1 | 9 | Medium | Simple | holdout | none reached |
| 517 | bug | done | 2 | 1 | 1 | 2 | 1 | 0 | 2 | 9 | Medium | Complex | fit | 10+ comments |
| 780 | bug | done | 2 | 0 | 3 | 2 | 3 | 2 | 2 | 14 | Medium | Medium | fit | 6-9 comments |
| 607 | bug | done | 3 | 3 | 1 | 2 | 0 | 0 | 2 | 11 | Medium | Medium | holdout | 100-299 counted lines |
| 566 | bug | done | 2 | 1 | 1 | 2 | 2 | 0 | 1 | 9 | Medium | Complex | fit | 2+ pull requests |
| 456 | bug | done | 1 | 2 | 1 | 1 | 1 | 0 | 1 | 7 | Medium | Medium | fit | 2-3 counted areas |
| 926 | feature | done | 2 | 3 | 2 | 2 | 1 | 1 | 1 | 12 | Medium | Complex | holdout | 4+ counted areas |
| 523 | feature | done | 2 | 2 | 1 | 2 | 3 | 2 | 1 | 13 | Medium | Simple | fit | none reached |
| 330 | feature | done | 2 | 2 | 3 | 2 | 0 | 0 | 1 | 10 | Medium | Medium | fit | 2-3 counted areas |
| 438 | feature | done | 2 | 2 | 2 | 2 | 2 | 0 | 2 | 12 | Medium | Complex | holdout | 4+ counted areas |
| 305 | feature | done | 3 | 2 | 3 | 2 | 0 | 0 | 3 | 13 | Medium | Complex | fit | file list cut, 100+ files, 5+ commits |
| 323 | feature | done | 3 | 3 | 3 | 2 | 0 | 2 | 3 | 16 | Complex | Complex | fit | 10+ comments |
| 375 | feature | done | 2 | 2 | 2 | 2 | 0 | 0 | 2 | 10 | Medium | Medium | holdout | file list cut, 100+ files |
| 891 | feature | done | 3 | 3 | 2 | 2 | 3 | 2 | 1 | 16 | Complex | Complex | fit | 2+ pull requests |
| 922 | task | done | 2 | 3 | 1 | 1 | 2 | 0 | 0 | 9 | Medium | Medium | fit | 2-3 counted areas |
| 610 | task | done | 0 | 2 | 0 | 0 | 1 | 0 | 1 | 4 | Simple | Medium | holdout | 2-3 counted areas |
| 703 | task | done | 2 | 3 | 1 | 1 | 3 | 1 | 1 | 12 | Medium | Medium | fit | 6-9 comments |
| 60 | task | done | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 5 | Simple | Complex | fit | 4+ counted areas |
| 324 | task | done | 2 | 3 | 2 | 2 | 0 | 2 | 3 | 14 | Medium | Simple | holdout | none reached |
| 239 | task | done | 2 | 3 | 2 | 2 | 0 | 1 | 1 | 11 | Medium | Simple | fit | none reached |
| 357 | feature | done | 2 | 2 | 1 | 2 | 0 | 0 | 2 | 9 | Medium | Complex | fit | 300+ counted lines |
| 290 | decision | done | 1 | 2 | 2 | 2 | 0 | 3 | 2 | 12 | Medium | Medium | holdout | 6-9 comments |
| 289 | decision | done | 1 | 2 | 2 | 2 | 0 | 3 | 2 | 12 | Medium | Medium | fit | 2-3 counted areas |
| 580 | decision | answered-no | 1 | 1 | 2 | 1 | 2 | 2 | 2 | 11 | Medium | Medium | fit | answered-no count 4-8 |
| 551 | decision | answered-no | 2 | 2 | 2 | 2 | 1 | 3 | 3 | 15 | Complex | Complex | holdout | answered-no count 9+ |
| 723 | decision | answered-no | 1 | 2 | 2 | 2 | 2 | 3 | 2 | 14 | Medium | Medium | fit | answered-no count 4-8 |
| 826 | decision | done | 1 | 2 | 1 | 2 | 3 | 2 | 2 | 13 | Medium | Complex | fit | 2+ pull requests |
| 571 | decision | done | 2 | 3 | 2 | 3 | 3 | 3 | 3 | 19 | Complex | Complex | holdout | 10+ comments |
| 444 | question | answered-no | 2 | 2 | 3 | 1 | 2 | 0 | 1 | 11 | Medium | Simple | fit | answered-no count 3 or fewer |
| 463 | question | answered-no | 2 | 1 | 3 | 1 | 0 | 0 | 2 | 9 | Medium | Simple | fit | answered-no count 3 or fewer |
| 320 | question | answered-no | 3 | 3 | 3 | 1 | 2 | 0 | 1 | 13 | Medium | Medium | holdout | answered-no count 4-8 |
| 574 | question | done | 3 | 2 | 3 | 3 | 3 | 3 | 2 | 19 | Complex | Medium | fit | closing text of 3+ steps |
| 575 | question | done | 3 | 1 | 3 | 3 | 3 | 3 | 2 | 18 | Complex | Medium | fit | closing text of 3+ steps |
| 573 | question | answered-no | 2 | 3 | 2 | 1 | 2 | 1 | 1 | 12 | Medium | Simple | holdout | answered-no count 3 or fewer |

## Agreement

Agreement means the computed band equals the reference band. A computed Trivial counts as agreeing with a reference Simple and is shown separately. "Within one band" counts a miss by one step as close. "Closing pull request" means a pull request the issue lists as closing it (15 items); the work pull request rows count only the pull requests that did the work, so item 545, whose only closing pull request (640) is a release pull request and was skipped, is in the first pair of rows as "with" and in the second pair as "without".

| Group | Items | Agree | Within one band |
|---|---|---|---|
| all items | 36 | 18 | 35 |
| fit items | 24 | 12 | 23 |
| holdout items | 12 | 6 | 12 |
| with a closing pull request (listed by the issue) | 15 | 9 | 14 |
| without a closing pull request | 21 | 9 | 21 |
| with a work pull request (pr block of the facts) | 14 | 8 | 13 |
| without a work pull request | 22 | 10 | 22 |
| answered-no items | 7 | 4 | 7 |
| done items | 29 | 14 | 28 |
| items with an edited body | 8 | 4 | 8 |
| items with an unedited body | 28 | 14 | 27 |
| kind bug | 8 | 5 | 8 |
| kind feature | 9 | 4 | 9 |
| kind task | 6 | 2 | 5 |
| kind decision | 7 | 6 | 7 |
| kind question | 6 | 1 | 6 |

Computed Trivial rows: 0 (none; the lowest sum is 4).

Every disagreeing row (18 of 36), computed band against reference band:

| item | kind | split | sum | computed | reference |
|---|---|---|---|---|---|
| 387 | bug | holdout | 9 | Medium | Simple |
| 517 | bug | fit | 9 | Medium | Complex |
| 566 | bug | fit | 9 | Medium | Complex |
| 926 | feature | holdout | 12 | Medium | Complex |
| 523 | feature | fit | 13 | Medium | Simple |
| 438 | feature | holdout | 12 | Medium | Complex |
| 305 | feature | fit | 13 | Medium | Complex |
| 610 | task | holdout | 4 | Simple | Medium |
| 60 | task | fit | 5 | Simple | Complex |
| 324 | task | holdout | 14 | Medium | Simple |
| 239 | task | fit | 11 | Medium | Simple |
| 357 | feature | fit | 9 | Medium | Complex |
| 826 | decision | fit | 13 | Medium | Complex |
| 444 | question | fit | 11 | Medium | Simple |
| 463 | question | fit | 9 | Medium | Simple |
| 574 | question | fit | 19 | Complex | Medium |
| 575 | question | fit | 18 | Complex | Medium |
| 573 | question | holdout | 12 | Medium | Simple |

Reference band against computed band (counts):

| reference \ computed | Trivial | Simple | Medium | Complex |
|---|---|---|---|---|
| Simple | 0 | 2 | 7 | 0 |
| Medium | 0 | 1 | 12 | 2 |
| Complex | 0 | 1 | 7 | 4 |

What this says, plainly:

- The sum of the seven scores gets the exact band for 18 of 36 items (12 of 24 on the fit items, 6 of 12 on the holdout items) and is within one band for 35 of 36. That is better than nothing and far from reliable: a person should not treat a computed band as an answer, only as a first estimate to check.
- The labels are not ground truth. They are one agent's reading of how each issue turned out, they were written by the same agent that wrote the framework, and nobody else has checked them. The reference bands use comment counts and pull request counts that reward long discussions, and the scores use only the text of the issue; some disagreement is the labels' fault, not the framework's.
- The cutoffs are provisional. They are the best pair on 24 items and tied with four other pairs; a different sample would move them.
- Bodies may have been edited after filing. 8 of the 36 were (517, 780, 607, 523, 323, 571, 574, 575); the scorer saw the present-day body, which can already hold the outcome. Agreement for these items is reported on its own line in the table above.
- The referenced issues feed both sides: the reference-band writer listed them as part of the evidence (for the items without a pull request they are part of what the band rests on), and the scorer used them for Coupling. No band criterion counts them, but both sides saw them, so the bands and the scores are not fully independent.
- Every field is a present-day value read when this was built. None is reconstructed filing-time evidence.
- **Clay or a reviewer must re-score 5 items** (blind, from the issue text and the factor definitions only) and check that their scores and bands fall within one band of the table. Until that is done the table is one agent's work.

## Tier rule for issue 921 (ready to post, NOT posted)

**This text is not posted to GitHub.** Issue 921 decision D2 was answered by the owner on 2026-11-27: the tier follows complexity as well as scope and not a count of decisions, so ten very simple decisions need no template and one very complex decision needs Full. The text below is written so it can be pasted as a comment on issue 921 or 923 if the owner agrees. Until then an agent asks the owner which tier to use, as the owner said.

Score each decision on its own with the seven factors. The tier of an issue is the highest tier any one of its decisions reaches. The number of decisions never raises the tier: ten decisions that each score None stay None. Read the rows from the top; the first row whose condition holds wins, and Full takes everything the rows above it leave.

| Tier | Factor scores of the highest-scoring decision | What it means |
|---|---|---|
| None | Sum 3 or less, and Consequence 0, and Authority 1 or less | No template: a sentence in the issue is enough |
| Lite | Sum 6 or less, and Consequence 1 or less, and Authority 1 or less | One short block: the question, the pick, the reason |
| Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason |
| Full | Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | The decision needs its own card with options, evidence and a risk line |

Checked on the five illustrative cases above: the bug is None (sum 2), the task is Lite (sum 3 but Consequence 1), the question is Standard (sum 7, above the Lite cutoff of 6), and the feature and the decision are Standard (sum 12 each, Authority 2). The sum cutoffs are the Bands cutoffs: None is the Trivial band, Lite is Simple (sum 6 or less) and Standard is Medium (sum 7 to 14); the Bands section says how they were fitted and how weak the fit is, so they are provisional. The conditions on single factors (Consequence, Authority, Options with Unknowns) are overrides that a low sum cannot hide.


New files under .dev/tasks/to-do/TASK-WF-planSourceR2-20261201-045448/artifacts/ (Read them): ledger.txt (4 lines), issue-inputs.json, scores.md, reference-bands.md (frozen in Task 4), facts.json. Repair re-check: the agreement groups and the referenced-issues disclosure.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/docs/reference/complexity-framework.md b/docs/reference/complexity-framework.md
index 90ab317e9..55a4628bd 100644
--- a/docs/reference/complexity-framework.md
+++ b/docs/reference/complexity-framework.md
@@ -270,15 +270,17 @@ The Trivial floor is the same condition as the tier None below, so Trivial and N
 
 ## Agreement
 
-Agreement means the computed band equals the reference band. A computed Trivial counts as agreeing with a reference Simple and is shown separately. "Within one band" counts a miss by one step as close.
+Agreement means the computed band equals the reference band. A computed Trivial counts as agreeing with a reference Simple and is shown separately. "Within one band" counts a miss by one step as close. "Closing pull request" means a pull request the issue lists as closing it (15 items); the work pull request rows count only the pull requests that did the work, so item 545, whose only closing pull request (640) is a release pull request and was skipped, is in the first pair of rows as "with" and in the second pair as "without".
 
 | Group | Items | Agree | Within one band |
 |---|---|---|---|
 | all items | 36 | 18 | 35 |
 | fit items | 24 | 12 | 23 |
 | holdout items | 12 | 6 | 12 |
-| with a closing pull request | 14 | 8 | 13 |
-| without a closing pull request | 22 | 10 | 22 |
+| with a closing pull request (listed by the issue) | 15 | 9 | 14 |
+| without a closing pull request | 21 | 9 | 21 |
+| with a work pull request (pr block of the facts) | 14 | 8 | 13 |
+| without a work pull request | 22 | 10 | 22 |
 | answered-no items | 7 | 4 | 7 |
 | done items | 29 | 14 | 28 |
 | items with an edited body | 8 | 4 | 8 |
@@ -328,7 +330,7 @@ What this says, plainly:
 - The labels are not ground truth. They are one agent's reading of how each issue turned out, they were written by the same agent that wrote the framework, and nobody else has checked them. The reference bands use comment counts and pull request counts that reward long discussions, and the scores use only the text of the issue; some disagreement is the labels' fault, not the framework's.
 - The cutoffs are provisional. They are the best pair on 24 items and tied with four other pairs; a different sample would move them.
 - Bodies may have been edited after filing. 8 of the 36 were (517, 780, 607, 523, 323, 571, 574, 575); the scorer saw the present-day body, which can already hold the outcome. Agreement for these items is reported on its own line in the table above.
-- The referenced issues feed the scores (Coupling) and are listed as evidence for the items that have no pull request; no band criterion counts them.
+- The referenced issues feed both sides: the reference-band writer listed them as part of the evidence (for the items without a pull request they are part of what the band rests on), and the scorer used them for Coupling. No band criterion counts them, but both sides saw them, so the bands and the scores are not fully independent.
 - Every field is a present-day value read when this was built. None is reconstructed filing-time evidence.
 - **Clay or a reviewer must re-score 5 items** (blind, from the issue text and the factor definitions only) and check that their scores and bands fall within one band of the table. Until that is done the table is one agent's work.
 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T6.AC2 at=docs/reference/complexity-framework.md:280 anchor="items with and without a closing pull request" chk=y,y,n,n family=agreement-group-definition first=A1 origin=new: the with and without rows are 14 and 22 (pr block) while 15 and 21 items list a closing pull request; item 545 has only a release pull request and is not explained.
F1.2 sev=blocking trigger=B4 ac=scope at=docs/reference/complexity-framework.md:331 anchor="referenced issues feed both the bands of items without a pull request and the scores" chk=n,n,n,y family=m02-referenced-issues-disclosure first=A1 origin=new: the document says no band criterion counts the referenced issues; the required disclosure says they feed both the bands and the scores, and reference-bands.md line 3 lists them as evidence.
Saved-probe re-check hit locations (may be empty): agreement group rows and the sentence above them
the referenced-issues bullet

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
