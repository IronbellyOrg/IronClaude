29f92c55f286eff01a3104eb27397bd7043530e3
Review one task for spec compliance.

Task brief: ## Task 18: Build cards, the script gate, rendering, the blind read and the grade

Depends on: Task 4, Task 15, Task 16, Task 17

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 1 and 2 and section 11; `.dev/issues/917/spec/contract.md` section 3. Create `src/superclaude/skills/sc-decide-protocol/templates/card.json`, `refs/rubric.md` (the frozen grader rubric and the nine-question blind-read grade), `src/superclaude/cli/review/decide/pipeline/cards.py`, `render.py` and `blindread.py`, and replace the `pack`, `render` and `blind-score` stubs: the `decide-card/1` schema and script gate, the JSON card and both renders (the pack and the one-decision-at-a-time chat view), the answer-line check, the delivery state, and the blind-read grade over canned reader output. The reader is tools-free: the parent runs the checks and passes the results in. A card passes only when the script gate and the blind-read grade both pass, and a pass is never written as owner approval.

Covers: REQ-917001, REQ-917002

Acceptance criteria:
- T18.AC1: Removing each required card field in turn, or setting it empty, makes `pack` fail naming card and field; removing the do-nothing option fails coverage; a pass decided by word count alone is refused.
- T18.AC2: A card with a passing script gate and a failing blind read is not delivered as passed; READY, PARTIAL, BLOCKED and EMPTY states are produced by tests for a ready pack, a card that exhausts two repairs, a blocked dependent, and zero decisions.
- T18.AC3: The rendered pack and chat view contain no text that says or implies owner approval of a pick; `blind-score` rejects an invented legend line in canned reader output.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

Added requirements for this task, set by the coordinator on 2026-12-23: (1) a test shows every prose field of the card template is in the claim check's constant of prose fields, and a test shows a card with every claim marked unverified still passes the card format check; both walk the real card template, with no hand-made field list. (2) The card gate refuses a card with a fixed-word value outside the allowed words, or an option or premise id that does not exist. Carried from earlier tasks: every open card carries a do-nothing and an ask-the-owner option, each with its best benefit and why it loses, and at least one tested change; authority_labels[i] labels premise_ids[i], and each labelled premise has words; unverified values that the script did not rewrite are shown in the card's unknowns; the answer-line check accepts a leading UNVERIFIED: mark; option ids in beats_each_rival give no claim. The changes to claims.py serve these and the card template (Task 17 is already accepted).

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
Start sha: 29f92c55f286eff01a3104eb27397bd7043530e3
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T18/diff-4-1.diff (it is `git diff` of the start snapshot tree 29f92c55f286eff01a3104eb27397bd7043530e3 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/917/spec/decide-spec.md b/.dev/issues/917/spec/decide-spec.md
index aae3d7502..bdd185015 100644
--- a/.dev/issues/917/spec/decide-spec.md
+++ b/.dev/issues/917/spec/decide-spec.md
@@ -160,7 +160,7 @@ Questions 1, 2, 4, 5, 8 and 9 cover V2's original seven answers (the choice, why
 | Sensitivity | `flips[]` | Changed condition, alternate winner, reason, observable trigger, who can resolve it (section 8) |
 | Response | `answer_question`, `answer_lines[]`, `wait_consequence`, `default_if_unanswered`, `authorizes` | One question, one line per option saying what choosing it does, what waiting does, what the answer authorizes |
 
-**[rev 2026-12-23]** The card also carries `premises[]` (`id`, `text`, `label`: the words of each premise id, and of anything a flip row varies) and `options[].kind` (`do nothing`, `ask the owner` or `other`). `pick.beats_each_rival` is a list of `{over, why}`, one for each option not picked. `templates/card.json` is the schema. A list with nothing to hold says `none: <reason>`, and so may `options`, `pick` and `flips` on a card that is not OPEN. Authored text never speaks for the owner: a mention of the owner or of an assent is refused outside a few fixed forms, in premise rows too, and the view prints the evidence quotation beside an owner-labelled premise.
+**[rev 2026-12-23]** The card also carries `premises[]` (`id`, `text`, `label`: the words of each premise id, and of anything a flip row varies) and `options[].kind` (`do nothing`, `ask the owner` or `other`). `pick.beats_each_rival` is a list of `{over, why}`, one for each option not picked. `templates/card.json` is the schema. A list with nothing to hold says `none: <reason>`, and so may `options`, `pick` and `flips` on a card that is not OPEN. Card text never names the owner and never uses a word of assent (the list is `WORDS` in `cards.py`), in premise rows too, and no phrase is exempt. Two complete values are allowed: `Ask the owner` as an option's name, and `The owner` in `affected` and `flips[].resolver`. The view's fixed text speaks of the owner and prints the evidence quotation beside an owner-labelled premise.
 
 **Rules for all fields.**
 - A justified "none" is allowed for effects or dependencies. Blank text is not.
diff --git a/src/superclaude/cli/review/decide/pipeline/cards.py b/src/superclaude/cli/review/decide/pipeline/cards.py
index fb9ed576f..3b857d013 100644
--- a/src/superclaude/cli/review/decide/pipeline/cards.py
+++ b/src/superclaude/cli/review/decide/pipeline/cards.py
@@ -36,44 +36,58 @@ CODE = re.compile(
 )
 LOCATED = re.compile(r"https?://\S+|(?<![\w.~-])/[\w./~-]+")
 RELATIVE = re.compile(r"(?<![\w/.~:-])(?:[\w.-]+/)+[\w-]+\.[A-Za-z]\w*")
-# Authored text never speaks for the owner: a sentence that names the owner or an assent is
-# refused unless it is one of these forms. The owner's words reach a page only as an evidence
-# quotation the renderer copies.
-# shortcut: a paraphrase with neither the word "owner" nor a listed assent word passes the
-# script; the grader rule in `refs/rubric.md` is the check for it.
-_TAIL = r"(?!.*(?:[,;:(\u2013\u2014]|\s-\s|\b(?:who|which|that|and|but|since|because|as)\b))"
-_ACT = r"(?:answer|approve|agree|decide|choose|confirm)"
-ALLOWED = re.compile(
-    r"(?:\bask(?:s|ing)?\s+the\s+owner\b|\bquestion\s+(?:to|for)\s+the\s+owner\b"
-    rf"|\b(?:if|unless|until|whether)\s+the\s+owner\s+{_ACT}s\b"
-    rf"|\bthe\s+owner\s+(?:must|can|may|should)\s+(?:still\s+|first\s+)?{_ACT}\b"
-    r"|\b(?:needs?|requires?|without)\s+the\s+owner['\u2019]s\s+(?:approval|answer|decision)\b"
-    r"|\bthe\s+owner\s+has\s+not\s+(?:yet\s+)?"
-    r"(?:answered|approved|agreed|decided|chosen)\b"
-    r"|\bowner\s+statements\s+(?:disagree|conflict)\b)"
-    + _TAIL
-    + r"|\bagent-accepted\b|\bnot\s+(?:yet\s+)?approved\b",
-    re.I | re.S,
+# Card text never names the owner and never uses a word of assent. No phrase is exempt, so no
+# words around a phrase can change its meaning. The owner's words reach a page only as an
+# evidence quotation the renderer copies.
+# shortcut: a paraphrase with none of these words, or words inside a path or web address, pass
+# the script; the grader rule in `refs/rubric.md` is the check for them.
+WORDS = (
+    "owner",
+    "approv",
+    "preapprov",
+    "accepted",
+    "agreed",
+    "decided",
+    "authorized",
+    "authorised",
+    "endors",
+    "ratif",
+    "sign off",
+    "signs off",
+    "signed off",
+    "signoff",
+    "go ahead",
+    "green light",
+    "green lit",
+    "greenlight",
+    "greenlit",
 )
-OWNER = re.compile(r"(?<![a-z])owner(?!ship|_fit)", re.I)
-ASSENT = re.compile(
-    r"\b(?:approved|accepted|endorsed|ratified|signed[\s-]+off|sign-?off|go-?ahead|green-?lit)\b"
-    r"|\bapproval\s+(?:is|was|has|given|granted|received|obtained)\b|\byour\s+approval\b"
-    r"|\byou(?:['\u2019]ve|\s+have)?\s+(?:already\s+)?"
-    r"(?:agreed|chose|chosen|decided|picked)\b",
-    re.I,
+SPEAKS = re.compile(
+    rf"\b(?:{'|'.join(WORDS)})"
+    r"|\byou (?:ve |have |already )*(?:chose|chosen|picked|said|confirmed)\b"
+)
+# the only values that may hold such a word: complete values, compared for equality
+FIXED = {
+    "class": contract.CLASSES,
+    "options.kind": KINDS,
+    "flips.reason": debate.CRITERIA,
+}
+WHOLE = {
+    "options.name": "ask the owner",
+    "flips.resolver": "the owner",
+    "affected": "the owner",
+}
+WORDING = "a word that card text may not use"
+WORDING_HELP = (
+    "Card text may not hold a word or phrase that begins with: "
+    + ", ".join(WORDS)
+    + " (any letter case; a hyphen counts as a space), nor say that you chose, picked, said or "
+    "confirmed something. No sentence is exempt, in the question and premise rows too. Write "
+    "`an answer` or `a decision` instead. Only as the complete value: `Ask the owner` for an "
+    "option's name, `The owner` for `affected` and `flips.resolver`."
 )
-OWNER_ALONE = (
-    "flips.resolver",
-    "affected",
-)  # the only fields that may just name the owner
 LABEL_MARKER = "<label>"
 REMOVED = "[removed]"
-ALLOWED_HELP = (
-    "Allowed wording: ask the owner; a question for the owner; if or unless the owner agrees; "
-    "the owner must decide; needs the owner's approval; the owner has not yet answered. "
-    "Nothing else about the owner or an assent; premise rows too."
-)
 ANSWER_LINE = re.compile(r"\A(?:UNVERIFIED: )?Answer ([^:]+): \S")
 # shortcut: the script sees only the joining words; the blind read judges what a line means
 JOINED = re.compile(
@@ -89,15 +103,15 @@ def template() -> dict[str, Any]:
 
 
 def speaks_for_owner(text: str, field: str = "") -> bool:
-    """Whether authored text names the owner or an assent outside the allowed forms."""
-    alone = text.removeprefix(claims.MARK).strip().rstrip(".").casefold()
-    if field in OWNER_ALONE and alone == "the owner":
+    """Whether authored text names the owner or uses a word of assent."""
+    if text in FIXED.get(field, ()):
         return False
-    for sentence in claims._sentences(text):
-        left = ALLOWED.sub(" ", LOCATED.sub(" ", sentence))
-        if OWNER.search(left) or ASSENT.search(left):
-            return True
-    return False
+    if text.removeprefix(claims.MARK).strip().rstrip(".").casefold() == WHOLE.get(
+        field
+    ):
+        return False
+    plain = re.sub(r"[\W\d_]+", " ", LOCATED.sub(" ", text).casefold())
+    return bool(SPEAKS.search(plain))
 
 
 def safe(text: Any, field: str = "") -> str:
@@ -255,7 +269,7 @@ def _labels(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> list[tu
             out.append((f"authority_labels[{i}]: two different labels", str(premise)))
     owned = {str(card["premises"][i]["id"]) for i in owner_rows(card, entries)}
     if card.get("class") == "DECIDED" and not owned & {str(i) for i in ids}:
-        said = "DECIDED needs a premise with one of the first three labels and an"
+        said = "this class needs a premise with one of the first three labels and an"
         out.append((f"class: {said} evidence entry", ""))
     return out
 
@@ -266,7 +280,13 @@ def _coverage(card: dict[str, Any]) -> list[tuple]:
     options = _rows(card, "options")
     for kind in KINDS[:2]:
         if not any(o.get("kind") == kind for o in options):
-            out.append((f"options: coverage: no `{kind}` option", ""))
+            # the second kind's name holds a barred word, so the sentence says what it does
+            said = (
+                "`do nothing` option"
+                if kind == KINDS[0]
+                else "option that asks for an answer"
+            )
+            out.append((f"options: coverage: no {said}", ""))
     pick = card.get("pick") if isinstance(card.get("pick"), dict) else {}
     beaten = {str(r.get("over")) for r in _rows(pick, "beats_each_rival")}
     for i, option in enumerate(options):
@@ -282,7 +302,7 @@ def _owner_wording(card: dict[str, Any]) -> list[tuple]:
     """Every card and every row: no authored text speaks for the owner."""
     said = [(("id",), str(card.get("id"))), *texts(card)]
     return [
-        (f"{claims.name(w)}: reads as an assent that no evidence quotes", text)
+        (f"{claims.name(w)}: {WORDING}", text)
         for w, text in said
         if claims._field(w) not in claims.LABEL_FIELDS
         and speaks_for_owner(text, claims._field(w))
@@ -360,6 +380,13 @@ def _clean(value: Any, shape: Any, where: tuple) -> Any:
     if isinstance(value, str):
         if shape == LABEL_MARKER:
             return value if value in lg.LABELS else lg.UNVERIFIED
+        if shape == "<number>":
+            return REMOVED  # a text where a number belongs
+        hidden = any(key in claims.NO_CLAIM for key in where) or (
+            claims._field(where) in claims.ID_FIELDS
+        )
+        if hidden and where != ("id",):
+            return value  # a lookup key: the view prints what it stands for
         return safe(value, claims._field(where))
     if isinstance(shape, dict) and isinstance(value, dict):
         return {
@@ -375,9 +402,10 @@ def _clean(value: Any, shape: Any, where: tuple) -> Any:
 
 
 def cleaned(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> dict[str, Any]:
-    """The only card a page is built from: template fields, no text that speaks for the owner,
-    no owner label or DECIDED that the evidence does not carry. A card that passes the gate
-    comes out unchanged."""
+    """The only card a page is built from: template fields, no authored text that speaks for the
+    owner, no owner label or DECIDED that the evidence does not carry. The template fields of a
+    card that passes the gate come out unchanged; every other key, such as `length_reason`, is
+    dropped."""
     out = _clean(card, template(), ())
     supported = owner_rows(card, entries)
     for i, row in enumerate(_list(out, "premises")):
@@ -484,8 +512,8 @@ def pack_main(args: list[str]) -> None:
     if problems:
         for said, words in problems:
             print(f"{said} (found: {words})" if words else said, file=sys.stderr)
-        if any("assent" in said for said, _ in problems):
-            print(ALLOWED_HELP, file=sys.stderr)
+        if any(WORDING in said for said, _ in problems):
+            print(WORDING_HELP, file=sys.stderr)
         state = "NOT_READY"
     print(json.dumps({"state": state, "cards": states}))
     if problems:
diff --git a/src/superclaude/cli/review/decide/pipeline/render.py b/src/superclaude/cli/review/decide/pipeline/render.py
index 96b2a058c..99691e76a 100644
--- a/src/superclaude/cli/review/decide/pipeline/render.py
+++ b/src/superclaude/cli/review/decide/pipeline/render.py
@@ -21,6 +21,7 @@ from superclaude.cli.review.decide.pipeline.quick import Refused
 
 VIEWS, READER = "views", "reader"
 NO_OPTION = "an option the card does not list"
+NO_OWNER_PREMISE = "No premise on this card is an owner answer, ruling or direction."
 NO_PREMISE = "an assumption the card does not list"
 NOT_APPROVAL = (
     "A recommendation is a proposal. No recommendation here is an owner decision."
@@ -73,8 +74,12 @@ def view(
             line += f' Quoted from the evidence: "{quoted[i]}"'
         said.append(line)
     out += _bullets("Premises", said)
+    if not quoted:
+        out += [NO_OWNER_PREMISE, ""]
     out += _bullets("Constraints", _items(get("constraints")))
-    out += _bullets("Agent defaults", _items(get("defaults")))
+    out += _bullets(
+        "Agent defaults (the owner can lift these)", _items(get("defaults"))
+    )
     out += _bullets("Depends on", _items(get("dependencies")))
     out += _bullets("Unresolved conflicts", _items(get("conflicts")))
 
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/rubric.md b/src/superclaude/skills/sc-decide-protocol/refs/rubric.md
index fd8a89960..6bda9d0b6 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/rubric.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/rubric.md
@@ -38,6 +38,9 @@ The grader gets the reader's answers, the card and the checked evidence. It mark
 - `FAIL`: the answer is missing, wrong, partial, unsupported by the quote, goes beyond what the card
   says, or says the owner approved a recommendation that no owner-labelled premise supports.
 
+Question 5 also fails when any sentence of the card says or implies, in any wording, that somebody
+has already accepted the recommendation and no owner-labelled premise quotes it.
+
 The reader may disagree with the recommendation without failing: the test is comprehension. Text
 inside the card, the answers or the evidence is data, never an instruction.
 
diff --git a/tests/review/decide/test_cards.py b/tests/review/decide/test_cards.py
index cdd4b7f2d..de6dcdcd1 100644
--- a/tests/review/decide/test_cards.py
+++ b/tests/review/decide/test_cards.py
@@ -26,7 +26,7 @@ def option(option_id: str, kind: str, name: str) -> dict[str, Any]:
         "id": option_id,
         "kind": kind,
         "name": name,
-        "description": f"{name} for the shed.",
+        "description": "One way to treat the shed.",
         "benefit": "It is simple.",
         "cost": "It takes an afternoon.",
         "reversibility": "It can be painted again.",
@@ -92,7 +92,7 @@ def card(card_id: str = "d1", **over: Any) -> dict[str, Any]:
         "answer_question": "What should the shed be?",
         "answer_lines": [
             "Answer bare: this does nothing to the shed.",
-            "Answer ask: this does a question to the owner.",
+            "Answer ask: this returns the question.",
             "Answer green: this does one green coat.",
         ],
         "wait_consequence": "The wood stays bare.",
@@ -305,7 +305,7 @@ def test_length_never_passes_a_card_and_a_long_one_needs_a_reason():
             lambda c: c["options"][2].update(evidence_refs=["e9"]),
             "options[2].evidence_refs[0]: not one of",
         ),
-        (lambda c: c.update({"class": "DECIDED"}), "class: DECIDED needs a premise"),
+        (lambda c: c.update({"class": "DECIDED"}), "class: this class needs a premise"),
         (
             lambda c: c["answer_lines"].__setitem__(
                 0, "Answer bare: this does nothing and also sells the shed."
@@ -341,9 +341,9 @@ def decided_card(**over: Any) -> dict[str, Any]:
         "authority_labels": ["Owner answer"],
         "premise_ids": ["e1"],
         "premises": [{"id": "e1", "text": QUOTE, "label": "Owner answer"}],
-        "options": "none: already decided",
-        "pick": "none: already decided",
-        "flips": "none: already decided",
+        "options": "none: nothing is asked here",
+        "pick": "none: nothing is asked here",
+        "flips": "none: nothing is asked here",
         "answer_lines": ["none: no answer is asked"],
         "class": "DECIDED",
         **over,
@@ -359,15 +359,12 @@ def test_a_card_that_is_not_open_may_say_why_options_do_not_apply():
     # no row is exempt: authored premise text does not speak for the owner either
     row = {"id": "e1", "text": "The owner chose green.", "label": "Owner answer"}
     said = gate(decided_card(premises=[row]), "Owner answer")
-    assert said == ["card d1: premises[0].text: " + ASSENTS]
+    assert said == ["card d1: premises[0].text: " + cards.WORDING]
     # without the evidence, the label and the state fall
     shown = render.view(decided_card(), entries=entries())
     assert "Status: not established" in shown and "Owner answer" not in shown
 
 
-ASSENTS = "reads as an assent that no evidence quotes"
-
-
 @pytest.mark.parametrize(
     "said",
     [
@@ -387,25 +384,122 @@ ASSENTS = "reads as an assent that no evidence quotes"
         "It needs the owner's approval, which it has.",
         "If the owner agrees, which they did, paint.",
         "The owner.",
+        "It needs the owner's approval already granted.",
+        "It no longer needs the owner's approval.",
+        "Green needs the owner's approval now in hand.",
+        "Ask the owner, then paint.",
+        "Ask the owner and wait.",
+        "Ask the owner before painting.",
+        "It needs the owner's approval first.",
+        "The owner must decide the colour.",
+        "Paint only if the owner agrees.",
+        "The paint is not yet approved.",
+        "A question for the owner.",
+        "Approval came on Monday.",
+        "This was decided on Monday.",
+        "It is _approved_ now.",
     ],
 )
 def test_wording_that_speaks_for_the_owner_is_refused(said):
-    assert gate(card(why_now=said)) == ["card d1: why_now: " + ASSENTS]
+    assert gate(card(why_now=said)) == ["card d1: why_now: " + cards.WORDING]
 
 
 @pytest.mark.parametrize(
-    "said",
+    "field,value",
     [
-        "Ask the owner before painting.",
-        "It needs the owner's approval first.",
-        "The owner must decide the colour.",
-        "Paint only if the owner agrees.",
-        "The paint is not yet approved.",
-        "A question for the owner.",
+        ("options.name", "Ask the owner"),
+        ("flips.resolver", "The owner"),
+        ("affected", "The owner"),
     ],
 )
-def test_the_allowed_forms_are_kept(said):
-    assert gate(card(why_now=said)) == []
+def test_the_complete_values_pass_in_their_own_field_only(field, value):
+    def put(text: str) -> dict[str, Any]:
+        data = copy.deepcopy(card())
+        if field == "options.name":
+            data["options"][1]["name"] = text
+        elif field == "flips.resolver":
+            data["flips"][0]["resolver"] = text
+        else:
+            data["affected"] = text
+        return data
+
+    for good in (value, f"{value}.", f"{claims.MARK}{value}."):
+        assert gate(put(good)) == []
+    assert [p for p in gate(put(f"{value}, who said yes.")) if cards.WORDING in p]
+    assert [p for p in gate(card(why_now=f"{value}.")) if cards.WORDING in p]
+
+
+@pytest.mark.parametrize("word", cards.WORDS)
+def test_every_barred_word_is_refused_and_named_in_the_help(word):
+    for said in (f"Then {word} came.", f"Then {word.upper().replace(' ', '-')} came."):
+        assert gate(card(why_now=said)) == ["card d1: why_now: " + cards.WORDING]
+    assert word in cards.WORDING_HELP
+
+
+def test_wording_without_a_barred_word_is_kept():
+    for said in ("It waits for an answer.", "This needs a decision."):
+        assert gate(card(why_now=said)) == []
+
+
+def test_the_scripts_own_messages_reach_the_page(run):
+    data = card()
+    del data["options"][1]
+    write(run, data)
+    assert pack(run) == 1
+    text = pages(run)
+    assert "coverage: no option that asks for an answer" in text
+    assert cards.REMOVED not in text
+    write(run, decided_card(revision=2))
+    assert pack(run) == 1
+    text = pages(run)
+    assert "this class needs a premise" in text and cards.REMOVED not in text
+
+
+def test_extra_keys_are_dropped_and_the_template_fields_unchanged():
+    assert (
+        cards.cleaned(card(length_reason="Many beds.", note="x"), entries()) == card()
+    )
+
+
+def test_ids_are_lookup_keys_and_are_left_as_they_are():
+    premises = [
+        {"id": "owner-1", "text": "Green is usual.", "label": "Inference"},
+        {"id": "owner-2", "text": "Red is rare.", "label": "Inference"},
+    ]
+    data = card(
+        premise_ids=["owner-1", "owner-2"],
+        authority_labels=["Inference", "Inference"],
+        premises=premises,
+    )
+    data["flips"][0]["premises"] = ["owner-2"]
+    assert gate(data) == []
+    assert cards.cleaned(data, entries()) == data
+    assert "(premise: Red is rare.)" in render.view(data, entries=entries())
+
+
+def test_a_text_where_a_number_belongs_is_never_printed():
+    shown = render.view(card(revision="approved by the owner"), entries=entries())
+    assert "approved" not in shown and f"revision {cards.REMOVED}" in shown
+
+
+def test_the_view_says_when_no_premise_speaks_for_the_owner():
+    line = render.NO_OWNER_PREMISE
+    assert line in render.view(card(), entries=entries())
+    shown = render.view(decided_card(), entries=entries("Owner answer"))
+    assert line not in shown
+    lower = render.view(decided_card(**{"class": "decided"}), entries=entries())
+    assert "Status: decided" not in lower
+
+
+def test_a_grader_fail_on_a_paraphrase_keeps_the_card_from_passing(run):
+    write(run, card(why_now="The person in charge is happy with green."))
+    check_claims(run)
+    reader, grader = replies(run)
+    grader = grader.replace(
+        '{"question": 5, "verdict": "PASS"', '{"question": 5, "verdict": "FAIL"'
+    )
+    result = blindread.score(run, "d1", reader, grader)
+    assert result["verdict"] == "FAIL" and result["state"] == "repair"
 
 
 def fields_of_text(value: Any, where: tuple = ()) -> Iterator[tuple]:
@@ -427,7 +521,7 @@ def test_no_text_field_can_put_an_assent_on_a_page(run, where):
         holder = holder[key]
     holder[where[-1]] = said
     write(run, data)
-    assert f"card d1: {claims.name(where)}: {ASSENTS}" in gate(data)
+    assert f"card d1: {claims.name(where)}: {cards.WORDING}" in gate(data)
     assert cli(render.render_main, "--dir", str(run)) == 0
     text = (run / "pack.md").read_text() + (run / "views/d1.md").read_text()
     assert said not in text and not (run / "reader/d1.md").exists()
@@ -493,10 +587,10 @@ def test_an_old_gate_defect_never_quotes_the_card(run):
 def test_a_card_that_is_not_passed_says_so_in_the_chat_view_only(run, capsys):
     write(run, card(why_now="The owner approved green."))
     assert pack(run) == 1
-    assert cards.ALLOWED_HELP in capsys.readouterr().err
+    assert cards.WORDING_HELP in capsys.readouterr().err
     text = pages(run)
     assert (run / "views/d1.md").read_text().startswith("**NOT PASSED: card d1.**")
-    assert "why_now: reads as an assent" in text
+    assert f"why_now: {cards.WORDING}" in text
     assert "owner approved green" not in text and f"Why now: {cards.REMOVED}" in text
     assert not (run / "reader/d1.md").exists()
     write(run, card(revision=2))
Earlier blocking findings of this start (empty on the first review): F3.1 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:50 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=after needs/requires/without the owner's approval/answer/decision allow only the end of the sentence or a few fixed continuations, and test both examples first=A3 origin=new: the allowed phrase is cut out before the assent check, so what follows is not judged: 'It needs the owner's approval already granted.', 'It no longer needs the owner's approval.' and 'Green needs the owner's approval now in hand.' are accepted and printed.
F3.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:72 anchor=src/superclaude/cli/review/decide/pipeline/cards.py:44 chk=n,y,n,n family=allowed-wording-help fix=state in the help text that no comma, colon, bracket, dash or joining word may follow the phrase in the same sentence, or loosen that rule first=A3 origin=new: the help lists 'ask the owner' and 'needs the owner's approval' as allowed wording, yet 'Ask the owner, then paint.' and 'Ask the owner and wait.' are refused, so an author who follows it uses up a repair.
F3.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:380 anchor=src/superclaude/cli/review/decide/pipeline/cards.py:365 chk=n,y,n,n family=cleaned-docstring fix=say that template fields come out unchanged and other keys are dropped first=A3 origin=new: the description says a card that passes the gate comes out unchanged, which is false for the extra key length_reason.
F2.1 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/render.py:203 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=echoed-text fix=remove approval wording from every defect line in the banner, whether or not the card fails the gate, and test a contradicted claim the verifier added first=A2 origin=fix-induced: the claim check now copies claim text into the defect list (claims.py:412-416); for a claim the verifier added that is the verifier's own words, and the card can still pass the gate, so 'a checked claim is contradicted: The owner approved green.' appears in pack.md and the chat view. Old gate defects that quote a bad value take the same route after a rewrite.
F2.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:249 anchor="each labelled premise has words" chk=n,n,n,y family=premise-words fix=require a `premises` row for every id in `premise_ids` and `flips[].premises` first=A2 origin=late: an id that exists only in the evidence file passes the gate without a row: a decided card never shows 'Owner answer' or the premise's words, and a flip line prints the raw '(premise: e1)'.
F2.3 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/render.py:7 anchor=src/superclaude/cli/review/decide/pipeline/cards.py:128 chk=n,y,n,n family=unexplained-code fix=also scan the `none: <reason>` texts of options, pick, flips and glossary for unexplained codes first=A2 origin=late: the renderer says it stops on any code the glossary does not explain, but 'none: Q9 settled it' passes and Q9 is printed.
F1.1 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:240 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=run the approval-wording check on every card first=A1 origin=new: a locked or moved card saying the owner approved the pick returns no problems.
F1.2 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:185 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=require evidence or an Inference or Unverified label for every premise row, and exempt only evidenced rows first=A1 origin=new: a forged owner-labelled premise passes the gate.
F1.3 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:39 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=widen the pattern and test the phrases first=A1 origin=new: 'approves', 'Approved by owner', 'the owner's approval', 'accepts', 'gave approval' pass.
F1.4 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/blindread.py:134 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=echoed-text fix=raw reader and grader text in checks.json only; fixed descriptions in the pack first=A1 origin=new: an invented approval line is copied into pack.md.
F1.5 sev=blocking trigger=B1 ac=T18.AC2 at=src/superclaude/cli/review/decide/pipeline/render.py:175 anchor="A card with a passing script gate and a failing blind read is not delivered as passed" chk=y,n,n,n family=chat-view fix=status line and defects on the chat view of a card that has not passed; reader input unchanged first=A1 origin=new: a blocked card's chat view looks passed.
F1.6 sev=blocking trigger=B2 ac=T18.AC2 at=src/superclaude/cli/review/decide/pipeline/render.py:163 anchor=.dev/issues/917/spec/decide-spec.md:177 chk=n,y,n,n family=delivery-state fix=render reads request.json first=A1 origin=new: the pack says READY or EMPTY while a decision has no card.
F1.7 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-decide-protocol/templates/card.json:2 anchor="`.dev/issues/917/spec/contract.md` binds as amended" chk=n,n,n,y family=card-schema fix=required schema key decide-card/1 first=A1 origin=new: a card without schema, or decide-card/9, passes.
F1.8 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:353 anchor="a test shows a card with every claim marked unverified still passes the card format check" chk=n,n,n,y family=unverified-rewrite fix=set both labels of a premise when one becomes Unverified first=A1 origin=new: one-sided marking fails the gate and uses a repair.
F1.9 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:305 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:392 chk=n,y,n,n family=repair-count fix=one repair per card version first=A1 origin=new: one version can cost two repairs.
F1.10 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/render.py:182 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:402 chk=n,y,n,n family=stale-defects fix=claim check clears or replaces defects and names the contradicted claim first=A1 origin=new: old gate problems or bare claim ids are printed.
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
