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
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T18/diff-2-1.diff (it is `git diff` of the start snapshot tree 29f92c55f286eff01a3104eb27397bd7043530e3 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/cli/review/decide/pipeline/blindread.py b/src/superclaude/cli/review/decide/pipeline/blindread.py
index d0609d69c..e7ddf6e66 100644
--- a/src/superclaude/cli/review/decide/pipeline/blindread.py
+++ b/src/superclaude/cli/review/decide/pipeline/blindread.py
@@ -73,38 +73,44 @@ def _grades(text: str) -> dict[int, dict[str, Any]]:
         raise BlindError(f"E-BLIND-REPLY: grader: {exc}") from None
 
 
-def failures(card: dict[str, Any], shown: str, reader: str, grader: str) -> list[str]:
-    """Why the card fails; empty when it passes. `shown` is what the reader was given."""
+def failures(
+    card: dict[str, Any], shown: str, reader: str, grader: str
+) -> list[tuple[str, str]]:
+    """Why the card fails, as (fixed description, what was said); empty when it passes.
+
+    `shown` is what the reader was given. Only the description goes into the pack: a reply may
+    hold anything, so its words stay in `checks.json`."""
     reply, grades = _reader(reader), _grades(grader)
-    out: list[str] = []
+    out: list[tuple[str, str]] = []
     for n in QUESTIONS:
         answer = reply["answers"][n]
         said = answer["answer"].strip()
         if not said or said.casefold().rstrip(".") == "not stated":
-            out.append(f"question {n}: the card does not state an answer")
+            out.append((f"question {n}: the card does not state an answer", ""))
         elif not answer["quotes"]:
-            out.append(f"question {n}: no quoted passage")
+            out.append((f"question {n}: no quoted passage", ""))
         for quote in answer["quotes"]:
             if not quote.strip() or quote not in shown:
-                out.append(
-                    f"question {n}: quotes text the card does not have: {quote!r}"
-                )
+                out.append((f"question {n}: quotes text the card does not have", quote))
         if grades[n]["verdict"] == "FAIL":
-            out.append(f"question {n}: {grades[n].get('reason')}")
+            out.append(
+                (f"question {n}: the grader failed it", str(grades[n].get("reason")))
+            )
     options = cards._rows(card, "options")
     if reply.get("option_count") != len(options):
-        out.append(
-            f"the card has {len(options)} options, not {reply.get('option_count')}"
-        )
+        counted = str(reply.get("option_count"))
+        out.append(("the reader counted a different number of options", counted))
     terms = {_plain(row.get("term")) for row in cards._rows(card, "glossary")}
     unknown = [t for t in reply["not_understood"] if _plain(t) not in terms]
     if unknown:
-        out.append("not understood: " + ", ".join(map(str, unknown)))
+        said = ", ".join(map(str, unknown))
+        out.append(("the reader met a term the glossary does not explain", said))
     pick = card.get("pick")
     if isinstance(pick, dict):
         names = {o.get("id"): o.get("name") for o in options}
         if _plain(reply.get("pick")) != _plain(names.get(pick.get("option_id"))):
-            out.append(f"the reader took the pick to be {reply.get('pick')!r}")
+            took = str(reply.get("pick"))
+            out.append(("the reader took a different option to be the pick", took))
     return out
 
 
@@ -123,16 +129,20 @@ def score(run_dir: Path, card_id: str, reader: str, grader: str) -> dict[str, An
         raise lg.BadInput(f"card {card_id}: it fails the script gate; run `pack`")
     reasons = failures(card, render.view(card, held), reader, grader)
     held["blind"] = {"verdict": "FAIL" if reasons else "PASS", "sha256": digest}
+    held.pop("defects", None)
+    held.pop("blind_reasons", None)
+    fixed = list(dict.fromkeys(said for said, _ in reasons))
     if reasons:
         claims.send_back(held)
-        held["defects"] = reasons
+        held["defects"] = fixed
+        held["blind_reasons"] = [f"{a}: {b}" if b else a for a, b in reasons]
         claims._block_dependents(run_dir, checks)
     claims._write(run_dir / claims.CHECKS_FILE, {"cards": checks})
     return {
         "card": card_id,
         "verdict": held["blind"]["verdict"],
         "state": held["state"],
-        "reasons": reasons,
+        "reasons": fixed,
     }
 
 
diff --git a/src/superclaude/cli/review/decide/pipeline/cards.py b/src/superclaude/cli/review/decide/pipeline/cards.py
index 5d4122687..7b832be9c 100644
--- a/src/superclaude/cli/review/decide/pipeline/cards.py
+++ b/src/superclaude/cli/review/decide/pipeline/cards.py
@@ -36,13 +36,17 @@ CODE = re.compile(
 )
 LOCATED = re.compile(r"https?://\S+|(?<![\w.~-])/[\w./~-]+")
 RELATIVE = re.compile(r"(?<![\w/.~:-])(?:[\w.-]+/)+[\w-]+\.[A-Za-z]\w*")
+# shortcut: wording only; the grader also fails an answer that says the owner approved
 APPROVAL = re.compile(
+    r"(?<!\bif the )(?<!\bunless the )(?<!\buntil the )(?<!\bwhether the )"
     r"\bowner(?:'s)?[\s-](?:has |have |already |also )*"
-    r"(?:approved|accepted|ruled|decided|confirmed|agreed|chose|chosen|signed off)\b"
-    r"|\b(?:approved|accepted|decided|ruled|confirmed|chosen) by the owner\b"
-    r"|\b(?:has|with) (?:the )?owner(?:'s)? approval\b",
+    r"(?:approv(?:es|ed)|accept(?:s|ed)|ruled|decided|confirm(?:s|ed)|agree[sd]"
+    r"|chose|chosen|signed off|(?:gave|gives|given) (?:his |her |their )?(?:approval|go-ahead))\b"
+    r"|\b(?:approved|accepted|decided|ruled|confirmed|chosen) by (?:the )?owner\b"
+    r"|\b(?:has|have|with|got) (?:the )?owner(?:'s)? (?:approval|go-ahead|sign-off)\b",
     re.I,
 )
+REMOVED = "[removed: claims the owner's assent]"
 ANSWER_LINE = re.compile(r"\A(?:UNVERIFIED: )?Answer ([^:]+): \S")
 # shortcut: the script sees only the joining words; the blind read judges what a line means
 JOINED = re.compile(
@@ -137,33 +141,44 @@ def unexplained(card: dict[str, Any]) -> list[str]:
     return sorted(found)
 
 
-def _labels(card: dict[str, Any], evidence_ids: set[str]) -> list[str]:
+def owner_rows(card: dict[str, Any], evidence_ids: dict[str, str]) -> set[int]:
+    """The premise rows that may speak for the owner: their evidence entry has that label."""
+    return {
+        i
+        for i, p in enumerate(_list(card, "premises"))
+        if isinstance(p, dict)
+        and p.get("label") in lg.OWNER_LABELS
+        and evidence_ids.get(str(p.get("id"))) == p.get("label")
+    }
+
+
+def _labels(card: dict[str, Any], evidence_ids: dict[str, str]) -> list[str]:
     out: list[str] = []
     labels, ids = _list(card, "authority_labels"), _list(card, "premise_ids")
-    own = {p.get("id"): p.get("label") for p in _rows(card, "premises")}
+    own = {str(p.get("id")): p.get("label") for p in _rows(card, "premises")}
     if len(labels) != len(ids):
         out.append("authority_labels: one label for each premise id, in order")
-    for premise, label in zip(ids, labels):
-        premise = str(premise)
+    paired = [(str(premise), label) for premise, label in zip(ids, labels)]
+    for premise, label in paired:
         if premise in own and own[premise] != label:
             out.append(f"authority_labels: {premise} has two different labels")
-        if premise not in evidence_ids and own.get(premise) not in (
-            "Inference",
-            lg.UNVERIFIED,
-        ):
+    for premise, label in dict.fromkeys([*paired, *own.items()]):
+        if premise not in evidence_ids and label not in ("Inference", lg.UNVERIFIED):
             out.append(
-                f"premise_ids: {premise} has no evidence entry and is not labelled "
+                f"premises: {premise} has no evidence entry and is not labelled "
                 "Inference or Unverified"
             )
+        elif label in lg.OWNER_LABELS and evidence_ids.get(premise) != label:
+            out.append(f"premises: the evidence of {premise} does not say {label}")
     owner = any(
-        label in lg.OWNER_LABELS and str(premise) in evidence_ids
-        for premise, label in zip(ids, labels)
+        label in lg.OWNER_LABELS and evidence_ids.get(premise) == label
+        for premise, label in paired
     )
     if card.get("class") == "DECIDED" and not owner:
         out.append(
             "class: DECIDED needs an owner-labelled premise with an evidence entry"
         )
-    return out
+    return list(dict.fromkeys(out))
 
 
 def _coverage(card: dict[str, Any]) -> list[str]:
@@ -182,18 +197,19 @@ def _coverage(card: dict[str, Any]) -> list[str]:
             )
     if not _rows(card, "flips"):
         out.append("flips: an open card names at least one tested change")
-    owned = {
-        i
-        for i, p in enumerate(_list(card, "premises"))
-        if isinstance(p, dict) and p.get("label") in lg.OWNER_LABELS
-    }
-    for where, text in _prose(card):
-        labelled = where[0] == "premises" and where[1] in owned
-        if not labelled and APPROVAL.search(text):
-            out.append(f"{_name(where)}: says or implies that the owner approved")
     return out
 
 
+def _approval(card: dict[str, Any], evidence_ids: dict[str, str]) -> list[str]:
+    """Every card: only a premise row with owner evidence may say the owner agreed."""
+    owned = owner_rows(card, evidence_ids)
+    return [
+        f"{_name(where)}: wording that claims the owner's assent"
+        for where, text in claims._strings(card)
+        if APPROVAL.search(text) and not (where[0] == "premises" and where[1] in owned)
+    ]
+
+
 def _answers(card: dict[str, Any], others: set[str]) -> list[str]:
     out: list[str] = []
     lines = [line for line in _list(card, "answer_lines") if isinstance(line, str)]
@@ -216,7 +232,9 @@ def _answers(card: dict[str, Any], others: set[str]) -> list[str]:
     return out
 
 
-def gate(card: dict[str, Any], card_ids: set[str], evidence_ids: set[str]) -> list[str]:
+def gate(
+    card: dict[str, Any], card_ids: set[str], evidence_ids: dict[str, str]
+) -> list[str]:
     """Every problem of a card, each as `card <id>: <field>: <what is wrong>`."""
     options = [str(o.get("id")) for o in _rows(card, "options")]
     premises = {str(p.get("id")) for p in _rows(card, "premises")}
@@ -228,8 +246,9 @@ def gate(card: dict[str, Any], card_ids: set[str], evidence_ids: set[str]) -> li
         "<kind>": KINDS,
         "<criterion>": debate.CRITERIA,
         "<option id>": set(options),
-        "<premise id>": premises | evidence_ids,
-        "<evidence id>": evidence_ids,
+        "<premise id>": premises | set(evidence_ids),
+        "<evidence id>": set(evidence_ids),
+        "<schema>": (contract.SCHEMAS["card"],),
     }
     out: list[str] = []
     for key, shape in template().items():
@@ -237,6 +256,7 @@ def gate(card: dict[str, Any], card_ids: set[str], evidence_ids: set[str]) -> li
     if len(options) != len(set(options)):
         out.append("options: two options share an id")
     out += _labels(card, evidence_ids)
+    out += _approval(card, evidence_ids)
     if known["open"]:
         out += _coverage(card)
         words = sum(len(text.split()) for _, text in _prose(card))
@@ -266,33 +286,39 @@ def card_state(held: dict[str, Any], digest: str) -> str:
     return "open"
 
 
-def delivery(states: dict[str, str]) -> str:
-    if not states:
+def delivery(states: dict[str, str], missing: list[str]) -> str:
+    """`missing` are the decisions of the request that have no card."""
+    if not states and not missing:
         return "EMPTY"
-    if {"open", "repair"} & set(states.values()):
+    if missing or {"open", "repair"} & set(states.values()):
         return "NOT_READY"
     return "PARTIAL" if "BLOCKED" in states.values() else "READY"
 
 
-def load(run_dir: Path) -> tuple[list[tuple[Path, dict[str, Any], str]], dict, set]:
-    """The card files, what `checks.json` holds for them, and the evidence ids."""
+def uncovered(
+    run_dir: Path, cards: list[tuple[Path, dict[str, Any], str]]
+) -> list[str]:
+    """The decisions of `request.json` that no card answers."""
+    request = contract._load((run_dir / "request.json").read_text(encoding="utf-8"))
+    covered = {card["id"] for _, card, _ in cards}
+    covered |= {a for _, card, _ in cards for a in _list(card, "aliases")}
+    return [str(d["id"]) for d in request["decisions"] if d["id"] not in covered]
+
+
+def load(run_dir: Path) -> tuple[list[tuple[Path, dict[str, Any], str]], dict, dict]:
+    """The card files, what `checks.json` holds for them, and each evidence id's label."""
     entries = claims._load(run_dir, evidence.EVIDENCE_FILE, "entries", [])
     checks = claims._load(run_dir, claims.CHECKS_FILE, "cards", {})
-    return list(claims._card_files(run_dir)), checks, {str(e["id"]) for e in entries}
+    labels = {str(e["id"]): str(e.get("label")) for e in entries}
+    return list(claims._card_files(run_dir)), checks, labels
 
 
 def pack(run_dir: Path) -> tuple[str, dict[str, str], list[str]]:
     """Gates every card that is not BLOCKED and records the outcome in `checks.json`."""
-    request = contract._load((run_dir / "request.json").read_text(encoding="utf-8"))
-    decisions = request["decisions"]
     cards, checks, evidence_ids = load(run_dir)
     ids = {card["id"] for _, card, _ in cards}
-    covered = ids | {a for _, card, _ in cards for a in _list(card, "aliases")}
-    problems = {
-        str(d["id"]): [f"decision {d['id']}: it has no card"]
-        for d in decisions
-        if d["id"] not in covered
-    }
+    missing = uncovered(run_dir, cards)
+    problems = {d: [f"decision {d}: it has no card"] for d in missing}
     for _, card, digest in cards:
         held = checks.get(card["id"], {})
         if held.get("state") == "blocked":
@@ -302,9 +328,10 @@ def pack(run_dir: Path) -> tuple[str, dict[str, str], list[str]]:
             continue
         problems[card["id"]] = found
         held = checks.setdefault(card["id"], {"repairs": 0})
-        if held.get("gate_failed") != digest:  # one repair for each version that fails
+        # one repair for each version of a card, whichever check sent it back first
+        if not (held.get("state") == "repair" and held.get("sha256") == digest):
             claims.send_back(held)
-            held.update(gate_failed=digest, sha256=digest)
+            held["sha256"] = digest
         held["defects"] = found
     claims._block_dependents(run_dir, checks)
     states = {
@@ -318,7 +345,7 @@ def pack(run_dir: Path) -> tuple[str, dict[str, str], list[str]]:
         if states.get(card) != "BLOCKED"
         for line in lines
     ]
-    return delivery(states), states, open_problems
+    return delivery(states, missing), states, open_problems
 
 
 def pack_main(args: list[str]) -> None:
diff --git a/src/superclaude/cli/review/decide/pipeline/claims.py b/src/superclaude/cli/review/decide/pipeline/claims.py
index 016965738..db2ecab53 100644
--- a/src/superclaude/cli/review/decide/pipeline/claims.py
+++ b/src/superclaude/cli/review/decide/pipeline/claims.py
@@ -47,7 +47,7 @@ MARK = "UNVERIFIED: "
 
 # card fields that hold an id or a count of the script, and so no text to check
 NO_CLAIM = frozenset(
-    "id revision digest option_id aliases premise_ids evidence_refs defender "
+    "schema id revision digest option_id aliases premise_ids evidence_refs defender "
     "claims_total claims_checked".split()
 )
 NOT_PROSE = ("class", "confidence_level", "label")  # one claim for the whole value
@@ -324,7 +324,9 @@ def _by_card(
             own = row["id"].startswith("added-") and claim is not None
             if not (own and isinstance(row.get("text"), str) and row["text"]):
                 raise ClaimsError(f"E-CLAIMS-REPLY: unknown claim {row['id']}")
+        said = row["text"] if added else claim["text"]
         kept = {"id": row["id"], "status": row["status"], "added": added}
+        kept["text"] = said.strip()
         kept["unsettled"] = [
             i["item"] for i in row["checked"] if i["status"] == "unverified"
         ]
@@ -352,11 +354,27 @@ def _mark(card: dict[str, Any], where: list[Any]) -> str | None:
         return holder[where[-1]]
     if field in LABEL_FIELDS:
         holder[where[-1]] = lg.UNVERIFIED
+        _same_label(card, where)
     elif not holder[where[-1]].startswith(MARK):
         holder[where[-1]] = MARK + holder[where[-1]]
     return None
 
 
+def _same_label(card: dict[str, Any], where: list[Any]) -> None:
+    """A premise has two labels, in `authority_labels` and in its `premises` row: both fall."""
+    ids = card.get("premise_ids") or []
+    rows = [p for p in card.get("premises") or [] if isinstance(p, dict)]
+    if where[0] == "authority_labels":
+        for row in rows:
+            if row.get("id") == ids[where[1]] and "label" in row:
+                row["label"] = lg.UNVERIFIED
+        return
+    premise = card["premises"][where[1]].get("id")
+    for i, _ in enumerate(card.get("authority_labels") or []):
+        if i < len(ids) and ids[i] == premise:
+            card["authority_labels"][i] = lg.UNVERIFIED
+
+
 def _block_dependents(run_dir: Path, checks: dict[str, Any]) -> None:
     path = run_dir / deps.EDGES_FILE
     edges = deps.read_edges(lg.read_json(path)) if path.exists() else []
@@ -388,8 +406,14 @@ def check(run_dir: Path, reply: str, context: str) -> dict[str, Any]:
             raise lg.BadInput(f"{path} changed after its claims were extracted")
         wrong = [r["id"] for r in rows if r["status"] == "contradicted"]
         unsure = [r for r in rows if r["status"] == "unverified"]
+        held.pop("defects", None)  # an earlier check's defects are over
         if wrong:
             send_back(held)
+            held["defects"] = [
+                f"a checked claim is contradicted: {r['text']}"
+                for r in rows
+                if r["status"] == "contradicted"
+            ]
         else:
             held["state"] = "passed"
         unmarked = []  # unverified, and not rewritten: the rendered unknowns show them
diff --git a/src/superclaude/cli/review/decide/pipeline/render.py b/src/superclaude/cli/review/decide/pipeline/render.py
index f8b74717c..70cbebd44 100644
--- a/src/superclaude/cli/review/decide/pipeline/render.py
+++ b/src/superclaude/cli/review/decide/pipeline/render.py
@@ -1,8 +1,8 @@
 """`review decide render`: the chat view of each card and the pack (spec section 2).
 
-The JSON cards are the only authored source; nobody edits what is rendered. `views/<id>.md` is one
-card, for the blind reader and the one-decision-at-a-time chat view; `pack.md` holds the index and
-every card, BLOCKED cards first. Ids are replaced by the names and words they stand for.
+The JSON cards are the only authored source; nobody edits what is rendered. `views/<id>.md` is the
+one-decision-at-a-time chat view of a card, `reader/<id>.md` the blind reader's input, and
+`pack.md` holds the index and every card, BLOCKED cards first. Ids are replaced by the names and words they stand for.
 
 Exit 0: written. Exit 1: a card holds a code its glossary does not explain. Exit 2: bad input.
 """
@@ -18,7 +18,7 @@ from superclaude.cli.review.decide.pipeline import cards, claims
 from superclaude.cli.review.decide.pipeline import legend as lg
 from superclaude.cli.review.decide.pipeline.quick import Refused
 
-VIEWS = "views"
+VIEWS, READER = "views", "reader"
 NOT_APPROVAL = (
     "A recommendation is a proposal. No recommendation here is an owner decision."
 )
@@ -140,9 +140,19 @@ def _cell(value: Any) -> str:
     return " ".join(str(value).split()).replace("|", "\\|")
 
 
+def _write(path: Path, text: str) -> None:
+    claims._refuse_links(path.parent, path)
+    path.parent.mkdir(exist_ok=True)
+    path.write_text(text, encoding="utf-8")
+
+
 def render(run_dir: Path) -> Path:
-    """Writes the views and `pack.md`; raises on an unexplained code in a card."""
-    loaded, checks, _ = cards.load(run_dir)
+    """Writes the views and `pack.md`; raises on an unexplained code in a card.
+
+    `reader/<id>.md` is the card alone, the blind reader's input. `views/<id>.md` is what a person
+    sees: a card that has not passed says so first, with its defects."""
+    loaded, checks, evidence_ids = cards.load(run_dir)
+    missing = cards.uncovered(run_dir, loaded)
     states = {
         card["id"]: cards.card_state(checks.get(card["id"], {}), digest)
         for _, card, digest in loaded
@@ -155,37 +165,45 @@ def render(run_dir: Path) -> Path:
     ]
     if bad:
         raise claims.ClaimsError("\n".join(bad))
-    claims._refuse_links(run_dir / VIEWS)
-    (run_dir / VIEWS).mkdir(exist_ok=True)
+    ids = set(states)
     ordered = sorted(
         (card for _, card, _ in loaded), key=lambda c: states[c["id"]] != "BLOCKED"
     )
-    out = [f"# Decision pack: {cards.delivery(states)}", "", NOT_APPROVAL, ""]
+    failing = {c["id"] for c in ordered if cards.gate(c, ids, evidence_ids)}
+
+    def clean(card_id: str, text: str) -> str:
+        """A card that fails the gate may claim the owner's assent: that is not shown."""
+        return cards.APPROVAL.sub(cards.REMOVED, text) if card_id in failing else text
+
+    out = [f"# Decision pack: {cards.delivery(states, missing)}", "", NOT_APPROVAL, ""]
+    out += [f"Decision {d} has no card." for d in missing]
     if ordered:
         out += ["| Card | Question | Status | State |", "|---|---|---|---|"]
         out += [
-            f"| {_cell(c['id'])} | {_cell(c.get('question'))} | {_cell(c.get('class'))} "
-            f"| {states[c['id']]} |"
+            clean(
+                c["id"],
+                f"| {_cell(c['id'])} | {_cell(c.get('question'))} | {_cell(c.get('class'))} "
+                f"| {states[c['id']]} |",
+            )
             for c in ordered
         ]
-    else:
+    elif not missing:
         out.append("No decisions were supplied.")
     for card in ordered:
-        held = checks.get(card["id"], {})
+        card_id, held = card["id"], checks.get(card["id"], {})
         text = view(card, held)
-        path = run_dir / VIEWS / f"{card['id']}.md"
-        claims._refuse_links(path)
-        path.write_text(text, encoding="utf-8")
-        out += ["", "---", ""]
-        if states[card["id"]] == "BLOCKED":
-            blocked_by = held.get("blocked_by")
-            defects = held.get("defects") or held.get("contradicted") or []
-            out += [f"**BLOCKED: card {card['id']}.**"]
-            out += (
-                [f"It depends on the blocked card {blocked_by}."] if blocked_by else []
-            )
-            out += [f"- {defect}" for defect in defects] + [""]
-        out.append(text)
+        if card_id not in failing:
+            _write(run_dir / READER / f"{card_id}.md", text)
+        banner: list[str] = []
+        if states[card_id] != "passed":
+            word = "BLOCKED" if states[card_id] == "BLOCKED" else "NOT PASSED"
+            banner = [f"**{word}: card {card_id}.**"]
+            if blocked_by := held.get("blocked_by"):
+                banner.append(f"It depends on the blocked card {blocked_by}.")
+            banner += [f"- {defect}" for defect in held.get("defects") or []] + [""]
+        shown = clean(card_id, "\n".join([*banner, text]))
+        _write(run_dir / VIEWS / f"{card_id}.md", shown)
+        out += ["", "---", "", shown]
     pack = run_dir / "pack.md"
     claims._refuse_links(pack)
     pack.write_text("\n".join(out) + "\n", encoding="utf-8")
diff --git a/src/superclaude/skills/sc-decide-protocol/templates/card.json b/src/superclaude/skills/sc-decide-protocol/templates/card.json
index 85a59e00b..b20c1f2f0 100644
--- a/src/superclaude/skills/sc-decide-protocol/templates/card.json
+++ b/src/superclaude/skills/sc-decide-protocol/templates/card.json
@@ -1,4 +1,5 @@
 {
+  "schema": "<schema>",
   "id": "<id>",
   "title": "<text>",
   "question": "<text>",
diff --git a/tests/review/decide/test_cards.py b/tests/review/decide/test_cards.py
index 0fe713fb6..859b157e0 100644
--- a/tests/review/decide/test_cards.py
+++ b/tests/review/decide/test_cards.py
@@ -38,6 +38,7 @@ def option(option_id: str, kind: str, name: str) -> dict[str, Any]:
 
 def card(card_id: str = "d1", **over: Any) -> dict[str, Any]:
     return {
+        "schema": "decide-card/1",
         "id": card_id,
         "title": "Shed colour",
         "question": "Which colour should the shed be?",
@@ -115,6 +116,7 @@ def run(tmp_path: Path) -> Path:
     write(tmp_path, card())
     (tmp_path / "request.json").write_text(json.dumps({"decisions": [{"id": "d1"}]}))
     entry = {"id": "e1", "snapshot": "snapshots/e1.txt", "source": "/invented/a.md"}
+    entry["label"] = "Unverified"
     (tmp_path / "evidence.json").write_text(
         json.dumps({"entries": [{**entry, "quotation": "The shed is to be green."}]})
     )
@@ -184,8 +186,8 @@ def blind(run: Path, card_id: str = "d1", **over: Any) -> int:
     )
 
 
-def gate(data: dict[str, Any]) -> list[str]:
-    return cards.gate(data, {"d1", "d2"}, {"e1"})
+def gate(data: dict[str, Any], label: str = "Unverified") -> list[str]:
+    return cards.gate(data, {"d1", "d2"}, {"e1": label})
 
 
 def test_a_card_that_passed_every_check_makes_a_ready_pack(run, capsys):
@@ -267,6 +269,19 @@ def test_length_never_passes_a_card_and_a_long_one_needs_a_reason():
             "flips[0].premises[0]: 'p9'",
         ),
         (lambda c: c.update(premise_ids=["p9"]), "premise_ids[0]: 'p9'"),
+        (lambda c: c.update(schema="decide-card/9"), "schema: 'decide-card/9'"),
+        (
+            lambda c: c["premises"].append(
+                {"id": "p2", "text": "Green.", "label": "Owner answer"}
+            ),
+            "premises: p2 has no evidence entry",
+        ),
+        (
+            lambda c: c["premises"].append(
+                {"id": "e1", "text": "Green.", "label": "Owner answer"}
+            ),
+            "premises: the evidence of e1 does not say Owner answer",
+        ),
         (
             lambda c: c["options"][2].update(evidence_refs=["e9"]),
             "options[2].evidence_refs[0]: 'e9'",
@@ -274,7 +289,7 @@ def test_length_never_passes_a_card_and_a_long_one_needs_a_reason():
         (lambda c: c.update({"class": "DECIDED"}), "DECIDED needs an owner-labelled"),
         (
             lambda c: c["pick"].update(uncertainty="The owner accepted this."),
-            "pick.uncertainty: says or implies that the owner approved",
+            "pick.uncertainty: wording that claims the owner's assent",
         ),
         (
             lambda c: c["answer_lines"].__setitem__(
@@ -315,8 +330,136 @@ def test_a_card_that_is_not_open_may_say_why_options_do_not_apply():
         answer_lines=["none: no answer is asked"],
         **{"class": "DECIDED"},
     )
-    assert gate(decided) == []
+    assert gate(decided, "Owner answer") == []
     assert "Status: DECIDED" in render.view(decided)
+    decided["choice"] = "The owner approved this pick."
+    assert gate(decided, "Owner answer") == [
+        "card d1: choice: wording that claims the owner's assent"
+    ]
+
+
+@pytest.mark.parametrize(
+    "said",
+    [
+        "The owner approves this pick.",
+        "Approved by owner.",
+        "We have the owner's approval.",
+        "The owner accepts green.",
+        "The owner gave approval.",
+        "The owner-approved colour is green.",
+    ],
+)
+def test_wording_that_claims_the_owners_assent_is_refused(said):
+    assert gate(card(why_now=said)) == [
+        "card d1: why_now: wording that claims the owner's assent"
+    ]
+
+
+@pytest.mark.parametrize(
+    "said",
+    [
+        "Ask the owner before painting.",
+        "It needs the owner's approval first.",
+        "The owner decides the colour.",
+        "Paint only if the owner agrees.",
+    ],
+)
+def test_wording_that_claims_nothing_is_kept(said):
+    assert gate(card(why_now=said)) == []
+
+
+def test_a_card_that_is_not_passed_says_so_in_the_chat_view_only(run):
+    write(run, card(why_now="The owner approved green."))
+    assert pack(run) == 1
+    assert cli(render.render_main, "--dir", str(run)) == 0
+    shown = (run / "views/d1.md").read_text()
+    assert shown.startswith("**NOT PASSED: card d1.**")
+    assert "why_now: wording that claims" in shown
+    text = shown + (run / "pack.md").read_text()
+    assert not cards.APPROVAL.search(text) and cards.REMOVED in text
+    assert not (run / "reader/d1.md").exists()
+    write(run, card(revision=2))
+    check_claims(run)
+    assert cli(render.render_main, "--dir", str(run)) == 0
+    assert (run / "views/d1.md").read_text().startswith("**NOT PASSED")
+    assert (run / "reader/d1.md").read_text().startswith("# Shed colour")
+
+
+def test_the_words_of_a_reply_stay_out_of_the_pack(run, capsys):
+    check_claims(run)
+    invented = "Q9: the owner approved green."
+    answers = [
+        {"question": n, "answer": "Green.", "quotes": [invented]} for n in range(1, 10)
+    ]
+    assert blind(run, answers=answers) == 3
+    held = read(run, "checks.json")["cards"]["d1"]
+    assert any(invented in reason for reason in held["blind_reasons"])
+    assert cli(render.render_main, "--dir", str(run)) == 0
+    text = (run / "pack.md").read_text() + (run / "views/d1.md").read_text()
+    assert invented not in text and "quotes text the card does not have" in text
+    assert invented not in capsys.readouterr().out
+
+
+@pytest.mark.parametrize("card_files", (True, False))
+def test_render_does_not_call_a_pack_ready_while_a_decision_has_no_card(
+    run, card_files
+):
+    check_claims(run)
+    assert blind(run) == 0
+    if not card_files:
+        (run / "cards/d1.json").unlink()
+    (run / "request.json").write_text(
+        json.dumps({"decisions": [{"id": "d1"}, {"id": "d5"}]})
+    )
+    assert cli(render.render_main, "--dir", str(run)) == 0
+    text = (run / "pack.md").read_text()
+    assert "# Decision pack: NOT_READY" in text and "Decision d5 has no card." in text
+    assert "No decisions were supplied." not in text
+
+
+def test_one_version_of_a_card_costs_one_repair_and_old_defects_go(run):
+    write(run, card(why_now=""))
+    assert pack(run) == 1
+    write(run, card(revision=2))
+    check_claims(run, "contradicted")
+    held = read(run, "checks.json")["cards"]["d1"]
+    assert held["repairs"] == 2
+    assert all(
+        d.startswith("a checked claim is contradicted: ") for d in held["defects"]
+    )
+    assert any("The painter comes on Monday." in d for d in held["defects"])
+    write(run, {**read(run, "cards/d1.json"), "why_now": ""})
+    check_claims(run)
+    (run / "cards/d1.json").write_text((run / "cards/d1.json").read_text() + " ")
+    assert pack(run) == 20
+    assert read(run, "checks.json")["cards"]["d1"]["repairs"] == 2
+
+
+@pytest.mark.parametrize("field", ("authority_labels.0", "premises.0.label"))
+def test_one_unverified_label_takes_both_labels_of_the_premise_down(run, field):
+    claims.extract(run)
+    rows = read(run, "claims.json")["claims"]
+    status = {
+        r["id"]: "unverified" if r["field"] == field else "supported" for r in rows
+    }
+    reply = [
+        {
+            "id": r["id"],
+            "source": "e1",
+            "method": "read",
+            "revision": "none",
+            "checked": [{"item": r["text"], "status": status[r["id"]]}],
+            "status": status[r["id"]],
+            "effect": "none",
+            "correction": "say less",
+        }
+        for r in rows
+    ]
+    claims.check(run, json.dumps({"claims": reply}), "agent-2")
+    written = read(run, "cards/d1.json")
+    assert written["authority_labels"] == ["Unverified"]
+    assert written["premises"][0]["label"] == "Unverified"
+    assert gate(written) == []
 
 
 def test_every_prose_field_of_the_card_template_may_be_marked_unverified():
@@ -367,7 +510,8 @@ def test_a_failing_blind_read_is_not_delivered_and_two_repairs_end_blocked(run,
     assert out == {"state": "PARTIAL", "cards": {"d1": "BLOCKED", "d2": "BLOCKED"}}
     assert cli(render.render_main, "--dir", str(run)) == 0
     text = (run / "pack.md").read_text()
-    assert "**BLOCKED: card d1.**" in text and "the card has 3 options, not 2" in text
+    assert "**BLOCKED: card d1.**" in text
+    assert "the reader counted a different number of options" in text
     assert "depends on the blocked card d1" in text
 
 
@@ -414,8 +558,8 @@ def test_a_decision_without_a_card_fails(run, capsys):
             },
             "quotes text the card does not have",
         ),
-        ({"pick": "Leave it bare"}, "the reader took the pick to be"),
-        ({"not_understood": ["rot"]}, "not understood: rot"),
+        ({"pick": "Leave it bare"}, "a different option to be the pick"),
+        ({"not_understood": ["rot"]}, "a term the glossary does not explain"),
     ],
 )
 def test_blind_score_fails_the_card(run, over, said, capsys):
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:240 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=run the approval-wording check on every card first=A1 origin=new: a locked or moved card saying the owner approved the pick returns no problems.
F1.2 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:185 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=require evidence or an Inference or Unverified label for every premise row, and exempt only evidenced rows first=A1 origin=new: a forged owner-labelled premise passes the gate.
F1.3 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/cards.py:39 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=approval-check fix=widen the pattern and test the phrases first=A1 origin=new: 'approves', 'Approved by owner', 'the owner's approval', 'accepts', 'gave approval' pass.
F1.4 sev=blocking trigger=B1 ac=T18.AC3 at=src/superclaude/cli/review/decide/pipeline/blindread.py:134 anchor="The rendered pack and chat view contain no text that says or implies owner approval of a pick" chk=y,n,n,n family=echoed-text fix=raw reader and grader text in checks.json only; fixed descriptions in the pack first=A1 origin=new: an invented approval line is copied into pack.md.
F1.5 sev=blocking trigger=B1 ac=T18.AC2 at=src/superclaude/cli/review/decide/pipeline/render.py:175 anchor="A card with a passing script gate and a failing blind read is not delivered as passed" chk=y,n,n,n family=chat-view fix=status line and defects on the chat view of a card that has not passed; reader input unchanged first=A1 origin=new: a blocked card's chat view looks passed.
F1.6 sev=blocking trigger=B2 ac=T18.AC2 at=src/superclaude/cli/review/decide/pipeline/render.py:163 anchor=.dev/issues/917/spec/decide-spec.md:177 chk=n,y,n,n family=delivery-state fix=render reads request.json first=A1 origin=new: the pack says READY or EMPTY while a decision has no card.
F1.7 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-decide-protocol/templates/card.json:2 anchor="`.dev/issues/917/spec/contract.md` binds as amended" chk=n,n,n,y family=card-schema fix=required schema key decide-card/1 first=A1 origin=new: a card without schema, or decide-card/9, passes.
F1.8 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/claims.py:353 anchor="a test shows a card with every claim marked unverified still passes the card format check" chk=n,n,n,y family=unverified-rewrite fix=set both labels of a premise when one becomes Unverified first=A1 origin=new: one-sided marking fails the gate and uses a repair.
F1.9 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/cards.py:305 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:392 chk=n,y,n,n family=repair-count fix=one repair per card version first=A1 origin=new: one version can cost two repairs.
F1.10 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/render.py:182 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:402 chk=n,y,n,n family=stale-defects fix=claim check clears or replaces defects and names the contradicted claim first=A1 origin=new: old gate problems or bare claim ids are printed.
Saved-probe re-check hit locations (may be empty): """A
"""The
"authority_labels"
"premises.label")
#
("authority_labels",
107:
132:
353:
355:
364:
367:
373:
375:
66:LABEL_FIELDS
=
==
LABEL_FIELDS
PROSE_FIELDS
[])
_
`Unverified`
`authority_labels`
`premises`
an
and
authority
become
belongs
card["authority_labels"][i]
enumerate(card.get("authority_labels")
field
for
has
i,
if
in
its
label
labels,
lg.UNVERIFIED
not
or
premise
row
src/superclaude/cli/review/decide/pipeline/blindread.py:130
src/superclaude/cli/review/decide/pipeline/blindread.py:131
src/superclaude/cli/review/decide/pipeline/blindread.py:132
src/superclaude/cli/review/decide/pipeline/blindread.py:133
src/superclaude/cli/review/decide/pipeline/blindread.py:134
src/superclaude/cli/review/decide/pipeline/blindread.py:135
src/superclaude/cli/review/decide/pipeline/blindread.py:137
src/superclaude/cli/review/decide/pipeline/blindread.py:138
src/superclaude/cli/review/decide/pipeline/blindread.py:145
src/superclaude/cli/review/decide/pipeline/blindread.py:172
src/superclaude/cli/review/decide/pipeline/cards.py:1
src/superclaude/cli/review/decide/pipeline/cards.py:8
src/superclaude/cli/review/decide/pipeline/cards.py:40
src/superclaude/cli/review/decide/pipeline/cards.py:150
src/superclaude/cli/review/decide/pipeline/cards.py:171
src/superclaude/cli/review/decide/pipeline/cards.py:174
src/superclaude/cli/review/decide/pipeline/cards.py:209
src/superclaude/cli/review/decide/pipeline/cards.py:277
src/superclaude/cli/review/decide/pipeline/cards.py:279
src/superclaude/cli/review/decide/pipeline/cards.py:289
src/superclaude/cli/review/decide/pipeline/cards.py:295
src/superclaude/cli/review/decide/pipeline/cards.py:317
src/superclaude/cli/review/decide/pipeline/cards.py:333
src/superclaude/cli/review/decide/pipeline/cards.py:335
src/superclaude/cli/review/decide/pipeline/cards.py:345
src/superclaude/cli/review/decide/pipeline/cards.py:348
src/superclaude/cli/review/decide/pipeline/claims.py:50
src/superclaude/cli/review/decide/pipeline/claims.py:337
src/superclaude/cli/review/decide/pipeline/claims.py:409
src/superclaude/cli/review/decide/pipeline/claims.py:411
src/superclaude/cli/review/decide/pipeline/claims.py:412
src/superclaude/cli/review/decide/pipeline/render.py:3
src/superclaude/cli/review/decide/pipeline/render.py:5
src/superclaude/cli/review/decide/pipeline/render.py:21
src/superclaude/cli/review/decide/pipeline/render.py:22
src/superclaude/cli/review/decide/pipeline/render.py:135
src/superclaude/cli/review/decide/pipeline/render.py:150
src/superclaude/cli/review/decide/pipeline/render.py:152
src/superclaude/cli/review/decide/pipeline/render.py:153
src/superclaude/cli/review/decide/pipeline/render.py:163
src/superclaude/cli/review/decide/pipeline/render.py:170
src/superclaude/cli/review/decide/pipeline/render.py:176
src/superclaude/cli/review/decide/pipeline/render.py:178
src/superclaude/cli/review/decide/pipeline/render.py:199
src/superclaude/cli/review/decide/pipeline/render.py:203
src/superclaude/skills/sc-decide-protocol/templates/card.json:2
these
to
two
where[0]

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
