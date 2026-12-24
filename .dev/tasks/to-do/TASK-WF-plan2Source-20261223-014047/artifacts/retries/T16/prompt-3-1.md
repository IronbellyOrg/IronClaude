331b72e45836afd6f6e78bd77420acf2319b4488
Review one task for spec compliance.

Task brief: ## Task 16: Build the debate and sensitivity stages

Depends on: Task 4, Task 5, Task 15

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 6 and 8; `.dev/issues/917/tracks/track-b/merged-requirements.md` sections 18.2 and 18.3. Create `src/superclaude/cli/review/decide/pipeline/debate.py` (stance briefs and seat mapping: the slot ids `judge`, `advchg`, `advmin` and `advauth` of the resolved panel; sealed advocate outputs; anonymized objections; one rebuttal round; the judge's four criteria fixed in the rubric before the run; options may only be combined as new options; no voting by agent count) and `sensitivity.py`, plus the briefs `src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md` and `advocate.md`. The module prepares briefs and validates returned text; the skill drives the Agent calls.

Covers: REQ-917004

Acceptance criteria:
- T16.AC1: A test shows advocate outputs are passed to the judge without the stance names attached to objections, and that the judge brief states the four criteria before any output is attached.
- T16.AC2: A brief or a result that says a pick won by the number of advocates is rejected by a named test; a combined option is accepted only as a new option with its own id.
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
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T16/diff-3-1.diff (it is `git diff` of the start snapshot tree 331b72e45836afd6f6e78bd77420acf2319b4488 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/pipeline/debate.py b/src/superclaude/cli/review/decide/pipeline/debate.py
index 76d4770d3..495714c4d 100644
--- a/src/superclaude/cli/review/decide/pipeline/debate.py
+++ b/src/superclaude/cli/review/decide/pipeline/debate.py
@@ -24,21 +24,24 @@ REBUTTAL_WORDS = 150
 # what an advocate is shown of a question and of an evidence entry: no verdict, no label
 QUESTION_KEYS = ("id", "title", "question", "options", "context")
 NEUTRAL_EVIDENCE = ("id", "source", "quotation", "location", "speaker", "questions")
-# a count of advocates counts against a pick only when it is tied to choosing
-_VERB = (
-    r"(?:agree[sd]?|pick(?:s|ed)?|cho(?:ose[sn]?|se|sen)|prefer(?:s|red)?|back(?:s|ed)?|"
-    r"support(?:s|ed)?|favou?r(?:s|ed)?|propose[sd]?|vote[sd]?|oppose[sd]?|want(?:s|ed)?)"
+# A pick's reason is structured (`validate_judge`), so no vote can be recorded as one. These
+# patterns guard the free text around it.
+# shortcut: word patterns, not meaning; a tally that names no advocate can slip through prose,
+# upgrade to a check by a reading seat if real runs show it
+_N = r"(?:two|three|four|both|all|most|every|each|\d+)"
+_GROUP = rf"\b{_N}(?: of)?(?: the)?(?: {_N})?(?: other)? (?:advocates?|stances?)\b"
+_PAST = r"(?:agreed|backed|chose|picked|preferred|voted)\b"
+GROUP = re.compile(_GROUP, re.I)  # any number of advocates
+SIDED = re.compile(  # a report that advocates took a side
+    rf"{_GROUP} (?:(?:already|all|both|have|had) )?(?:agreed?|argued|backed|chose|"
+    r"favou?r(?:ed)?|picked|prefer(?:red)?|recommend(?:ed)?|support(?:ed)?|voted|"
+    rf"(?:are|were) (?:for|against))\b|\bsupport of {_GROUP[2:]}",
+    re.I,
 )
-_COUNT = r"(?:two|three|four|both|all|most|more|every|each|\d+)"
-_WHO = r"(?:advocates?|stances?|of them)"
-_NEAR = r"[^.;]{0,30}?\b"  # in the same clause
-COUNTING = re.compile(
-    r"\b(?:outvoted|out-voted|unanimous(?:ly)?|won the vote|by (?:a )?majority|"
-    r"majority of (?:the )?(?:advocates|stances)|"
-    rf"(?:a|the) majority\s+(?:\w+\s+)?{_VERB}|"
-    rf"{_COUNT}\b{_NEAR}{_WHO}\b{_NEAR}{_VERB}|"
-    rf"{_COUNT} of (?:the )?{_COUNT}\b{_NEAR}{_VERB}|"
-    rf"{_VERB}\s+by\b{_NEAR}(?:advocates|stances))\b",
+LOOSE = re.compile(  # a tally that names no number of advocates
+    r"\b(?:advocates|stances)(?: were)? unanimous(?:ly)?\b|\bout-?voted\b|"
+    r"\bwon (?:the vote|by (?:a |the )?majority)\b|"
+    rf"\bmajority (?:of (?:the )?(?:advocates|stances)\b|{_PAST})|\bof them {_PAST}",
     re.I,
 )
 
@@ -66,17 +69,37 @@ def batches(cards: list[Any]) -> list[list[Any]]:
     return [cards[i : i + BATCH] for i in range(0, len(cards), BATCH)]
 
 
-def refuse_counting(value: Any, what: str) -> None:
-    """Reject a text, or any text inside a value, that argues from the number of advocates."""
+def refuse_counting(value: Any, what: str, *patterns: re.Pattern[str]) -> None:
+    """Reject a text, or any text inside a value, that argues from the number of advocates.
+    A question asserts nothing, so `SIDED` skips sentences that end in a question mark."""
     if isinstance(value, str):
-        found = COUNTING.search(value)
-        if found:
-            raise DebateError(
-                f"E-VOTE-COUNT: {what} argues from a number of advocates: {found[0]!r}"
-            )
+        text = " ".join(value.split())
+        for pattern in patterns:
+            spans = [text]
+            if pattern is SIDED:
+                spans = [
+                    s for s in re.split(r"(?<=[.?!]) ", text) if not s.endswith("?")
+                ]
+            for found in filter(None, map(pattern.search, spans)):
+                raise DebateError(
+                    f"E-VOTE-COUNT: {what} argues from a number of advocates: {found[0]!r}"
+                )
     elif isinstance(value, (dict, list)):
         for item in value.values() if isinstance(value, dict) else value:
-            refuse_counting(item, what)
+            refuse_counting(item, what, *patterns)
+
+
+def refuse_tally(
+    rows: list[dict[str, Any]], questions: list[dict[str, Any]], what: str
+) -> None:
+    """The check of an argument: any number of advocates counts, unless the decision of that
+    card is itself about advocates."""
+    asked = {q["id"]: json.dumps(q) for q in questions}
+    for row in rows:
+        about = re.search(r"advocate|stance", asked.get(row["card"], ""), re.I)
+        patterns = (SIDED, LOOSE) if about else (SIDED, LOOSE, GROUP)
+        said = {k: v for k, v in row.items() if k not in ("card", "reason")}
+        refuse_counting(said, what, *patterns)
 
 
 def parse_reply(text: str, what: str) -> list[dict[str, Any]]:
@@ -98,7 +121,9 @@ def rows_by_card(text: str, cards: list[str], what: str) -> dict[str, dict[str,
     by_card = {r["card"]: r for r in rows}
     if len(rows) != len(by_card) or sorted(by_card) != sorted(cards):
         raise DebateError(f"E-BAD-REPLY: {what}: one row for each of {cards} is needed")
-    refuse_counting(rows, what)
+    # `reason`, where a reply has one, is checked by its shape
+    said = [{k: v for k, v in r.items() if k != "reason"} for r in rows]
+    refuse_counting(said, what, SIDED, LOOSE)
     return by_card
 
 
@@ -135,8 +160,6 @@ def advocate_brief(
     slot: str, questions: list[dict[str, Any]], evidence: list[dict[str, Any]]
 ) -> str:
     """The first-round brief: the same neutral material for every advocate."""
-    if len(questions) > BATCH:
-        raise DebateError(f"E-BATCH: at most {BATCH} questions per advocate call")
     role, head = _advocate_head(slot)
     return "\n\n".join(
         [head, _section(role, "First round"), *_material(questions, evidence)]
@@ -147,10 +170,12 @@ def _material(
     questions: list[dict[str, Any]], evidence: list[dict[str, Any]]
 ) -> list[str]:
     """What every advocate call holds: its questions and their evidence, no verdict."""
+    if len(questions) > BATCH:
+        raise DebateError(f"E-BATCH: at most {BATCH} questions per advocate call")
     ids = {q["id"] for q in questions}
     shown = [e for e in evidence if ids & set(e.get("questions") or [])]
     asked = _pick_keys(questions, QUESTION_KEYS)
-    refuse_counting(asked, "advocate brief")  # quotations stay as they are
+    refuse_counting(asked, "advocate brief", SIDED)  # quotations stay as they are
     return [
         _block("Questions", asked),
         _block("Evidence", _pick_keys(shown, NEUTRAL_EVIDENCE)),
@@ -206,9 +231,11 @@ def rebuttal_brief(
 ) -> str:
     """The same material, the advocate's own option and the others' objections, unnamed."""
     role, head = _advocate_head(slot)
-    others = _objections({s: rows for s, rows in outputs.items() if s != slot})
-    own = _pick_keys(outputs[slot], ("card", "option"))
-    refuse_counting([own, others], "rebuttal brief")
+    ids = {q["id"] for q in questions}
+    mine = {s: [r for r in rows if r["card"] in ids] for s, rows in outputs.items()}
+    others = _objections({s: rows for s, rows in mine.items() if s != slot})
+    own = _pick_keys(mine[slot], ("card", "option"))
+    refuse_tally([*own, *others], questions, "rebuttal brief")
     return "\n\n".join(
         [
             head,
@@ -253,7 +280,8 @@ def judge_brief(
     )
     objections = _objections(outputs)
     asked = _pick_keys(questions, QUESTION_KEYS)
-    refuse_counting([asked, options, objections, answers], "judge brief")
+    refuse_counting(asked, "judge brief", SIDED)
+    refuse_tally([*options, *objections, *answers], questions, "judge brief")
     return "\n\n".join(
         [
             head,
@@ -303,9 +331,32 @@ def _check_options(
     return set(ids)
 
 
+def _check_reason(row: dict[str, Any], ids: set[str], what: str) -> None:
+    """For each option the pick beats, the one fixed criterion that decides it. The reason has
+    no place for anything else, so it can never be a number of advocates."""
+    reason = row.get("reason")
+    if not (
+        isinstance(reason, list)
+        and all(
+            isinstance(r, dict)
+            and set(r) == {"over", "criterion"}
+            and isinstance(r["over"], str)
+            and r["criterion"] in CRITERIA
+            for r in reason
+        )
+        and sorted(r["over"] for r in reason) == sorted(ids - {row["pick"]})
+    ):
+        raise DebateError(
+            f"E-REASON: {what}: `reason` names, for each other option, one of {CRITERIA}"
+        )
+
+
 def validate_judge(
-    text: str, cards: list[str], outputs: dict[str, list[dict[str, Any]]]
+    text: str,
+    questions: list[dict[str, Any]],
+    outputs: dict[str, list[dict[str, Any]]],
 ) -> list[dict[str, Any]]:
+    cards = [q["id"] for q in questions]
     by_card = rows_by_card(text, cards, "judge result")
     for card, row in by_card.items():
         what = f"judge result for {card}"
@@ -326,7 +377,9 @@ def validate_judge(
             raise DebateError(f"E-BAD-REPLY: {what}: compare every option once")
         for entry in comparison:
             require_text(entry, CRITERIA, what)
-        require_text(row, ("pick", "reason"), what)
+        require_text(row, ("pick",), what)
         if row["pick"] not in ids:
             raise DebateError(f"E-COMBINE: {what}: the pick is not one of its options")
+        _check_reason(row, ids, what)
+    refuse_tally([by_card[c] for c in cards], questions, "judge result")
     return [by_card[c] for c in cards]
diff --git a/src/superclaude/cli/review/decide/pipeline/sensitivity.py b/src/superclaude/cli/review/decide/pipeline/sensitivity.py
index a13bf588c..ae2e329ac 100644
--- a/src/superclaude/cli/review/decide/pipeline/sensitivity.py
+++ b/src/superclaude/cli/review/decide/pipeline/sensitivity.py
@@ -15,7 +15,7 @@ from superclaude.cli.review.decide.pipeline import debate
 from superclaude.cli.review.decide.pipeline import legend as lg
 from superclaude.cli.review.decide.pipeline.quick import _ref_text
 
-ROW_TEXT = ("change", "alternate_winner", "reason", "trigger", "resolver")
+ROW_TEXT = ("change", "alternate_winner", "trigger", "resolver")
 
 
 def to_vary(card: dict[str, Any], owner_asked: tuple[str, ...] = ()) -> list[str]:
@@ -42,7 +42,7 @@ def sensitivity_brief(
                 ],
             }
         )
-    debate.refuse_counting(shown, "sensitivity brief")
+    debate.refuse_counting(shown, "sensitivity brief", debate.SIDED)
     head = role.split("\n## Comparison", 1)[0]
     task = debate._section(role, "Sensitivity")
     return f"{head}\n\n{task}\n\n```json\n{json.dumps(shown, indent=2)}\n```"
@@ -67,6 +67,10 @@ def validate_sensitivity(
             if not isinstance(flip, dict):
                 raise debate.DebateError(f"E-BAD-REPLY: {what}: a row is not an object")
             debate.require_text(flip, ROW_TEXT, what)
+            if flip.get("reason") not in debate.CRITERIA:
+                raise debate.DebateError(
+                    f"E-REASON: {what}: `reason` is one of {debate.CRITERIA}"
+                )
             named = flip.get("premises")
             if not (named and isinstance(named, list)):
                 raise debate.DebateError(f"E-BAD-REPLY: {what}: a row names no premise")
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
index 1494cbe0d..853bf2141 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
@@ -20,10 +20,11 @@ Rules:
 - Keep every option the advocates proposed, with its own id, name and description unchanged, and give each one a comparison entry.
 - Never give as a reason how many advocates proposed, preferred or opposed an option. Do not count them.
 - To combine options, write the combination as a new option with a new id and list its parts in `combines`. Never rewrite a proposed option.
+- `reason` names, for each option the pick beats, the one criterion that decides it: `cost`, `reversibility`, `evidence` or `owner_fit`. Write the explanation in the comparison.
 - Record every disagreement you cannot settle. Invent no agreement.
 
 Return only this JSON object:
-`{"cards": [{"card", "options": [{"id", "name", "description", "combines": []}], "comparison": [{"option", "cost", "reversibility", "evidence", "owner_fit"}], "pick", "reason", "disagreements": []}]}`
+`{"cards": [{"card", "options": [{"id", "name", "description", "combines": []}], "comparison": [{"option", "cost", "reversibility", "evidence", "owner_fit"}], "pick", "reason": [{"over", "criterion"}], "disagreements": []}]}`
 
 ## Sensitivity
 
@@ -34,6 +35,7 @@ For each card below, change what its pick rests on and say whether another optio
 - Where conditions interact, also test them together, in one row that names them all.
 - A change that leaves the pick in place still gets its row, with the pick as `alternate_winner`.
 - A card with nothing to vary gets an empty `flips` list.
+- `reason` is the one criterion that decides it: `cost`, `reversibility`, `evidence` or `owner_fit`. Explain in `change`.
 
 Return only this JSON object:
 `{"cards": [{"card", "flips": [{"premises": [], "change", "alternate_winner", "reason", "trigger", "resolver"}]}]}`
diff --git a/tests/skills/test_decide_debate.py b/tests/skills/test_decide_debate.py
index 3fd10bbe3..a93a29c6e 100644
--- a/tests/skills/test_decide_debate.py
+++ b/tests/skills/test_decide_debate.py
@@ -63,10 +63,17 @@ def judge(**over: Any) -> str:
         "card": "d1",
         "options": options,
         "pick": id_of("o2"),
-        "reason": "It can be undone and costs least.",
         "disagreements": [],
         **over,
     }
+    row.setdefault(
+        "reason",
+        [
+            {"over": o["id"], "criterion": "cost"}
+            for o in row["options"]
+            if o["id"] != row["pick"]
+        ],
+    )
     row.setdefault(
         "comparison",
         [
@@ -105,25 +112,54 @@ def test_an_advocate_sees_no_verdict_label_or_other_output():
     assert "Agent-accepted default" not in rebuttal
 
 
-@pytest.mark.parametrize(
-    "reason",
-    [
-        "Two of the three advocates chose it.",
-        "It won by a majority.",
-        "Most advocates prefer it.",
-        "The other options were outvoted.",
-        "All advocates agree on it.",
-        "All the advocates agreed on it.",
-        "Every advocate chose it.",
-        "The advocates unanimously picked it.",
-        "Two of the three stances chose it.",
-        "The majority picked it.",
-        "Both of them picked it.",
-    ],
-)
-def test_a_result_that_says_a_pick_won_by_the_number_of_advocates_is_rejected(reason):
+TALLIES = [
+    "Two of the three advocates chose it.",
+    "It won by a majority.",
+    "Most advocates prefer it.",
+    "The other options were outvoted.",
+    "All advocates agree on it.",
+    "All the advocates agreed on it.",
+    "Every advocate chose it.",
+    "The advocates unanimously picked it.",
+    "Two of the three stances chose it.",
+    "The majority picked it.",
+    "Both of them picked it.",
+    "It has the support of two of the three advocates.",
+    "Most advocates are for it.",
+    "All three advocates argued for it.",
+    "Two advocates recommend it.",
+]
+
+
+def comparing(said: str) -> str:
+    """A judge result whose first comparison entry says `said`."""
+    row = json.loads(judge())["cards"][0]
+    row["comparison"][0]["evidence"] = said
+    return json.dumps({"cards": [row]})
+
+
+@pytest.mark.parametrize("said", TALLIES)
+def test_a_result_that_says_a_pick_won_by_the_number_of_advocates_is_rejected(said):
+    with pytest.raises(debate.DebateError, match="E-REASON"):
+        debate.validate_judge(judge(reason=said), QUESTIONS, outputs())
+    with pytest.raises(debate.DebateError, match="E-VOTE-COUNT"):
+        debate.validate_judge(comparing(said), QUESTIONS, outputs())
+    carried = outputs()
+    carried["advchg"][0]["objection"] = said
     with pytest.raises(debate.DebateError, match="E-VOTE-COUNT"):
-        debate.validate_judge(judge(reason=reason), ["d1"], outputs())
+        debate.judge_brief(QUESTIONS, EVIDENCE, carried, {})
+
+
+def test_a_reason_names_one_fixed_criterion_for_each_option_the_pick_beats():
+    good = json.loads(judge())["cards"][0]["reason"]
+    for reason in (
+        [{**good[0], "criterion": "number of advocates"}, good[1]],
+        [{**good[0], "votes": 2}, good[1]],
+        good[:1],
+        [good[0], good[0]],
+    ):
+        with pytest.raises(debate.DebateError, match="E-REASON"):
+            debate.validate_judge(judge(reason=reason), QUESTIONS, outputs())
 
 
 def test_a_brief_that_says_a_pick_won_by_the_number_of_advocates_is_rejected():
@@ -152,21 +188,55 @@ def test_a_question_or_a_card_that_counts_advocates_reaches_no_brief():
 
 
 @pytest.mark.parametrize(
-    "reason",
+    "said",
     [
-        "Both coats of paint and two of the doors stay as they are.",
-        "Run two advocates instead of three.",
+        "Two of the three backends support retries. Which do we keep?",
+        "Two of the 5 jobs chose the old runner.",
+        "The repo has two config files and both of them support overrides.",
     ],
 )
-def test_a_reason_about_other_counts_is_accepted(reason):
-    debate.validate_judge(judge(reason=reason), ["d1"], outputs())
+def test_a_count_of_something_else_is_accepted(said):
+    asked = [{**QUESTIONS[0], "question": said}]
+    assert said in debate.advocate_brief("advmin", asked, EVIDENCE)
+    assert said in debate.judge_brief(asked, EVIDENCE, outputs(), {})
+    debate.validate_judge(comparing(said), QUESTIONS, outputs())
+
+
+def test_a_decision_about_advocates_may_count_them_but_not_report_their_sides():
+    asked = [{**QUESTIONS[0], "question": "Should we run two advocates or three?"}]
+    text = "Run two advocates instead of three."
+    one = json.loads(advocate("o1", "x"))
+    one["cards"][0]["option"]["description"] = text
+    out = {s: debate.validate_advocate(json.dumps(one), ["d1"]) for s in debate.STANCES}
+    assert text in debate.judge_brief(asked, EVIDENCE, out, {})
+    assert text in debate.rebuttal_brief("advmin", out, asked, EVIDENCE)
+    option = out["advmin"][0]["option"]
+    row = json.loads(judge(options=[option], pick=option["id"]))["cards"][0]
+    debate.validate_judge(json.dumps({"cards": [row]}), asked, out)
+    row["comparison"][0]["evidence"] = "Two advocates recommend it."
+    with pytest.raises(debate.DebateError, match="E-VOTE-COUNT"):
+        debate.validate_judge(json.dumps({"cards": [row]}), asked, out)
+
+
+def test_a_rebuttal_holds_only_the_questions_of_its_batch():
+    carried = outputs()
+    other = {**carried["advchg"][0], "card": "d2", "objection": "About the roof."}
+    carried["advchg"].append(other)
+    assert "About the roof." not in debate.rebuttal_brief(
+        "advmin", carried, QUESTIONS, EVIDENCE
+    )
+    six = [{**QUESTIONS[0], "id": f"d{i}"} for i in range(1, 7)]
+    with pytest.raises(debate.DebateError, match="E-BATCH"):
+        debate.rebuttal_brief("advmin", outputs(), six, EVIDENCE)
 
 
 def test_a_combined_option_is_accepted_only_as_a_new_option_with_its_own_id():
     options = proposed()
     one, two = options[0]["id"], options[1]["id"]
     new = {"id": "o4", "name": "both", "combines": [one, two]}
-    debate.validate_judge(judge(options=[*options, new], pick="o4"), ["d1"], outputs())
+    debate.validate_judge(
+        judge(options=[*options, new], pick="o4"), QUESTIONS, outputs()
+    )
     rewritten = [{**options[0], "combines": [two, options[2]["id"]]}, *options[1:]]
     renamed = [
         {**options[0], "name": "o1 plus o2", "description": "Both."},
@@ -180,18 +250,18 @@ def test_a_combined_option_is_accepted_only_as_a_new_option_with_its_own_id():
         judge(pick=f"{one}+{two}"),
     ):
         with pytest.raises(debate.DebateError, match="E-COMBINE"):
-            debate.validate_judge(bad, ["d1"], outputs())
+            debate.validate_judge(bad, QUESTIONS, outputs())
     for bad in (
         judge(options=[*options, {**new, "combines": 5}]),
         judge(comparison=[*json.loads(judge())["cards"][0]["comparison"]] * 2),
     ):
         with pytest.raises(debate.DebateError, match="E-BAD-REPLY"):
-            debate.validate_judge(bad, ["d1"], outputs())
+            debate.validate_judge(bad, QUESTIONS, outputs())
 
 
 def test_a_judge_result_that_drops_a_proposed_option_is_rejected():
     with pytest.raises(debate.DebateError, match="proposed options are missing"):
-        debate.validate_judge(judge(options=proposed()[:2]), ["d1"], outputs())
+        debate.validate_judge(judge(options=proposed()[:2]), QUESTIONS, outputs())
 
 
 def test_two_advocates_that_give_different_options_never_share_an_id():
@@ -254,7 +324,7 @@ def flips(*named: list[str]) -> str:
             "premises": n,
             "change": "reversed",
             "alternate_winner": "o1",
-            "reason": "r",
+            "reason": "cost",
             "trigger": "t",
             "resolver": "the owner",
         }
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:27 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Also reject "all the advocates", "every advocate", "unanimous(ly)", "the majority picked", "both of them picked" and counts of "stances", and add these sentences to the rejection test first=A1 origin=new: the check misses common ways of saying it. A judge result was accepted with each of "All the advocates agreed on it", "Every advocate chose it", "The advocates unanimously picked it", "Two of the three stances chose it", "The majority picked it" and "Both of them picked it".
F1.2 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:123 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Run the count check on the questions in the advocate and judge briefs and on the cards in the sensitivity brief (`sensitivity.py:30`), leaving evidence quotations unchanged, and test each first=A1 origin=new: some briefs are never checked. The advocate brief and the sensitivity brief have no check, and the judge brief skips the questions. All three were built with "Two ... advocates already picked/chose" inside.
F1.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/advocate.md:6 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:181 chk=n,y,n,n family=rebuttal-context fix=Put the batch's questions, evidence and the advocate's own option into the rebuttal brief, and test that they are there first=A1 origin=new: the brief says "Your input is the questions and the checked evidence below", but the rebuttal brief holds neither. It has only the role text and the other advocates' objections tagged `d1`. A fresh agent cannot tell what question it is answering or what it argued for.
F1.4 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:229 anchor="a combined option is accepted only as a new option with its own id" chk=y,n,n,n family=combine fix=Require each proposed id to keep the name and description the advocate gave it first=A1 origin=new: a combination written over an existing option is accepted. I renamed proposed option `o1` to "o1 plus o2" with the description "Both." and no `combines` list, and the judge result passed.
F1.5 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:20 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:237 chk=n,y,n,n family=option-id fix=Give each distinct proposed option a unique id that does not reveal the stance (for example from a hash of its content) before the judge sees it, and check against those ids first=A1 origin=new: advocates cannot see each other and get no rule for ids, so two can both use `o1` for different options. The judge is told to keep every option under its own id, but two entries with one id are rejected. With three different options all named `o1`, a result holding one merged `o1` passed, so options vanish without an error.
F1.6 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:33 anchor=src/superclaude/cli/review/decide/pipeline/sensitivity.py:61 chk=n,y,n,n family=sens-empty fix=When a card has nothing to vary, accept an empty row list (or one row that says so) and test it first=A1 origin=new: a card whose premises all come from the owner, with no uncertain dependency, can never pass. Following the instruction gives no rows, which fails with "no flip rows". A row on the owner premise fails with `E-OWNER-PREMISE`, and a row naming no premise also fails. A card with no premises at all hits the same dead end.
F1.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:27 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Also reject "all the advocates", "every advocate", "unanimous(ly)", "the majority picked", "both of them picked" and counts of "stances", and add these sentences to the rejection test first=A1 origin=new: the check misses common ways of saying it. A judge result was accepted with each of "All the advocates agreed on it", "Every advocate chose it", "The advocates unanimously picked it", "Two of the three stances chose it", "The majority picked it" and "Both of them picked it".
F2.1 sev=blocking trigger=B1 ac=T16.AC2 at=src/superclaude/cli/review/decide/pipeline/debate.py:39 anchor="A brief or a result that says a pick won by the number of advocates is rejected" chk=y,n,n,n family=vote-count fix=Reject a number placed directly before "advocates" or "stances" without needing a choosing word after it, as the previous version did; keep the new "unanimous", "majority" and "of them" cases; drop the accepted sentence "Run two advocates instead of three."; add the four sentences here to the rejection test first=A2 origin=fix-induced: The repair now needs a listed choosing word after the number, so it no longer rejects sentences the previous version caught. The judge result check accepted each of "It has the support of two of the three advocates.", "Most advocates are for it.", "All three advocates argued for it." and "Two advocates recommend it."
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/debate.py:27 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:40 chk=n,y,n,n family=vote-count fix=In the "number of number" case, require the choosing word directly after the second number; after "of them", allow only past choosing words (picked, chose, agreed, preferred, voted, backed); add the sentences here to the accepted-sentence test first=A2 origin=fix-induced: The comment says a count of advocates counts only when tied to choosing, but counts of other things are rejected too. Building an advocate brief for the question "Two of the three backends support retries. Which do we keep?" failed with the vote-count error, so that question cannot be debated. The pattern also matches "Two of the 5 jobs chose the old runner." and "The repo has two config files and both of them support overrides."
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
