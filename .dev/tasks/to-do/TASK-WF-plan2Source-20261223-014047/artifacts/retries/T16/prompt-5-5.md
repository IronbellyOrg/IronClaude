331b72e45836afd6f6e78bd77420acf2319b4488
Review one task for spec compliance.

Task brief: ## Task 16: Build the debate and sensitivity stages

Depends on: Task 4, Task 5, Task 15

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 6 and 8; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.2 and 18.3. Create `src/superclaude/cli/review/decide/pipeline/debate.py` (stance briefs and seat mapping: the slot ids `judge`, `advchg`, `advmin` and `advauth` of the resolved panel; sealed advocate outputs; anonymized objections; one rebuttal round; the judge's four criteria fixed in the rubric before the run; options may only be combined as new options; no voting by agent count) and `sensitivity.py`, plus the briefs `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md` and `advocate.md`. The module prepares briefs and validates returned text; the skill drives the Agent calls.

Covers: REQ-917004

Acceptance criteria:
- T16.AC1: A test shows advocate outputs are passed to the judge without the stance names attached to objections, and that the judge brief states the four criteria before any output is attached.
- T16.AC2: (changed by the coordinator, 2026-12-23; it replaces the old criterion "a brief or a result that says a pick won by the number of advocates is rejected") The criterion is met by structure: (1) the judge's recorded reason can only name the four fixed criteria; (2) the text the module itself writes into a brief never holds a number of advocates, a tally or who picked what, tested on the generated briefs for 2, 3 and all-agree cases with neutral input; (3) the judge brief says, before any output is attached, that how many advocates agree is not evidence and must not be a reason; (4) a question or an advocate's text is passed on unchanged and is never refused for its wording. A named test covers (1) to (3) and no word list remains. Added by the coordinator the same day: for an option several advocates propose, the judge is shown one advocate's notes (cost, assumptions), picked from the text alone and never from the seat, so the same input always gives the same brief; the evidence references of all of them are merged without duplicates, in a fixed order, and shown with those notes (intended, not a tally finding); the notes not shown are kept in the saved run files, with a line in the run record that says so (no run record existed before; this task creates run-record.jsonl in the output folder). With each advocate wording the cost differently, the brief for one, two or three supporters has the same shape (one cost line, one set of notes), tested. A malformed judge reply gives the named error, not a raw Python error. The 'do nothing' and 'ask the owner' options on every open card belong to Task 18, not to this task. A combined option is accepted only as a new option with its own id. Stated residual risk, to be measured in a later study and not a gap of this task: an advocate may still mention agreement in prose. Earlier findings that ask for the replaced word check no longer apply under this criterion.
- T16.AC3: The seat mapping uses only the slot ids named above and fails with a named error for a panel file that lacks one.
Global constraints: the plan's `## Constraints` section, quoted in full:
- Authority: the head section of `./source.md` (the refresh of 2026-12-23) binds over every later section of it and over the track files; `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19). The owner's answers are in `.dev/issues/917/owner-direction-20261217-addendum-1.md`, `.dev/issues/917/owner-direction-20261217-addendum-2.md` and `.dev/issues/917/owner-direction-20261217-addendum-3.md` (G-769, SH-1, SH-4, A-1, A-2) (the owner's words are quoted verbatim in their appendices); where an addendum disagrees with a track file or an earlier text, the addendum wins.
- Preconditions from plan 1 (merged by pull requests 1577 and 1621 and test fix 1655): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results and its frozen `analysis-plan.md`. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Built by issue 1623 (pull request 1644) and not rebuilt by this plan: `superclaude asks decide build`, `route`, `reply-text`, `delivered` and `sent` (`src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/cli/asks/decision_decide.py`, reference `docs/reference/decision-ledger.md`); the coordinator's Decide step in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`; the worker contract paragraph "Decide on a relayed Dispatch question (issue 1623)" in `src/superclaude/core/WORKER-CONTRACT.md`; the `[coordinator` prefix, the `re_relay` reopen and the `multi_select` flag of the ask store. The five ask categories `fact`, `prior-answer`, `open-decision`, `high-stakes` and `owner-only` of the ledger are the classes F, P, D, H and N of the design; there is no second class table. Where this plan changes that code it changes it in place.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only; `runner.py` and `calls.py` of the eval package are edited by Task 9 only (`runner.py` in `Run.__init__`, `keys_of` and the dispatch entry, `calls.py` in `read_calls`) (MF-02, MF-03); `SKILL.md` and `commands/decide.md` by Task 7 only; `WORKER-CONTRACT.md` by Task 24 only; `src/superclaude/cli/asks/decision_decide.py`, `src/superclaude/cli/asks/decide_commands.py` and `docs/reference/decision-ledger.md` by Tasks 22 and 25 in that order; `refs/watch.md` of the coordinator protocol by Tasks 23 and 28 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only, and the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py`, `tests/asks/test_decision_decide_commands.py` and `tests/asks/test_decision_decide_docs.py` by Tasks 22 and 25 in that order, each edited in place. Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Task 5 may start once Task 2 is done; every other ordering is in the `Depends on:` lines.
- Owner answers: the owner has answered Q3 (loose), OD-1 to OD-5, B1 (option a), B6 (eval-only unless the 25 percent margin is met), B7 (kept with the 40 percent reversal test) and SH-1 to SH-4. Each task that builds one of them quotes the addendum row that authorizes it and is not gated. Every owner answer (G-769, A-1, A-2 and SH-1 to SH-4 of source section 7 included) is built and cited by its addendum file, and SH-3 stands as written; no gated edit remains. A-1 answered: the repository is treated as public, so real cases and the owner's answers (keys) stay out of every checkout and scores are committed.
- Drafts only, never live (owner, 2026-12-23, chat: "no for now, with a timeline to proceed to straight to workers after a trial period"): no task turns live answering on, and none removes, renames or changes the default of the `--live` switch of `asks decide route`. Every Decide result stays a draft that the coordinator shows to the person. The timeline the owner mentions has not been given and no task invents one.
- Model names are read, not written in: pull request 1654 (open, another person) replaces Claude Opus 5.5 and Claude Sonnet 5.5 with 5.6 in `src/superclaude/cli/review/data/review-tiers.default.json`. A task or a freeze reads that file as it is on the day it runs and records its hash; no task hard-codes a model version as an expected value.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 30, the study 3 run). They are the owner's to start (owner, 2026-12-23): a task that names one prepares everything, makes no live model call, ends with one `DECISION NEEDED:` line that names the run and its ready command, and finishes when the run notes record the owner's start. The ready command of LR-5 and LR-7 includes `eval judge` and the owner's start covers it (LR-6 is outside scoring and has nothing to judge); calibration (`eval calibrate`) is a fourth owner-started step when a study needs it (MF-07). No other task makes a live model call. The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them. The one-week shadow run of source section 4.5 is a host step run by the coordinator, not a task of this plan.
- Frozen numbers: the owner's numbers are named fields of the frozen analysis plans and are hashed with the scorers group: `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (the owner's rule "count 25% fewer bad decisions"; a bad decision is an arm's call that the Track A judges rate worse than the owner's answer, a failed call counting as bad, so bad is 1 minus the not-worse rate Q; `deep-opus` enters the production deep panel only if its bad count is at most 0.75 times that of the best non-Opus configuration on the same cases and its consistency, the share of cases where all repeats agree, is no lower; both fields are defined in the analysis plans of studies 2 and 3 and copied from plan 1's analysis plan), `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (study 2). A change means a rerun, never a rescore. The launcher (the code that builds a `decide` arm's launch profile) is outside the freeze "for now" (owner, 2026-12-22); each analysis plan says so in one line.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest. The shadow results files (SH-4) hold hashes and option ids only, never question or option text.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes. For an arm whose number of calls depends on the data the planned count is a range from the fewest possible calls to its call cap, and the check is that the count lies inside it.
Start sha: 331b72e45836afd6f6e78bd77420acf2319b4488
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T16/diff-5-5.diff (it is `git diff` of the start snapshot tree 331b72e45836afd6f6e78bd77420acf2319b4488 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/pipeline/debate.py b/src/superclaude/cli/review/decide/pipeline/debate.py
index 0043414d6..2d12f6e25 100644
--- a/src/superclaude/cli/review/decide/pipeline/debate.py
+++ b/src/superclaude/cli/review/decide/pipeline/debate.py
@@ -227,6 +227,13 @@ def _keep_unshown(out: Path, rows: list[dict[str, Any]]) -> None:
         contract._write_atomic(record, lines + UNSHOWN_LINE + "\n")
 
 
+def _within(rows_by_seat: dict[str, list[dict[str, Any]]], ids: set[str]) -> dict:
+    """Each seat's rows for the questions of this brief only."""
+    return {
+        s: [r for r in rows if r["card"] in ids] for s, rows in rows_by_seat.items()
+    }
+
+
 def rebuttal_brief(
     slot: str,
     outputs: dict[str, list[dict[str, Any]]],
@@ -235,8 +242,7 @@ def rebuttal_brief(
 ) -> str:
     """The same material, the advocate's own option and the others' objections, unnamed."""
     role, head = _advocate_head(slot)
-    ids = {q["id"] for q in questions}
-    mine = {s: [r for r in rows if r["card"] in ids] for s, rows in outputs.items()}
+    mine = _within(outputs, {q["id"] for q in questions})
     others = _objections({s: rows for s, rows in mine.items() if s != slot})
     own = _pick_keys(mine[slot], ("card", "option"))
     return "\n\n".join(
@@ -272,6 +278,8 @@ def judge_brief(
     Notes the brief leaves out are saved in the run folder `out`."""
     role = _ref_text("roles/judge.md")
     head = role.split("\n## Sensitivity", 1)[0]
+    ids = {q["id"] for q in questions}
+    outputs, rebuttals = _within(outputs, ids), _within(rebuttals, ids)
     answers = _distinct(
         [
             row
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md b/src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md
index 0f340c2d8..7009c9552 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md
@@ -24,7 +24,7 @@ Argue for asking the owner. Challenge any grant that is only assumed and any def
 
 ## First round
 
-For each question give one option, its cost, the assumptions it rests on, and one objection to the other kinds of option that a reader could test.
+For each question give one option, its cost, the assumptions it rests on, and one objection to the other kinds of option that a reader could test. `assumptions` and `evidence_refs` are lists of plain text.
 
 Return only this JSON object:
 `{"cards": [{"card", "option": {"name", "description"}, "cost", "assumptions": [], "objection", "evidence_refs": []}]}`
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
index ce7070605..1be7a0ae8 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
@@ -20,7 +20,7 @@ Rules:
 
 - Keep every option the advocates proposed, with its own id, name and description unchanged, and give each one a comparison entry.
 - To combine options, write the combination as a new option with a new id and list its parts in `combines`. Never rewrite a proposed option.
-- `reason` names, for each option the pick beats, the one criterion that decides it: `cost`, `reversibility`, `evidence` or `owner_fit`. Write the explanation in the comparison.
+- `reason` names, for each other option, the one criterion that decides the pick over it: `cost`, `reversibility`, `evidence` or `owner_fit`. Write the explanation in the comparison.
 - Record every disagreement you cannot settle. Invent no agreement.
 
 Return only this JSON object:
@@ -35,6 +35,8 @@ For each card below, change what its pick rests on and say whether another optio
 - Where conditions interact, also test them together, in one row that names them all.
 - A change that leaves the pick in place still gets its row, with the pick as `alternate_winner`.
 - A card with nothing to vary gets an empty `flips` list.
+- `premises` lists the ids the row changes, including uncertain dependency ids, and is never empty.
+- `alternate_winner` is one of the card's option ids. `trigger` is the event or evidence that would make the change real, and `resolver` is who can settle it. `change`, `trigger` and `resolver` are never empty.
 - `reason` is the one criterion that decides it: `cost`, `reversibility`, `evidence` or `owner_fit`. Explain in `change`.
 
 Return only this JSON object:
diff --git a/tests/skills/test_decide_debate.py b/tests/skills/test_decide_debate.py
index c26aa6273..cb623001d 100644
--- a/tests/skills/test_decide_debate.py
+++ b/tests/skills/test_decide_debate.py
@@ -289,13 +289,17 @@ def test_an_option_carries_only_its_name_and_description_to_the_judge():
             )
 
 
-def test_a_rebuttal_holds_only_the_questions_of_its_batch():
+def test_a_brief_holds_only_the_questions_of_its_batch(out):
     carried = outputs()
     other = {**carried["advchg"][0], "card": "d2", "objection": "About the roof."}
     carried["advchg"].append(other)
     assert "About the roof." not in debate.rebuttal_brief(
         "advmin", carried, QUESTIONS, EVIDENCE
     )
+    answers = {"advchg": [{"card": "d2", "answer": "The roof holds."}]}
+    judged = debate.judge_brief(QUESTIONS, EVIDENCE, carried, answers, out)
+    assert "About the roof." not in judged and "The roof holds." not in judged
+    assert len(options_of(judged)) == 3
     six = [{**QUESTIONS[0], "id": f"d{i}"} for i in range(1, 7)]
     with pytest.raises(debate.DebateError, match="E-BATCH"):
         debate.rebuttal_brief("advmin", outputs(), six, EVIDENCE)
@@ -420,6 +424,7 @@ def test_every_premise_the_owner_did_not_say_and_every_dependency_is_varied():
     assert sensitivity.to_vary(CARD) == ["p2", "x1"]
     brief = sensitivity.sensitivity_brief([CARD])
     assert '"vary": false' in brief and '"vary": true' in brief
+    assert "including uncertain dependency ids, and is never empty" in brief
     assert sensitivity.validate_sensitivity(flips(["p2"], ["x1"]), [CARD])
     with pytest.raises(debate.DebateError, match="E-UNTESTED.*x1"):
         sensitivity.validate_sensitivity(flips(["p2"]), [CARD])
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:27 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Also reject "all the advocates", "every advocate", "unanimous(ly)", "the majority picked", "both of them picked" and counts of "stances", and add these sentences to the rejection test first=A1 origin=new: the check misses common ways of saying it. A judge result was accepted with each of "All the advocates agreed on it", "Every advocate chose it", "The advocates unanimously picked it", "Two of the three stances chose it", "The majority picked it" and "Both of them picked it".
F1.2 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:123 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Run the count check on the questions in the advocate and judge briefs and on the cards in the sensitivity brief (`sensitivity.py:30`), leaving evidence quotations unchanged, and test each first=A1 origin=new: some briefs are never checked. The advocate brief and the sensitivity brief have no check, and the judge brief skips the questions. All three were built with "Two ... advocates already picked/chose" inside.
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md:6 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:181 chk=n,y,n,n family=rebuttal-context fix=Put the batch's questions, evidence and the advocate's own option into the rebuttal brief, and test that they are there first=A1 origin=new: the brief says "Your input is the questions and the checked evidence below", but the rebuttal brief holds neither. It has only the role text and the other advocates' objections tagged `d1`. A fresh agent cannot tell what question it is answering or what it argued for.
F1.4 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:229 anchor="a combined option is accepted only as a new option with its own id" chk=y,n,n,n family=combine fix=Require each proposed id to keep the name and description the advocate gave it first=A1 origin=new: a combination written over an existing option is accepted. I renamed proposed option `o1` to "o1 plus o2" with the description "Both." and no `combines` list, and the judge result passed.
F1.5 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:20 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:237 chk=n,y,n,n family=option-id fix=Give each distinct proposed option a unique id that does not reveal the stance (for example from a hash of its content) before the judge sees it, and check against those ids first=A1 origin=new: advocates cannot see each other and get no rule for ids, so two can both use `o1` for different options. The judge is told to keep every option under its own id, but two entries with one id are rejected. With three different options all named `o1`, a result holding one merged `o1` passed, so options vanish without an error.
F1.6 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:33 anchor=src/superclaude/cli/review/decide/pipeline/sensitivity.py:61 chk=n,y,n,n family=sens-empty fix=When a card has nothing to vary, accept an empty row list (or one row that says so) and test it first=A1 origin=new: a card whose premises all come from the owner, with no uncertain dependency, can never pass. Following the instruction gives no rows, which fails with "no flip rows". A row on the owner premise fails with `E-OWNER-PREMISE`, and a row naming no premise also fails. A card with no premises at all hits the same dead end.
F1.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:27 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Also reject "all the advocates", "every advocate", "unanimous(ly)", "the majority picked", "both of them picked" and counts of "stances", and add these sentences to the rejection test first=A1 origin=new: the check misses common ways of saying it. A judge result was accepted with each of "All the advocates agreed on it", "Every advocate chose it", "The advocates unanimously picked it", "Two of the three stances chose it", "The majority picked it" and "Both of them picked it".
F2.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:39 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Reject a number placed directly before "advocates" or "stances" without needing a choosing word after it, as the previous version did; keep the new "unanimous", "majority" and "of them" cases; drop the accepted sentence "Run two advocates instead of three."; add the four sentences here to the rejection test first=A2 origin=fix-induced: The repair now needs a listed choosing word after the number, so it no longer rejects sentences the previous version caught. The judge result check accepted each of "It has the support of two of the three advocates.", "Most advocates are for it.", "All three advocates argued for it." and "Two advocates recommend it."
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:27 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:40 chk=n,y,n,n family=vote-count fix=In the "number of number" case, require the choosing word directly after the second number; after "of them", allow only past choosing words (picked, chose, agreed, preferred, voted, backed); add the sentences here to the accepted-sentence test first=A2 origin=fix-induced: The comment says a count of advocates counts only when tied to choosing, but counts of other things are rejected too. Building an advocate brief for the question "Two of the three backends support retries. Which do we keep?" failed with the vote-count error, so that question cannot be debated. The pattern also matches "Two of the 5 jobs chose the old runner." and "The repo has two config files and both of them support overrides."
F3.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:81 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Check questions and cards for tallies that name no number as well as for advocates taking a side; skip a sentence only when it is really a question (for example, it starts with "Should" or "Which"), not merely because it ends in "?"; test these sentences against all four briefs first=A3 origin=new: All four kinds of brief (first-round advocate, rebuttal, judge, sensitivity) are built with a vote count inside the question or card. This is the earlier missing-check problem (F1.2) coming back. Each of "It won by a majority. Which colour?", "The advocates unanimously picked blue. Which shade?", "The majority picked blue. Which shade?", "Both of them picked blue. Which shade?", "Blue outvoted green. Which shade?" and "Two advocates already picked blue, so which shade of blue?" passed all four. The previous reviewed pattern rejected every one. Questions are now checked only for advocates taking a side, and any sentence ending in "?" is skipped.
F3.2 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:99 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Match only the whole words "advocate", "advocates", "stance" and "stances" when deciding whether a decision is about advocates; add a test with "Which database instance do we keep?" first=A3 origin=new: The test for "is this decision about advocates" also matches the letters "stance" inside "instance", "distance" and "substance", which turns off the advocate-count rule for those decisions. With the question "Which database instance do we keep?", a judge result saying "It was picked by two of the three advocates.", "Most advocates are in favour of it." or "It has three advocates behind it." is accepted. The same sentences are rejected for "Which colour?".
F3.3 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:41 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Reject "unanimous(ly)" and "by (a) majority" on their own again, add "more" back to the number words, and add these sentences to the rejection test first=A3 origin=new: A judge result on an ordinary decision is accepted with each of "Picked by majority.", "It was selected by a majority.", "The choice was unanimous.", "It was unanimously chosen." and "More advocates chose it." The previous reviewed pattern rejected all five, and the earlier repair instruction said to keep the "unanimous" and "majority" cases.
F3.4 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/sensitivity.py:56 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Apply the advocate-count rule to sensitivity result rows too, with the same exception for a card that is itself about advocates, and add a test first=A1 origin=new: The sensitivity result never gets the advocate-count rule that the judge result gets. A flip row whose `change` says "It was picked by two of the three advocates.", "Most advocates are in favour of the alternate." or "Two of the three advocates independently chose it." is accepted.
F4.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:80 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Stop listing phrasings. On a decision that is not about advocates or stances, refuse any mention of either word in a reply, objection or rebuttal answer (make the first count pattern in `TOPICS` just `_WHO`), say so in `advocate.md` and `judge.md`, and add these sentences to the rejection test first=A4 origin=new: Some results that name advocates and say a pick won on their numbers are still accepted. The reply check passed "It won three to one among the advocates.", "Among the advocates, it won three to one.", "It was the most backed option among the advocates." and "It won on advocate count." The code's stated limit only covers vote counts that name no advocate.
F4.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:126 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:126 chk=n,y,n,n family=vote-count fix=Skip the patterns that name no advocate or stance in a sentence that really is a question (it opens with Should, Does, Do, If, Is, What, When or Which), keep the earlier rejection sentences rejected, and add these questions to the accepted test first=A4 origin=new: Ordinary technical questions cannot be debated at all, and the error wrongly says they argue "from a number of advocates". The first-round advocate brief refuses "If no node has a majority, should the leader step down?", "If the replicas were unanimous, do we skip the repair job?" and "Does the outvoted replica get rebuilt, or dropped?". It also refuses "The blue logo got 12 votes in the user poll. Which logo do we ship?", which this fix would not cover because the count sits in a plain statement.
F4.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:248 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:248 chk=n,y,n,n family=seal fix=Store only `id`, `name` and `description` for each advocate option, and test that an extra key does not reach the judge brief first=A2 origin=new: The file's opening note says "the judge never learns which stance wrote what", but any extra field an advocate puts inside its option is copied into the judge brief. A reply with `"stance": "change"` inside the option passed the advocate check, and the judge brief printed it.
F5.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:34 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Exempt only file paths and agent names (`/` or `.` before, `decide-` or `decide-seat-` before, `/` or `.md` after), not every hyphen; add "It won a three-advocate majority." and "It was the most advocate-backed option." to the rejection test first=A5 origin=new: A hyphen hides the word "advocate" from the check. "It won a three-advocate majority." is accepted from the judge, an advocate, a rebuttal and the sensitivity result. "It won on advocate-count." and "It was the most advocate-backed option." also pass the check on seat text. The rule given to the seats says such a reply is refused (`advocate.md:9`, `judge.md:8`).
F5.2 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:76 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=In seat text, when the question does not itself speak of a vote, also refuse `unanim\w+`, `vote`, `votes`, `voted`, `voting`, and `majority` not followed by "of"; add `vote` to the "was unanimous" list at line 76; add these sentences to the rejection test first=A5 origin=new: This repair dropped wording that the previous version refused. On "Which colour?", "It got three votes and the others got one." and "The vote was unanimous." are accepted from all four kinds of reply. "It was the unanimous choice.", "It had unanimous support." and "Blue had three votes." also pass the check on seat text. The comment at `debate.py:30-32` suggests only tallies without such words can slip through, and `advocate.md:9` says a reported vote is refused.
F5.3 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:142 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=In question sentences, always check the past-tense report forms (picked, chose, agreed, "picked by"), and check every form after the first comma; add the sentence here to the brief rejection test first=A5 origin=new: A sentence that ends in "?" and starts with "Should", "Do", "If" or "Can" skips the whole advocate check. "Should we keep blue, since two of the three advocates picked it?" is built into all four briefs (advocate, rebuttal, judge, sensitivity). The docstring at `debate.py:136-137` says such a sentence reports nothing, which is wrong for this one.
F6.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:196 anchor="the text the module itself writes into a brief never holds a number of advocates, a tally or who picked what" chk=y,y,n,n family=option-merge fix=Give each option entry the cost, assumptions and evidence references of one proposer only, picked by content order, so the entry has the same shape for one, two or three proposers; change the test at tests/skills/test_decide_debate.py:166, and make the all-agree test use a different cost wording for each advocate. If every proposer's text must stay, that clashes with this criterion and the coordinator has to decide covers="(2) the text the module itself writes into a brief never holds a number of advocates, a tally or who picked what" first=A5 origin=new: When advocates propose the same option, the module lists each one's cost under it. I built a judge brief from three advocates with the same option and different cost wording: the option showed three cost lines, against one line for a single advocate. If two advocates share an option and the third differs, the judge sees a plain two-to-one tally. The opening note in the code (debate.py:6-7) says nothing in a brief shows how many advocates hold an option, which is false. The all-agree test misses this because its advocates send identical cost text (tests/skills/test_decide_debate.py:145).
F7.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md:6 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:247 chk=n,y,n,n family=rebuttal-context fix=In advocate.md, say that the first round gets only the questions and evidence, and that the rebuttal also gets the advocate's own option and the others' unnamed objections; in the note at debate.py:5, limit "never sees another's output" to the first round first=A1 origin=late: The rebuttal brief repeats "Your input is the questions and the checked evidence below, nothing else", then also gives the advocate its own option and the other advocates' objections. Those objections are part of the others' output, so the note at the top of the code is also wrong.
F7.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:216 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:225 chk=n,y,n,n family=run-record fix=Change the comment to say that a second batch adds its notes to the notes file and the run record keeps its single line first=A5 origin=fix-induced: The comment says "A second batch adds to both" (the notes file and the run record). The run record line is fixed text and is written only if it is not already there, so a second batch adds nothing to the run record.
F8.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:41 anchor=src/superclaude/cli/review/decide/pipeline/sensitivity.py:79 chk=n,y,n,n family=sens-brief fix=Add one rule under Sensitivity first=A1 origin=late: "`premises` lists the ids the row changes, including uncertain dependency ids, and is never empty"; test that the brief says it: The judge is never told that an uncertain dependency's id goes in `premises`, and the reply template shows `"premises": []`. The checker requires every row to name an id there. I gave it a reply with one normal premise row and one dependency row with an empty list. It was rejected with "a row names no premise".
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/review/decide/pipeline/debate.py:30
src/superclaude/cli/review/decide/pipeline/debate.py:31
src/superclaude/cli/review/decide/pipeline/debate.py:32
src/superclaude/cli/review/decide/pipeline/debate.py:36
src/superclaude/cli/review/decide/pipeline/debate.py:81
src/superclaude/cli/review/decide/pipeline/debate.py:103
src/superclaude/cli/review/decide/pipeline/debate.py:107
src/superclaude/cli/review/decide/pipeline/debate.py:136
src/superclaude/cli/review/decide/pipeline/debate.py:138
src/superclaude/cli/review/decide/pipeline/debate.py:139
src/superclaude/cli/review/decide/pipeline/debate.py:150
src/superclaude/cli/review/decide/pipeline/debate.py:153
src/superclaude/cli/review/decide/pipeline/debate.py:166
src/superclaude/cli/review/decide/pipeline/debate.py:167
src/superclaude/cli/review/decide/pipeline/debate.py:181
src/superclaude/cli/review/decide/pipeline/debate.py:186
src/superclaude/cli/review/decide/pipeline/debate.py:187
src/superclaude/cli/review/decide/pipeline/debate.py:196
src/superclaude/cli/review/decide/pipeline/debate.py:204
src/superclaude/cli/review/decide/pipeline/debate.py:207
src/superclaude/cli/review/decide/pipeline/debate.py:214
src/superclaude/cli/review/decide/pipeline/debate.py:220
src/superclaude/cli/review/decide/pipeline/debate.py:226
src/superclaude/cli/review/decide/pipeline/debate.py:227
src/superclaude/cli/review/decide/pipeline/debate.py:230
src/superclaude/cli/review/decide/pipeline/debate.py:237
src/superclaude/cli/review/decide/pipeline/debate.py:245
src/superclaude/cli/review/decide/pipeline/debate.py:246
src/superclaude/cli/review/decide/pipeline/debate.py:247
src/superclaude/cli/review/decide/pipeline/debate.py:253
src/superclaude/cli/review/decide/pipeline/debate.py:254
src/superclaude/cli/review/decide/pipeline/debate.py:260
src/superclaude/cli/review/decide/pipeline/debate.py:270
src/superclaude/cli/review/decide/pipeline/debate.py:282
src/superclaude/cli/review/decide/pipeline/debate.py:283
src/superclaude/cli/review/decide/pipeline/debate.py:287
src/superclaude/cli/review/decide/pipeline/debate.py:290
src/superclaude/cli/review/decide/pipeline/debate.py:291
src/superclaude/cli/review/decide/pipeline/debate.py:292
src/superclaude/cli/review/decide/pipeline/debate.py:296
src/superclaude/cli/review/decide/pipeline/debate.py:297
src/superclaude/cli/review/decide/pipeline/debate.py:298
src/superclaude/cli/review/decide/pipeline/debate.py:299
src/superclaude/cli/review/decide/pipeline/debate.py:300
src/superclaude/cli/review/decide/pipeline/debate.py:305
src/superclaude/cli/review/decide/pipeline/debate.py:306
src/superclaude/cli/review/decide/pipeline/debate.py:316
src/superclaude/cli/review/decide/pipeline/debate.py:318
src/superclaude/cli/review/decide/pipeline/debate.py:320
src/superclaude/cli/review/decide/pipeline/debate.py:324
src/superclaude/cli/review/decide/pipeline/debate.py:326
src/superclaude/cli/review/decide/pipeline/debate.py:328
src/superclaude/cli/review/decide/pipeline/debate.py:333
src/superclaude/cli/review/decide/pipeline/debate.py:365
src/superclaude/cli/review/decide/pipeline/debate.py:368
src/superclaude/cli/review/decide/pipeline/debate.py:369
src/superclaude/cli/review/decide/pipeline/debate.py:374
src/superclaude/cli/review/decide/pipeline/debate.py:379
src/superclaude/cli/review/decide/pipeline/debate.py:383
src/superclaude/cli/review/decide/pipeline/sensitivity.py:53
src/superclaude/cli/review/decide/pipeline/sensitivity.py:55
src/superclaude/cli/review/decide/pipeline/sensitivity.py:62
src/superclaude/cli/review/decide/pipeline/sensitivity.py:73
src/superclaude/cli/review/decide/pipeline/sensitivity.py:75
src/superclaude/cli/review/decide/pipeline/sensitivity.py:76
src/superclaude/cli/review/decide/pipeline/sensitivity.py:77
src/superclaude/cli/review/decide/pipeline/sensitivity.py:80
src/superclaude/cli/review/decide/pipeline/sensitivity.py:84
src/superclaude/cli/review/decide/pipeline/sensitivity.py:86
src/superclaude/cli/review/decide/pipeline/sensitivity.py:92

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
