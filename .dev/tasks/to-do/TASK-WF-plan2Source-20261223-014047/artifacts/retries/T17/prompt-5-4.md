f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6
Review one task for spec compliance.

Task brief: ## Task 17: Build claim verification

Depends on: Task 4, Task 5, Task 15, Task 16

Builds from: `.dev/issues/917/spec/decide-spec.md` section 7 and section 11; `./source.md` section 5 (S3); `.dev/issues/917/tracks/track-b/merged-requirements.md` section 18.4 ("Seat tools and the verifier"). Create `src/superclaude/cli/review/decide/pipeline/claims.py`, replace the `claims` stub (extraction, 100 percent disposition of claims, per-card counts), add `refs/roles/verifier.md`, and edit spec section 7 in `.dev/issues/917/spec/decide-spec.md` so that the read-only `gh` and `git show` use is done by the collector script and the verifier works from `claims.json` and the snapshots. Implement up to two repairs per card, after which the card and its dependents are BLOCKED.

Covers: REQ-917003, REQ-917004

Acceptance criteria:
- T17.AC1: Removing one claim row among forty makes `claims` fail coverage; a contradicted claim returns the card to the judge and a third repair is refused with the card BLOCKED.
- T17.AC2: The verifier brief names no tool beyond `Read`, `Grep` and `Glob`, and a test shows it receives snapshots and claim rows only.
- T17.AC3: A verifier brief that runs in a context that collected, classified or advocated is rejected by a test on the run record.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

Design change, authorized by the coordinator, 2026-12-23 (it replaces the item-by-item extraction the task text names; the three criteria are unchanged): one claim per sentence of a card text field and one per value of a field that is not prose (a list item, a label, a quotation). (1) For every card text field the claim texts joined give back the whole field, tested with '3.5', 'e.g.', 'no.', 'vs.' and a file path. (2) The verifier's result row lists each item it checked in the claim; it is supported only when every item is, contradicted if one is, else unverified if one is; verifier.md says so and a row without that list is refused. (3) A label claim carries its premise's id and words, and each saved source copy carries its evidence entry id. (4) Spec section 7 is changed with the mark [rev 2026-12-23] and a reason; the card's counts of extracted and added claims stay. (5) A quotation over two or more sentences stays one claim. (6) Very short pieces, and sentences in titles and questions, get a row too. Added by the coordinator later the same day: a card field that holds a double quote mark, straight or curly, stays one whole claim, with no quote matching, and spec section 7 names that exception; an unverified item in such a field marks the whole field, which is intended. A field with fixed words (class, confidence_level) gets no UNVERIFIED prefix: its value is kept and the claim is in the unverified list of checks.json, and a premise label becomes Unverified, with the card still passing the shared format rules. checks.json lists which items of an unverified claim were not settled. verifier.md: a claim that states no fact gets one item, states no fact, with status supported, only for a question, a title or a fragment without any number, name, reference or statement. Earlier findings about picking numbers or references out of a sentence no longer apply where that extraction is gone. Added by the coordinator after the last review: the rewrite names the fields it MAY touch, one constant with the prose fields of the card; only those get the UNVERIFIED: text, a label becomes Unverified, every other field keeps its value and its claim is listed in checks.json as unverified. flips[].alternate_winner and flips[].premises give no claim, the card's own premises text still does, and flips[].reason stays a claim that is never rewritten. The spec sentence of section 7 stays, with a rev note that other fields are listed and not rewritten and that the card shows the downgrade through its unknowns, which the card stage (Task 18, not built yet) writes. The card template does not exist yet; two tests over the real template are carried to Task 18.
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
Start sha: f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T17/diff-5-4.diff (it is `git diff` of the start snapshot tree f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/917/spec/decide-spec.md b/.dev/issues/917/spec/decide-spec.md
index f3987d1c2..3563546eb 100644
--- a/.dev/issues/917/spec/decide-spec.md
+++ b/.dev/issues/917/spec/decide-spec.md
@@ -38,6 +38,7 @@ revised_2: 2026-12-17, step 0 catch-up against everything merged since 2026-11-2
 | 13 | Section 4, "Script check" | **[rev 2026-12-23]** The quotation check was "verbatim"; the owner answered "Loose", so it is now the same words in the same order, any spacing. There is no strict option | `.dev/issues/917/owner-direction-20261217-addendum-2.md` |
 | 14 | Sections 7 and 11 | **[rev 2026-12-23]** The panel's `verify` seat runs the verifier brief. It works from `claims.json` and the snapshots; the collector script does the `gh` and `git show` reads | `source.md` of plan 2, row S3 |
 | 15 | Section 7, claim inventory and coverage | **[rev 2026-12-23]** One claim for each sentence, or for each value of a field that is not prose; each result row lists the items checked in it | Picked-out numbers and references were dropped or cut |
+| 16 | Section 7, consequences | **[rev 2026-12-23]** Only prose fields are rewritten; other fields are listed in `checks.json`; the ids of a flip row give no claim | Rewriting fixed words and ids broke cards |
 
 The shared request, card and result formats that all three tracks build against are written down once, in `.dev/issues/917/spec/contract.md`, and section 11's "Contract" paragraph points to it.
 
@@ -296,7 +297,7 @@ Each advocate call covers at most five open cards. The three stances are three s
 
 **Coverage.** **[rev 2026-12-23]** The script compares the verifier's inventory with every claim row and requires 100 percent disposition and zero unchecked claims: forty claims need forty results, not four spot checks. Each card shows its claim count, how many the script extracted and how many the verifier added, so a long card with zero additions is visible (probe INV-022).
 
-**Consequences.** A contradicted claim is removed, or the pick is re-judged. An unverified claim is rewritten as UNVERIFIED by script and the card shows the downgrade. Unsupported premises lose authority. A load-bearing unknown blocks an unconditional recommendation: the card may recommend waiting and name the exact missing check, or become an ask-the-owner recommendation. Non-essential unknowns stay visibly qualified.
+**Consequences.** A contradicted claim is removed, or the pick is re-judged. An unverified claim is rewritten as UNVERIFIED by script and the card shows the downgrade. **[rev 2026-12-23]** The script rewrites only the fields it knows as prose, and a label becomes Unverified. A field with fixed words or ids, or one it does not know, is not rewritten: `checks.json` lists its claim as unverified, and the card shows the downgrade through its unknowns, which the card stage writes. The ids of a flip row (the alternate winner, the premises) give no claim. Unsupported premises lose authority. A load-bearing unknown blocks an unconditional recommendation: the card may recommend waiting and name the exact missing check, or become an ask-the-owner recommendation. Non-essential unknowns stay visibly qualified.
 
 **Checks that would have caught the mislabelled Q9 and Q17.**
 1. Label check (script): a premise citing a question code must match the legend map's state word for that row. Q17 is ACCEPTED, which maps to Agent-accepted default, so a card labelling it as an owner answer fails.
diff --git a/src/superclaude/cli/review/decide/pipeline/claims.py b/src/superclaude/cli/review/decide/pipeline/claims.py
index d93074531..d96b31d30 100644
--- a/src/superclaude/cli/review/decide/pipeline/claims.py
+++ b/src/superclaude/cli/review/decide/pipeline/claims.py
@@ -50,8 +50,21 @@ NO_CLAIM = frozenset(
     "id revision digest option_id aliases premise_ids evidence_refs defender "
     "claims_total claims_checked".split()
 )
-FIXED_WORDS = ("class", "confidence_level")  # only a few values are allowed there
-NOT_PROSE = (*FIXED_WORDS, "label")  # one claim for the whole value
+NOT_PROSE = ("class", "confidence_level", "label")  # one claim for the whole value
+# The only fields an unverified claim rewrites, list positions left out: the card table of spec
+# section 2 and what debate.py and sensitivity.py write. A field not named here keeps its value,
+# so a forgotten one can never break a card.
+PROSE_FIELDS = frozenset(
+    "title question choice why_now affected cost_of_waiting conflicts glossary dependencies "
+    "constraints defaults options.name options.description options.benefit options.cost "
+    "options.reversibility options.feasibility pick.beats_each_rival pick.confidence_basis "
+    "pick.uncertainty unknowns effects flips.change flips.trigger flips.resolver "
+    "answer_question answer_lines wait_consequence default_if_unanswered authorizes "
+    "premises.text uncertain_dependencies.text comparison.cost comparison.reversibility "
+    "comparison.evidence comparison.owner_fit".split()
+)
+LABEL_FIELDS = ("authority_labels", "premises.label")  # these become `Unverified`
+ID_FIELDS = ("flips.alternate_winner", "flips.premises")  # ids of a flip row: no claim
 # a field with a double quote mark stays whole: no quotation can be cut, without matching marks
 QUOTE_MARK = re.compile(r"[\"\u201c\u201d]")
 
@@ -60,6 +73,11 @@ class ClaimsError(ValueError):
     """The message starts with a named error, such as `E-CLAIMS-COVERAGE`."""
 
 
+def _field(where: tuple | list) -> str:
+    """The keys that lead to a text, without the list positions."""
+    return ".".join(key for key in where if isinstance(key, str))
+
+
 def _strings(value: Any, where: tuple = ()) -> Iterator[tuple[tuple, str]]:
     """Every text of a card with the keys that lead to it."""
     if isinstance(value, str):
@@ -67,7 +85,7 @@ def _strings(value: Any, where: tuple = ()) -> Iterator[tuple[tuple, str]]:
     elif isinstance(value, (dict, list)):
         items = value.items() if isinstance(value, dict) else enumerate(value)
         for key, item in items:
-            if key not in NO_CLAIM:
+            if key not in NO_CLAIM and _field((*where, key)) not in ID_FIELDS:
                 yield from _strings(item, (*where, key))
 
 
@@ -310,14 +328,15 @@ def _by_card(
 
 
 def _mark(card: dict[str, Any], where: list[Any]) -> None:
-    """Rewrite the field of an unverified claim as UNVERIFIED, once. A label becomes the label
-    `Unverified`. A field with fixed words keeps its value; `checks.json` lists the claim."""
-    if where[-1] in FIXED_WORDS:
+    """Rewrite a prose field of an unverified claim as UNVERIFIED, once, and a label as the
+    label `Unverified`. Every other field keeps its value; `checks.json` lists the claim."""
+    field = _field(where)
+    if field not in PROSE_FIELDS and field not in LABEL_FIELDS:
         return
     holder: Any = card
     for key in where[:-1]:
         holder = holder[key]
-    if where[0] == "authority_labels" or where[-1] == "label":
+    if field in LABEL_FIELDS:
         holder[where[-1]] = lg.UNVERIFIED
     elif not holder[where[-1]].startswith(MARK):
         holder[where[-1]] = MARK + holder[where[-1]]
diff --git a/tests/review/decide/test_claims.py b/tests/review/decide/test_claims.py
index 16be310e8..f095157db 100644
--- a/tests/review/decide/test_claims.py
+++ b/tests/review/decide/test_claims.py
@@ -274,6 +274,55 @@ def test_a_fixed_word_field_keeps_its_value_and_a_label_becomes_unverified(run):
     ]
 
 
+def mark_all(run: Path, fields: str) -> dict[str, Any]:
+    """Checks the card with every claim of a field that starts with `fields` unverified."""
+    claims.extract(run)
+    marked = {
+        c["id"].replace("-", "_"): "unverified"
+        for c in read(run, "claims.json")["claims"]
+        if c["field"].startswith(fields)
+    }
+    return claims.check(run, reply(run, **marked), "agent-2")["d1"]
+
+
+def test_a_flips_row_keeps_its_ids_and_its_fixed_reason(run):
+    row = {
+        "premises": ["p1"],
+        "change": "It is reversed.",
+        "alternate_winner": "o2",
+        "reason": "owner_fit",
+        "trigger": "A new note.",
+        "resolver": "The owner.",
+    }
+    premises = [{"id": "p1", "text": "Green is usual."}]
+    write_card(run, card("d1", flips=[row], premises=premises))
+    held = mark_all(run, "flips.")
+    fields = [c["field"] for c in read(run, "claims.json")["claims"]]
+    assert "premises.0.text" in fields  # the card's own premises text is checked
+    assert [f for f in fields if f.startswith("flips.")] == [
+        "flips.0.change",
+        "flips.0.reason",
+        "flips.0.trigger",
+        "flips.0.resolver",
+    ]
+    assert len(held["unverified"]) == 4
+    assert read(run, "cards/d1.json")["flips"] == [
+        {
+            **row,
+            "change": "UNVERIFIED: It is reversed.",
+            "trigger": "UNVERIFIED: A new note.",
+            "resolver": "UNVERIFIED: The owner.",
+        }
+    ]
+
+
+def test_a_field_not_known_as_prose_is_listed_and_not_rewritten(run):
+    write_card(run, card("d1", made_up={"label": "Something new."}))
+    held = mark_all(run, "made_up.")
+    assert len(held["unverified"]) == 1
+    assert read(run, "cards/d1.json")["made_up"] == {"label": "Something new."}
+
+
 def test_the_verifier_gets_only_claim_rows_and_snapshots(run):
     write_card(run, card("d1", pick={"option_id": "o2", "note": "Green wins."}))
     claims.extract(run)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:59 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:59 chk=n,y,n,n family=extraction fix=match every number in a list ("issues 915 and 916", "lines 91, 93, 99 and 100") as its own claim, and add a test first=A1 origin=new: the code says every reference in a card is a claim, but "Issues 915 and 916 are closed." yields only "Issues 915" and "lines 91, 93, 99 and 100" yields only "lines 91", so the other numbers never need a verifier answer.
F1.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:259 anchor="`.dev/issues/917/spec/contract.md` binds as amended" chk=n,n,n,y family=unverified-rewrite fix=when an unverified claim sits in `authority_labels` (the card's list of who said each premise), replace that entry with the label `Unverified` instead of adding a prefix first=A1 origin=new: today it becomes "UNVERIFIED: Owner answer", which is not one of the seven labels the contract allows and still reads "Owner answer".
F1.5 sev=blocking trigger=B1 ac=T17.AC3 at=src/superclaude/cli/review/decide/pipeline/claims.py:42 anchor="A verifier brief that runs in a context that collected, classified or advocated is rejected by a test on the run record." chk=y,n,n,n family=fresh-context fix=reject a context that appears on any run-record line whose stage is not `verify`, and test a collecting and a classifying context as well as an advocating one first=A1 origin=new: only the advocate case is tested, and the check trusts a fixed list of stage names that the stage table does not spell out, so a collector recorded as `collect` would be accepted as the verifier.
F1.6 sev=blocking trigger=B2 ac=scope at=.dev/issues/917/spec/decide-spec.md:288 anchor=src/superclaude/agents/decide-grader.md:5 chk=n,y,n,n family=spec-text fix=name the review panel's `verify` seat as the one that runs the verifier brief first=A1 origin=new: the rewritten paragraph still says `decide-grader` (the agent that grades the blind read) runs it and has `Read`, `Grep` and `Glob`, but that agent has only `Read`, and the new stage-table row in this same change names the panel seat.
F1.9 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:175 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:117 chk=n,y,n,n family=brief-docstring fix=say that the brief holds no card file, option ids or private reasoning, but does hold the card's sentences as claim rows first=A1 origin=new: the description says "no card, pick or earlier reasoning", while the sentences explaining the pick are extracted as claims and sent.
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:54 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:53 chk=n,y,n,n family=extraction fix=do not take a date or an unrelated count as a further list number (for example, add `(?!-\d)` after the further number, and for issue lists require `#` or at least three digits), and add a test first=A2 origin=fix-induced: the new list matching invents claims. "It merged in issue 1623, 2026-12-23." yields the claim "issue 2026-12", and "Issue 409 and 3 tests cover it." yields "Issue 3" (both reproduced in memory). The verifier must give each invented claim a row, and a "contradicted" or "unverified" answer then sends the card back to the judge or marks its field UNVERIFIED for a reference the card never made.
F2.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:86 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:94 chk=n,y,n,n family=extraction fix=split only at list separators (comma, "and", "or") so that "a to b" and "a-b" stay one claim, and add a test first=A2 origin=fix-induced: the list splitting breaks up a line range. "See lines 91 to 93." now yields "lines 91" and "lines 93" (reproduced in memory), so the range the card cites is no longer a claim of its own and line 92 appears only inside the sentence text.
F3.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:102 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:109 chk=n,y,n,n family=extraction fix=treat a later number as a count only when it has no `#` and at most two digits, in addition to the current "fewer digits" test, and add "The fix for issues 1399 and 915 ships." and the same sentence with "#915" as test cases first=A3 origin=fix-induced: The code says every reference in a card is a claim, but a real issue number is still dropped when it is shorter than the one before it and a word ending in s or a capitalised word follows. "The fix for issues 1399 and 915 ships." yields only "issues 1399", and writing "#915" does not save it (both reproduced by running the extractor). The dropped number gets no claim row of its own, so the coverage check passes without it. The verifier is asked to add missed statements, but the script cannot tell if it did not.
F4.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:67 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:67 chk=n,y,n,n family=extraction fix=let the percentage pattern accept thousands commas, for example `\b\d[\d,]*(?:\.\d+)?%`, and add a test first=A4 origin=fix-induced: The code says every number is a claim "as written" (`claims.py:91`), but a percentage of 1,000 or more is still cut in two. Running the extractor, "It grew 1,200%." gives the claims "200%" and "1", and "Coverage rose 1,050.5% last week." gives "050.5%" and "1". The card wrote neither, and a "contradicted" answer on one sends the card back to the judge. This is an uncommon case.
F5.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:198 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:198 chk=n,y,n,n family=label-claim fix=put the premise that each label belongs to (its id or its words) in the label row, give each saved source copy the id of its evidence entry so the two can be matched, and add a test; how labels pair with premises must be stated, because the card template is not written yet first=A5 origin=new: The verifier cannot check a label claim, meaning a card's statement of who said a premise. For the labels `["Owner answer", "Owner answer"]` the extractor gives two rows that are identical apart from their id, each with text "Owner answer" and sentence "Owner answer" (reproduced in memory). The brief sends only the id, card, kind, text and sentence, and the card's list of premise ids is dropped (`claims.py:47`). So the verifier cannot tell which premise is said to come from the owner, yet its instructions tell it to check that the source supports the claim's meaning (`verifier.md:8`).
F5.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:55 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:62 chk=n,y,n,n family=extraction fix=let the line number after a file path and the range after a question code accept the same dashes and commas as other numbers, let a percentage start with a decimal point, and add these cases to `test_no_row_holds_part_of_a_written_number` first=A5 origin=new: The comment says every pattern holding digits is built from the shared number form, "so none cuts a number". That is false: the file path and question code patterns are written separately (`claims.py:62`, `claims.py:66`). Reproduced in memory:
F5.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:322 anchor="`.dev/issues/917/spec/contract.md` binds as amended" chk=n,n,n,y family=unverified-rewrite fix=do not put the "UNVERIFIED first=A5 origin=late: " prefix on a field that only allows fixed words (`class`, `confidence_level`); keep the value and record the claim in the `unverified` list of `checks.json`; write `Unverified` for a premise's `label` field; add a test: the card's fixed-word fields can now be overwritten with values the shared format file does not allow. Each of these fields now gets its own claim. No saved source is likely to settle a classification or a confidence level, so "unverified" is a likely answer. The script then writes `"class": "UNVERIFIED: OPEN"` and `"confidence_level": "UNVERIFIED: moderate"`. The only allowed values are DECIDED, LOCKED, MOVED or OPEN, and high, moderate or low (`src/superclaude/cli/review/decide/contract.py:74-76`). A `premises[].label` field likewise becomes "UNVERIFIED: Owner answer".
F5.4 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md:11 anchor=src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md:22 chk=n,y,n,n family=brief-status fix=say in `verifier.md` that the single item of a claim that states no fact is `supported` first=A5 origin=fix-induced: the instructions ask for one item on a question or title but give it no status. Line 22 says to use `unverified` when no saved source settles an item. No source settles "Which colour?", so a verifier following the text can answer `unverified`. The script then rewrites the title or question as "UNVERIFIED: ...". Titles, questions and very short pieces only now all get rows, so this can hit every card.
F5.5 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:74 anchor="A quotation over two or more sentences stays one claim" chk=n,n,n,y family=quotation fix=treat a whole field as one quotation only when it is a single quoted span, and count a straight double quote as opening a quotation only at the start of the text or after a space or bracket; add both cases as tests first=A5 origin=fix-induced: quotation detection fails in two uncommon cases. First, one stray quote mark breaks a real quotation: `A 5" pipe leaks. The owner said "Keep it green. Never paint it red."` is cut between "Keep it green." and "Never paint it red.". Second, the pattern at `claims.py:53` treats any field that starts and ends with a quote mark as one quotation, so `"Green" was rejected. We chose "red."` is two sentences but yields one claim.
F5.7 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:53 anchor="A field with fixed words (class, confidence_level) gets no UNVERIFIED prefix: its value is kept" chk=n,n,n,y family=unverified-rewrite fix=treat the `reason` field of a `flips` row as a fixed-word field (one claim, never prefixed, still listed as unverified in `checks.json`), and add a test with a flips row covers="A field with fixed words ... gets no UNVERIFIED prefix first=A5 origin=late: its value is kept": a flips row's `reason` allows only `cost`, `reversibility`, `evidence` or `owner_fit` (`src/superclaude/cli/review/decide/pipeline/sensitivity.py:69-72`). The code protects only `class` and `confidence_level`, so an unverified answer rewrites it to `UNVERIFIED: owner_fit` (reproduced in memory).
F5.8 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:190 anchor=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:39 chk=n,y,n,n family=extraction fix=make no claim from the id values in a flips row (`flips[].alternate_winner` and `flips[].premises[]`), without dropping the card's own `premises` text, and add a test first=A5 origin=late: the code says no option id goes to the verifier, and that id fields have no text to check (`claims.py:48`, `claims.py:190-191`), but a flips row's `alternate_winner` is an option id. A row with winner `o2` and premise `p1` yields the claims `o2` and `p1`, and an unverified answer overwrites them with `UNVERIFIED: o2` and `UNVERIFIED: p1` (reproduced in memory). The card then points at an option and a premise that do not exist.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/review/decide/pipeline/claims.py:8
src/superclaude/cli/review/decide/pipeline/claims.py:13
src/superclaude/cli/review/decide/pipeline/claims.py:16
src/superclaude/cli/review/decide/pipeline/claims.py:60
src/superclaude/cli/review/decide/pipeline/claims.py:66
src/superclaude/cli/review/decide/pipeline/claims.py:76
src/superclaude/cli/review/decide/pipeline/claims.py:78
src/superclaude/cli/review/decide/pipeline/claims.py:81
src/superclaude/cli/review/decide/pipeline/claims.py:84
src/superclaude/cli/review/decide/pipeline/claims.py:88
src/superclaude/cli/review/decide/pipeline/claims.py:89
src/superclaude/cli/review/decide/pipeline/claims.py:100
src/superclaude/cli/review/decide/pipeline/claims.py:102
src/superclaude/cli/review/decide/pipeline/claims.py:110
src/superclaude/cli/review/decide/pipeline/claims.py:114
src/superclaude/cli/review/decide/pipeline/claims.py:126
src/superclaude/cli/review/decide/pipeline/claims.py:127
src/superclaude/cli/review/decide/pipeline/claims.py:130
src/superclaude/cli/review/decide/pipeline/claims.py:131
src/superclaude/cli/review/decide/pipeline/claims.py:141
src/superclaude/cli/review/decide/pipeline/claims.py:142
src/superclaude/cli/review/decide/pipeline/claims.py:145
src/superclaude/cli/review/decide/pipeline/claims.py:147
src/superclaude/cli/review/decide/pipeline/claims.py:180
src/superclaude/cli/review/decide/pipeline/claims.py:208
src/superclaude/cli/review/decide/pipeline/claims.py:209
src/superclaude/cli/review/decide/pipeline/claims.py:210
src/superclaude/cli/review/decide/pipeline/claims.py:231
src/superclaude/cli/review/decide/pipeline/claims.py:232
src/superclaude/cli/review/decide/pipeline/claims.py:239
src/superclaude/cli/review/decide/pipeline/claims.py:240
src/superclaude/cli/review/decide/pipeline/claims.py:245
src/superclaude/cli/review/decide/pipeline/claims.py:247
src/superclaude/cli/review/decide/pipeline/claims.py:249
src/superclaude/cli/review/decide/pipeline/claims.py:250
src/superclaude/cli/review/decide/pipeline/claims.py:326
src/superclaude/cli/review/decide/pipeline/claims.py:330
src/superclaude/cli/review/decide/pipeline/claims.py:333
src/superclaude/cli/review/decide/pipeline/claims.py:337
src/superclaude/cli/review/decide/pipeline/claims.py:340
src/superclaude/cli/review/decide/pipeline/claims.py:341
src/superclaude/cli/review/decide/pipeline/claims.py:342
src/superclaude/cli/review/decide/pipeline/claims.py:361
src/superclaude/cli/review/decide/pipeline/claims.py:363
src/superclaude/cli/review/decide/pipeline/claims.py:384
src/superclaude/cli/review/decide/pipeline/claims.py:409
src/superclaude/cli/review/decide/pipeline/claims.py:420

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
