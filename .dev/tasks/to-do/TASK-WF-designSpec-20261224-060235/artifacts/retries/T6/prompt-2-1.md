22c2d0ee173b1251af08fe3ef929770a4be119ed
Review one task for spec compliance.

Task brief: 
## Task 6: Write down the file formats and make the judge text match the card check

Depends on: Task 5

In `src/superclaude/skills/sc-decide-protocol/refs/stages.md` give the shape of `evidence.json` and `legend-map.json`, one example of each and one of the sensitivity result, say that the session saves the judge reply as `cards/<id>.json`, and name `claims extract`, `claims brief` and `claims check`. In `refs/roles/judge.md` give the three option kinds, that an open card needs a "do nothing" option and an "ask the owner" option, where `none: <reason>` is allowed, and every barred word of `WORDS` in `pipeline/cards.py` (from line 44). All card-writing rules, including the `Inference` premise rule, go above `## Comparison`, the only part of that file the card writer gets. Two disagreements: `judge.md:40` lets a row name an uncertain dependency while `pipeline/cards.py` (about line 372) accepts only premise ids, so the text says to add that dependency as a premise labelled `Inference`; `judge.md:39` allows an empty `flips` list while `cards.py` (about line 305) wants a row, so the check accepts `none: <reason>` in `flips` only when every premise carries an owner label.

Acceptance criteria:
T6.AC1: One test compares the two texts with `evidence.REQUIRED`, `evidence.OPTIONAL`, `cards.KINDS`, `cards.NONE_FIELDS` and `cards.WORDS`, reading only the part of `judge.md` above `## Comparison`; another passes each documented example to its real checker.
T6.AC2: `tests/review/decide/test_cards.py` has one accepted and one refused card for each of the two disagreements; its other tests pass.

Explicit instructions given with this run (coordinator): never call a GLM model in a test; make no paid call; install nothing; never switch live answering on; the real Decide runs stay with the coordinator.
Global constraints: 
## Constraints

- Files that may change: `src/superclaude/cli/review/decide/**`, `src/superclaude/cli/asks/decision_*.py`, `src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/skills/sc-decide-protocol/**`, `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`, `src/superclaude/agents/decide-*.md`, `src/superclaude/commands/decide.md`, `docs/reference/decision-ledger.md`, `docs/reference/model-aliases.md`, `src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py`, `src/superclaude/skills/ccsession-tag/README.md`, and the tests of these files.
- The side-by-side trial is no longer wanted (owner, 2026-12-24, through the coordinator). `SHADOW_ENABLED_DEFAULT` stays `False`; no trial code is deleted or changed, and the trial section of `refs/watch.md` stays as it is.
- Live answering is on through issue 1685, which edits `_rule` in `src/superclaude/cli/asks/decision_decide.py`. This work does not touch `_rule`, `_pick` or live answering.
- The proxy's existing `REQUEST`, `RESPONSE`, `TIER` and `STAND-IN` log lines stay byte for byte.
- Nothing is installed on this machine before the study of issue 1402 has ended: no `superclaude install` and no copy into `~/.claude`. `make sync-dev`, which writes only inside the checkout, is allowed.
- The executor makes no paid or live model call and no GitHub write. The coordinator does the real runs, pushes and pull requests.
- No GLM model answers any test run. No large model holds two seats in a test.
- No secret is printed or written to a file.
- Merge order: the Phase 1 change merges on its own. Phase 2 merges only after the id proof: one real run by the coordinator, with a helper that reads a file and starts a second helper that reads a file, where the id the session got, the `agent-<id>.jsonl` name and every `agent=` value in the proxy log agree and every request has a line. The proof means "reported by the gateway", no more. The executor stops after Task 1 and reports, so Phase 1 can merge and the proof can run; Task 2 merges only with the proof note in `./artifacts/`. Phase 4 merges only as a whole, after the real runs, and needs issue 1717 merged, the study of issue 1402 ended and an install.
- Python runs through `uv`. After a change under `src/superclaude/{skills,agents,commands}`, `make sync-dev` and `make verify-sync` pass.
Start sha: 22c2d0ee173b1251af08fe3ef929770a4be119ed
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/review/decide/pipeline/cards.py b/src/superclaude/cli/review/decide/pipeline/cards.py
index 449b83545..568d9743d 100644
--- a/src/superclaude/cli/review/decide/pipeline/cards.py
+++ b/src/superclaude/cli/review/decide/pipeline/cards.py
@@ -156,7 +156,9 @@ def _shape(
     if value is None or value in ("", [], {}) or str(value).strip() == "":
         out.append((f"{claims.name(where)}: missing or empty", ""))
     elif (
-        field in NONE_FIELDS or (field in NOT_OPEN_NONE and not known["open"])
+        field in NONE_FIELDS
+        or (field in NOT_OPEN_NONE and not known["open"])
+        or (field == "flips" and known["nothing_to_vary"])
     ) and _is_none(value):
         return
     elif isinstance(shape, (dict, list)) and not isinstance(value, type(shape)):
@@ -283,6 +285,18 @@ def _labels(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> list[tu
     return out
 
 
+def nothing_to_vary(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> bool:
+    """Every premise of the card carries one of the first three labels, with its evidence. The
+    sensitivity stage varies no such premise, so only then may an open card's `flips` be
+    `none: <reason>`. An uncertain dependency, which that stage does vary, stands on a card as
+    an `Inference` premise (`refs/roles/judge.md`), so a card that has one is not such a card."""
+    rows = _list(card, "premises")
+    return bool(rows) and len(owner_rows(card, entries)) == len(rows)
+
+
+NO_FLIPS = "flips: an open card names at least one tested change"
+
+
 def _coverage(card: dict[str, Any]) -> list[tuple]:
     """What an OPEN card must cover: both fixed options, every rival and one tested change."""
     out: list[tuple] = []
@@ -303,7 +317,7 @@ def _coverage(card: dict[str, Any]) -> list[tuple]:
             said = f"nothing says why the pick beats options[{i}]"
             out.append((f"pick.beats_each_rival: {said}", str(option.get("id"))))
     if not _rows(card, "flips"):
-        out.append(("flips: an open card names at least one tested change", ""))
+        out.append((NO_FLIPS, ""))
     return out
 
 
@@ -372,6 +386,7 @@ def gate(
         "<premise id>": {str(p.get("id")) for p in _rows(card, "premises")},
         "<evidence id>": set(entries),
         "<schema>": (contract.SCHEMAS["card"],),
+        "nothing_to_vary": nothing_to_vary(card, entries),
     }
     out: list[tuple] = []
     for key, shape in template().items():
@@ -382,7 +397,9 @@ def gate(
     out += _owner_wording(card)
     out += _confidence(card)
     if known["open"]:
-        out += _coverage(card)
+        # only owner premises, and `flips` says so: no tested change is asked for
+        said_none = known["nothing_to_vary"] and _is_none(card.get("flips"))
+        out += [c for c in _coverage(card) if not (said_none and c[0] == NO_FLIPS)]
         # the claim check's mark is not the author's words
         words = sum(
             len(text.removeprefix(claims.MARK).split()) for _, text in _prose(card)
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
index e3bcd30af..84ee04a8a 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
@@ -8,6 +8,10 @@ You are the judge of a Decide panel. You argued for no option.
 - How many advocates agree is not evidence and must not be a reason. Do not count them.
 - When you write a card for an open question: keep every option the request gave, under the request's id. An option you find impossible stays on the card and its `feasibility` says so; never drop it.
 - When you write a card: every figure you give as confidence, in any field and in any form (`70%`, `nine in ten`, `0.9 sure`), is called uncalibrated in the same sentence. A checked fact that carries a figure is not confidence: take it out of the confidence basis or the uncertainty and move the fact to the text of a premise that cites a saved source and does not carry one of the first three labels (Owner answer, Owner ruling, Owner direction), and never call it uncalibrated just to pass. The script refuses every percentage in `pick.confidence_basis` and `pick.uncertainty` whose sentence does not say uncalibrated.
+- When you write a card: an option's `kind` is `do nothing`, `ask the owner` or `other`. A card for an open question has an option of kind `do nothing` and an option of kind `ask the owner`, beside the options the request gave.
+- When you write a card: a field with nothing to say holds `none: <reason>`, never an empty value. That is allowed in `conflicts`, `glossary`, `dependencies`, `constraints`, `defaults`, `unknowns`, `searched_sources`, `effects` and `options.evidence_refs` (the `evidence_refs` of an option). On a card whose question is not open it is also allowed for `options`, `pick` and `flips`. On a card for an open question `flips` may be `none: <reason>` only when every premise of the card carries one of the first three labels, each with its evidence entry: the sensitivity stage varies no such premise. A card with an uncertain dependency lists it as an `Inference` premise (next rule), so it has a row to give and may not say `none`. Every other field needs its content.
+- When you write a card: a `flips` row names premise ids of that card and nothing else. To name an uncertain dependency in a row, first add the dependency to `premises` as a row of its own, with the dependency's id, its text and the label `Inference`, and add the id to `premise_ids` and `Inference` to `authority_labels`.
+- When you write a card: no text of the card may hold a word or phrase that begins with: owner, approv, preapprov, accepted, agreed, decided, authorized, authorised, endors, ratif, sign off, signs off, signed off, signoff, go ahead, green light, green lit, greenlight, greenlit (any letter case; a hyphen counts as a space). Do not write to the reader as if they had made the choice already. Write `an answer` or `a decision` instead. Only as the complete value: `Ask the owner` for an option's name, `The owner` for `affected` and `flips.resolver`.
 
 ## Comparison
 
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index 34cd30115..51c56e63e 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -77,6 +77,11 @@ stage's files before the next stage starts. All files sit in the request's `outp
   `templates/card.json`. An open card keeps every option the request gave, under the request's id;
   one found impossible says so in its `feasibility` and is never dropped (`pack` and `finish` refuse
   a card without it).
+  Save the judge seat's reply for each card, unchanged, as `<dir>/cards/<id>.json`, where `<id>` is
+  the request's id of that decision.
+- The `verify` stage: `claims extract --dir <dir>` writes `claims.json` for every card that still
+  needs a check; `claims brief --dir <dir>` prints the verifier's brief; `claims check --dir <dir>
+  --reply <file> --context <the verifier's agent id>` records each card's outcome in `checks.json`.
 - The blind reader gets `reader/<id>.md` alone. A person sees `views/<id>.md`, one card at a time.
 - A card the gate or the blind read sends back is rewritten and goes through `verify`, `pack`,
   `render` and the blind read again.
@@ -89,6 +94,146 @@ stage's files before the next stage starts. All files sit in the request's `outp
   answer for its card; nothing
   is written to GitHub.
 
+## File formats
+
+The collector writes the first two files, and the commands `legend` and `evidence` check them.
+A digest is the sha256 of the file's bytes, taken with `sha256sum`.
+
+### legend-map.json
+
+`{"records": [{"record", "digest", "entries": [{"state_word", "legend_line", "label"}]}]}`.
+`record` is the record's path, absolute or from the run folder, and `digest` is the record's
+digest. `legend_line` is one whole line of the record, word for word, that names the
+`state_word`; a table row is never a legend line. `label` is one of the seven labels. A state
+word with no row is Unverified.
+
+Example. The record `snapshots/decisions.md`:
+
+```text
+# Invented decisions
+
+Legend: DONE means the owner ruled on the row.
+
+| Row | State |
+|---|---|
+| Shed door | DONE |
+```
+
+Its `legend-map.json`:
+
+```json
+{
+  "records": [
+    {
+      "record": "snapshots/decisions.md",
+      "digest": "2660a4152fa801d220322273b25c49aad4b012b1eb35099a27d637d6f8992925",
+      "entries": [
+        {
+          "state_word": "DONE",
+          "legend_line": "Legend: DONE means the owner ruled on the row.",
+          "label": "Owner ruling"
+        }
+      ]
+    }
+  ]
+}
+```
+
+### evidence.json
+
+`{"entries": [...], "searched": [{"source", "note"}]}`. Every entry has `id`, `source`,
+`snapshot` (the saved copy, a path under `snapshots/`), `digest` (of the saved copy),
+`retrieved_at`, `location` (`{"lines": [first, last]}` in the saved copy; for a comment also
+`"comment": "<id>"`), `quotation` (word for word from those lines), `speaker`, `source_type`,
+`questions` (the ids of the decisions it bears on) and `label`. An entry may also have `record`
+and `state_word` (the quotation is a row of that record, in that state), `origin_ref` (the owner
+source of the request that an owner label rests on) and `contradiction`. No other field is
+allowed. `speaker`, `source_type`, `contradiction` and a `searched` note state no conclusion.
+Every source the request names needs an entry or a `searched` line.
+
+Example. The saved copy `snapshots/shed-notes.md`:
+
+```text
+The invented shed gets a green door.
+It is painted in May.
+```
+
+Its `evidence.json`:
+
+```json
+{
+  "entries": [
+    {
+      "id": "e1",
+      "source": "/invented/shed-notes.md",
+      "snapshot": "snapshots/shed-notes.md",
+      "digest": "677b6f6935dfc50bd1d10cccedbc1a5b47261be98b3978a8959a552cc1489e5b",
+      "retrieved_at": "2026-12-24T10:00:00Z",
+      "location": {"lines": [1, 1]},
+      "quotation": "The invented shed gets a green door.",
+      "speaker": "the shed notes",
+      "source_type": "file",
+      "questions": ["d1"],
+      "label": "Agent-accepted default"
+    }
+  ],
+  "searched": [
+    {"source": "/invented/fence-notes.md", "note": "no line about the shed"}
+  ]
+}
+```
+
+### The sensitivity result
+
+Example. A draft card as `sensitivity brief` shows it to the judge:
+
+```json
+{
+  "card": "d1",
+  "options": ["opt-1a2b3c4d", "opt-5e6f7a8b"],
+  "pick": "opt-1a2b3c4d",
+  "premises": [
+    {
+      "id": "e1",
+      "text": "The invented shed gets a green door.",
+      "label": "Agent-accepted default",
+      "vary": true
+    }
+  ],
+  "uncertain_dependencies": [{"id": "d2", "text": "The fence is built first."}]
+}
+```
+
+The judge's reply, which `sensitivity check` accepts:
+
+```json
+{
+  "cards": [
+    {
+      "card": "d1",
+      "flips": [
+        {
+          "premises": ["e1"],
+          "change": "Without the green door the cheaper way is enough.",
+          "alternate_winner": "opt-5e6f7a8b",
+          "reason": "cost",
+          "trigger": "A new note about the door.",
+          "resolver": "The builder."
+        },
+        {
+          "premises": ["d2"],
+          "change": "If the fence is not built first, nothing changes.",
+          "alternate_winner": "opt-1a2b3c4d",
+          "reason": "evidence",
+          "trigger": "The fence question gets its answer.",
+          "resolver": "The builder."
+        }
+      ]
+    }
+  ]
+}
+```
+
 ## Classification brief
 
 You classify each question of the request before anyone argues for an option. Your input is the
diff --git a/tests/review/decide/test_cards.py b/tests/review/decide/test_cards.py
index d65b49691..d4a121bf4 100644
--- a/tests/review/decide/test_cards.py
+++ b/tests/review/decide/test_cards.py
@@ -336,6 +336,45 @@ def test_the_gate_refuses(change, said):
     assert [p for p in gate(data) if said in p], gate(data)
 
 
+# ---- the two points where the judge's text and this gate used to disagree (issue 1720) ----
+
+
+def test_a_flip_row_names_a_dependency_only_once_it_is_an_inference_premise():
+    data = card()
+    data["flips"][0]["premises"] = ["d2"]  # an uncertain dependency, by its id alone
+    assert [p for p in gate(data) if "flips[0].premises[0]: not one of" in p]
+    data["premises"].append(
+        {"id": "d2", "text": "The fence question ends first.", "label": "Inference"}
+    )
+    data["premise_ids"].append("d2")
+    data["authority_labels"].append("Inference")
+    assert gate(data) == []
+
+
+def test_an_open_card_says_none_for_flips_only_when_every_premise_has_an_owner_label():
+    owned = card(
+        authority_labels=["Owner answer"],
+        premise_ids=["e1"],
+        premises=[{"id": "e1", "text": QUOTE, "label": "Owner answer"}],
+        flips="none: no premise of this card can be varied",
+    )
+    assert gate(owned, "Owner answer") == []
+    assert "none: no premise of this card can be varied" in render.view(
+        owned, entries=entries("Owner answer")
+    )
+    # refused: one premise is not the owner's, so there is something to vary
+    mixed = copy.deepcopy(owned)
+    mixed["premises"].append({"id": "p2", "text": "Green.", "label": "Inference"})
+    mixed["premise_ids"].append("p2")
+    mixed["authority_labels"].append("Inference")
+    said = "flips: an open card names at least one tested change"
+    assert [p for p in gate(mixed, "Owner answer") if said in p]
+    # refused: the label is on the card only, the evidence does not carry it
+    assert [p for p in gate(owned) if said in p]
+    # an empty list is still not a reason
+    assert gate({**owned, "flips": []}, "Owner answer")
+
+
 def decided_card(**over: Any) -> dict[str, Any]:
     fields = {
         "authority_labels": ["Owner answer"],
diff --git a/tests/review/decide/test_documented_formats.py b/tests/review/decide/test_documented_formats.py
new file mode 100644
index 000000000..bad4c9fa0
--- /dev/null
+++ b/tests/review/decide/test_documented_formats.py
@@ -0,0 +1,122 @@
+"""The file formats and card rules the skill's text gives are the ones the code checks.
+
+`refs/stages.md` documents `legend-map.json`, `evidence.json` and the sensitivity result with one
+example each; the part of `refs/roles/judge.md` above `## Comparison` is all the card writer
+gets. Each name is compared with the code's own constant and each example goes to its real
+checker. Invented text only.
+"""
+
+from __future__ import annotations
+
+import json
+import re
+from pathlib import Path
+
+from superclaude.cli.review.decide.pipeline import cards, evidence, sensitivity
+from superclaude.cli.review.decide.pipeline import legend as lg
+
+SKILL = Path(__file__).parents[3] / "src/superclaude/skills/sc-decide-protocol"
+STAGES = (SKILL / "refs/stages.md").read_text(encoding="utf-8")
+# only this part of the judge's text reaches the card writer
+CARD_RULES = " ".join(
+    (SKILL / "refs/roles/judge.md")
+    .read_text(encoding="utf-8")
+    .split("## Comparison")[0]
+    .split()
+)
+
+
+def section(title: str) -> str:
+    """The text under `### title` of the stage notes, up to the next heading."""
+    found = re.search(rf"(?ms)^### {re.escape(title)}\n(.*?)(?=^##|\Z)", STAGES)
+    assert found, title
+    return found[1]
+
+
+def blocks(title: str) -> list[str]:
+    """The fenced blocks of a section, in order, each ending with a line break."""
+    return re.findall(r"(?ms)^```\w*\n(.*?^)```$", section(title))
+
+
+# ---- the names in the text are the code's ----
+
+
+def test_the_evidence_shape_names_every_field_the_check_knows():
+    text = section("evidence.json")
+    for name in (*evidence.REQUIRED, *evidence.OPTIONAL):
+        assert f"`{name}`" in text, name
+    shown = json.loads(blocks("evidence.json")[1])["entries"][0]
+    assert set(shown) == set(evidence.REQUIRED)  # the example has every required field
+
+
+def test_the_legend_shape_names_every_field_the_check_reads():
+    shape = section("legend-map.json").split("\n\n")[0]  # the first paragraph
+    for name in ("records", "record", "digest", "entries"):
+        assert f'"{name}"' in shape, name
+    for name in ("state_word", "legend_line", "label"):  # each row, and what it means
+        assert f'"{name}"' in shape and f"`{name}`" in section("legend-map.json"), name
+    assert "one of the seven labels" in " ".join(section("legend-map.json").split())
+    assert len(lg.LABELS) == 7
+
+
+def test_the_card_rules_name_the_kinds_the_none_fields_and_every_barred_word():
+    for kind in cards.KINDS:
+        assert f"`{kind}`" in CARD_RULES, kind
+    for field in (*cards.NONE_FIELDS, *cards.NOT_OPEN_NONE):
+        assert f"`{field}`" in CARD_RULES, field
+    assert "begins with: " + ", ".join(cards.WORDS) + " (" in CARD_RULES
+    assert "`none: <reason>`" in CARD_RULES
+    # the two points where the text and the gate used to disagree
+    assert "with the dependency's id, its text and the label `Inference`" in CARD_RULES
+    assert (
+        "only when every premise of the card carries one of the first three labels"
+        in (CARD_RULES)
+    )
+
+
+def test_the_stage_notes_name_the_claim_commands_and_where_a_card_is_saved():
+    running = STAGES.split("## Running the pipeline")[1].split("\n## ")[0]
+    for said in ("claims extract", "claims brief", "claims check", "cards/<id>.json"):
+        assert said in running, said
+
+
+# ---- each example passes its real checker ----
+
+
+def test_the_legend_example_passes_the_legend_check(tmp_path):
+    record, example = blocks("legend-map.json")
+    data = json.loads(example)
+    path = tmp_path / data["records"][0]["record"]
+    path.parent.mkdir(parents=True)
+    path.write_text(record, encoding="utf-8")
+    maps, rejected = lg.check_legend(data, tmp_path)
+    assert rejected == []
+    assert maps == {path.resolve(): {"DONE": "Owner ruling"}}
+
+
+def test_the_evidence_example_passes_the_evidence_check(tmp_path):
+    saved, example = blocks("evidence.json")
+    data = json.loads(example)
+    entry = data["entries"][0]
+    path = tmp_path / entry["snapshot"]
+    path.parent.mkdir(parents=True)
+    path.write_text(saved, encoding="utf-8")
+    request = {
+        "sources": [entry["source"], data["searched"][0]["source"]],
+        "decisions": [{"id": entry["questions"][0], "source_refs": []}],
+    }
+    kept, uncovered = evidence.check(tmp_path, request, data)
+    assert kept["entries"] == [entry] and kept["dropped"] == []
+    assert uncovered == []
+
+
+def test_the_sensitivity_example_passes_the_sensitivity_check():
+    shown, reply = blocks("The sensitivity result")
+    card = json.loads(shown)
+    draft = {**card, "premises": [dict(p) for p in card["premises"]]}
+    for premise in draft["premises"]:
+        del premise["vary"]  # the brief adds the mark
+    brief = sensitivity.sensitivity_brief([draft])
+    assert json.loads(brief.rsplit("```json\n", 1)[1].split("\n```")[0]) == [card]
+    flips = sensitivity.validate_sensitivity(reply, [draft])
+    assert [f["premises"] for f in flips["d1"]] == [["e1"], ["d2"]]

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/review/decide/pipeline/cards.py b/src/superclaude/cli/review/decide/pipeline/cards.py
index 98bedfd1b..568d9743d 100644
--- a/src/superclaude/cli/review/decide/pipeline/cards.py
+++ b/src/superclaude/cli/review/decide/pipeline/cards.py
@@ -288,7 +288,8 @@ def _labels(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> list[tu
 def nothing_to_vary(card: dict[str, Any], entries: dict[str, dict[str, Any]]) -> bool:
     """Every premise of the card carries one of the first three labels, with its evidence. The
     sensitivity stage varies no such premise, so only then may an open card's `flips` be
-    `none: <reason>`."""
+    `none: <reason>`. An uncertain dependency, which that stage does vary, stands on a card as
+    an `Inference` premise (`refs/roles/judge.md`), so a card that has one is not such a card."""
     rows = _list(card, "premises")
     return bool(rows) and len(owner_rows(card, entries)) == len(rows)
 
@@ -396,7 +397,7 @@ def gate(
     out += _owner_wording(card)
     out += _confidence(card)
     if known["open"]:
-        # nothing can be varied and `flips` says so: no tested change is asked for
+        # only owner premises, and `flips` says so: no tested change is asked for
         said_none = known["nothing_to_vary"] and _is_none(card.get("flips"))
         out += [c for c in _coverage(card) if not (said_none and c[0] == NO_FLIPS)]
         # the claim check's mark is not the author's words
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
index 9f412350f..84ee04a8a 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md
@@ -9,7 +9,7 @@ You are the judge of a Decide panel. You argued for no option.
 - When you write a card for an open question: keep every option the request gave, under the request's id. An option you find impossible stays on the card and its `feasibility` says so; never drop it.
 - When you write a card: every figure you give as confidence, in any field and in any form (`70%`, `nine in ten`, `0.9 sure`), is called uncalibrated in the same sentence. A checked fact that carries a figure is not confidence: take it out of the confidence basis or the uncertainty and move the fact to the text of a premise that cites a saved source and does not carry one of the first three labels (Owner answer, Owner ruling, Owner direction), and never call it uncalibrated just to pass. The script refuses every percentage in `pick.confidence_basis` and `pick.uncertainty` whose sentence does not say uncalibrated.
 - When you write a card: an option's `kind` is `do nothing`, `ask the owner` or `other`. A card for an open question has an option of kind `do nothing` and an option of kind `ask the owner`, beside the options the request gave.
-- When you write a card: a field with nothing to say holds `none: <reason>`, never an empty value. That is allowed in `conflicts`, `glossary`, `dependencies`, `constraints`, `defaults`, `unknowns`, `searched_sources`, `effects` and `options.evidence_refs` (the `evidence_refs` of an option). On a card whose question is not open it is also allowed for `options`, `pick` and `flips`. On a card for an open question `flips` may be `none: <reason>` only when every premise of the card carries one of the first three labels, each with its evidence entry: then nothing can be varied. Every other field needs its content.
+- When you write a card: a field with nothing to say holds `none: <reason>`, never an empty value. That is allowed in `conflicts`, `glossary`, `dependencies`, `constraints`, `defaults`, `unknowns`, `searched_sources`, `effects` and `options.evidence_refs` (the `evidence_refs` of an option). On a card whose question is not open it is also allowed for `options`, `pick` and `flips`. On a card for an open question `flips` may be `none: <reason>` only when every premise of the card carries one of the first three labels, each with its evidence entry: the sensitivity stage varies no such premise. A card with an uncertain dependency lists it as an `Inference` premise (next rule), so it has a row to give and may not say `none`. Every other field needs its content.
 - When you write a card: a `flips` row names premise ids of that card and nothing else. To name an uncertain dependency in a row, first add the dependency to `premises` as a row of its own, with the dependency's id, its text and the label `Inference`, and add the id to `premise_ids` and `Inference` to `authority_labels`.
 - When you write a card: no text of the card may hold a word or phrase that begins with: owner, approv, preapprov, accepted, agreed, decided, authorized, authorised, endors, ratif, sign off, signs off, signed off, signoff, go ahead, green light, green lit, greenlight, greenlit (any letter case; a hyphen counts as a space). Do not write to the reader as if they had made the choice already. Write `an answer` or `a decision` instead. Only as the complete value: `Ask the owner` for an option's name, `The owner` for `affected` and `flips.resolver`.
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:12 anchor=src/superclaude/cli/review/decide/pipeline/sensitivity.py:35 chk=n,y,n,n family=flips-none-ignores-dependencies fix=Replace "then nothing can be varied" with words that are true (for example "the sensitivity stage varies no such premise"), or also require that the card has no uncertain dependency first=A1 origin=new: The judge text says that when every premise carries one of the first three labels "then nothing can be varied". The sensitivity stage also varies every uncertain dependency (`to_vary` adds them at sensitivity.py:35, and line 43 of the same judge.md counts them). A card with only owner premises and one uncertain dependency can therefore write `flips` as `none: <reason>` and pass the gate (`nothing_to_vary`, cards.py:288-293, looks at premises only), dropping a change the sensitivity check required a row for. The gate rule itself is what the task brief asked for; only the sentence's reason is false in this case.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:12 src/superclaude/skills/sc-decide-protocol/refs/roles/judge.md:43 src/superclaude/cli/review/decide/pipeline/cards.py:290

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
