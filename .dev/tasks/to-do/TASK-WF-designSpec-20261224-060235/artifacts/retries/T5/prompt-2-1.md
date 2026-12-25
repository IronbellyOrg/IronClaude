2ad469a964d72dfcea21da4feb5d51d26298644b
Review one task for spec compliance.

Task brief: 
## Task 5: Add the sensitivity command

Depends on: Task 4

Add `sensitivity brief|check --dir D` to the same table, around `pipeline/sensitivity.py`. Code builds the draft cards that module's opening text describes: options and pick from the judge replies, premises from the evidence entries that name the question (with the entry's label), uncertain dependencies from `edges.json` rows whose target is open. Name the command in `refs/stages.md`.

Acceptance criteria:
T5.AC1: A premise carrying an owner label is never marked to be varied.
T5.AC2: Exit codes and file safety are the same as for `debate`; new `tests/review/decide/test_sensitivity_command.py` covers valid input, a refused reply and a missing file.
T5.AC3: `tests/review/decide/test_subcommand_registry.py` lists sixteen new names.
T5.AC4: Start state: none, launch path unchanged: src/superclaude/cli/review/decide/commands.py:216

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
Start sha: 2ad469a964d72dfcea21da4feb5d51d26298644b
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/review/decide/commands.py b/src/superclaude/cli/review/decide/commands.py
index e7f6fb6e2..b047d19af 100644
--- a/src/superclaude/cli/review/decide/commands.py
+++ b/src/superclaude/cli/review/decide/commands.py
@@ -208,6 +208,12 @@ _NEW_COMMANDS = (
         "debate_main",
         "Write the briefs of a debate round and check its replies.",
     ),
+    (
+        "sensitivity",
+        f"{_PIPELINE}.sensitivity",
+        "sensitivity_main",
+        "Write the sensitivity brief of the draft picks and check its reply.",
+    ),
 )
 
 
diff --git a/src/superclaude/cli/review/decide/pipeline/debate.py b/src/superclaude/cli/review/decide/pipeline/debate.py
index b2a9595bd..04bf8db28 100644
--- a/src/superclaude/cli/review/decide/pipeline/debate.py
+++ b/src/superclaude/cli/review/decide/pipeline/debate.py
@@ -19,6 +19,7 @@ import hashlib
 import json
 import re
 import sys
+from collections.abc import Callable
 from pathlib import Path
 from typing import Any
 
@@ -542,10 +543,26 @@ def debate_main(args: list[str]) -> None:
     parser.add_argument("--dir", type=Path, required=True, help="the run folder")
     parser.add_argument("--round", required=True, choices=ROUNDS)
     ns = parser.parse_args(args)
+    finish_command(ns.dir, lambda: run_round(ns.dir, ns.action, ns.round))
+
+
+def judged(run_dir: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
+    """The open questions and the judge's row for each, every round checked again."""
+    questions = open_questions(run_dir)
+    if not questions:
+        return [], []
+    groups = batches(questions)
+    outputs = _replies(run_dir, "advocates", groups, {})
+    _replies(run_dir, "rebuttal", groups, {})
+    return questions, _replies(run_dir, "judge", groups, outputs)["judge"]
+
+
+def finish_command(run_dir: Path, work: Callable[[], dict[str, Any]]) -> None:
+    """Print what `work` returns and exit 0; exit 1 for a refused reply, 2 for bad input."""
     try:
-        if not ns.dir.is_dir():
-            raise lg.BadInput(f"no run folder {ns.dir}")
-        print(json.dumps(run_round(ns.dir, ns.action, ns.round)))
+        if not run_dir.is_dir():
+            raise lg.BadInput(f"no run folder {run_dir}")
+        print(json.dumps(work()))
     except DebateError as exc:
         print(exc, file=sys.stderr)
         sys.exit(1)
diff --git a/src/superclaude/cli/review/decide/pipeline/sensitivity.py b/src/superclaude/cli/review/decide/pipeline/sensitivity.py
index 5513ff16b..0b826dfcc 100644
--- a/src/superclaude/cli/review/decide/pipeline/sensitivity.py
+++ b/src/superclaude/cli/review/decide/pipeline/sensitivity.py
@@ -4,18 +4,26 @@ The `judge` seat runs it on the draft cards. A card here is
 `{"card", "options": [ids], "pick", "premises": [{"id", "text", "label"}],
 "uncertain_dependencies": [{"id", "text"}]}`. A premise the owner said is not varied unless the
 owner asks; every other premise and every uncertain dependency is.
+
+`review decide sensitivity brief|check --dir <run folder>` builds those cards from the run's
+files (`draft_cards`), writes the judge's brief and checks its reply.
 """
 
 from __future__ import annotations
 
+import argparse
 import json
+from pathlib import Path
 from typing import Any
 
-from superclaude.cli.review.decide.pipeline import debate
+from superclaude.cli.review.decide import contract
+from superclaude.cli.review.decide.pipeline import debate, deps
 from superclaude.cli.review.decide.pipeline import legend as lg
-from superclaude.cli.review.decide.pipeline.quick import _ref_text
+from superclaude.cli.review.decide.pipeline.quick import _ref_text, _refuse_links
 
 ROW_TEXT = ("change", "alternate_winner", "trigger", "resolver")
+FOLDER = "sensitivity"  # in the run folder: the judge's brief and its reply
+BRIEF, REPLY = "judge.md", "judge.json"
 
 
 def to_vary(card: dict[str, Any], owner_asked: tuple[str, ...] = ()) -> list[str]:
@@ -96,3 +104,107 @@ def validate_sensitivity(
             )
         out[card["card"]] = flips
     return out
+
+
+# ----------------------------------------------------------------------- the command
+
+
+def draft_cards(run_dir: Path) -> list[dict[str, Any]]:
+    """One card for each open question, from the run's files alone.
+
+    Options and pick: the judge's checked reply. Premises: the evidence entries that name the
+    question, each with its own label. Uncertain dependencies: the `edges.json` rows that lead
+    from the question to another question that is still open."""
+    questions, rows = debate.judged(run_dir)
+    if not questions:
+        return []
+    entries = debate._evidence(run_dir)
+    edges = deps.read_edges(debate._input(run_dir, deps.EDGES_FILE))
+    still_open = {q["id"] for q in questions}
+    cards = []
+    for row in rows:
+        card = row["card"]
+        uncertain: dict[str, list[str]] = {}
+        for edge in edges:
+            if edge["card"] == card and edge["depends_on"] in still_open:
+                uncertain.setdefault(edge["depends_on"], []).append(edge["premise"])
+        premises = [
+            {
+                "id": str(e.get("id")),
+                "text": str(e.get("quotation") or ""),
+                "label": e.get("label"),
+            }
+            for e in entries
+            if card in (e.get("questions") or [])
+        ]
+        # A row is varied, and a flip row names it, by its id: two rows that shared one would
+        # share a mark, and an owner premise could then be varied.
+        ids = [p["id"] for p in premises] + list(uncertain)
+        twice = sorted({i for i in ids if ids.count(i) > 1})
+        if twice:
+            raise lg.BadInput(
+                f"{card}: an id names two premises, or a premise and a question it "
+                "depends on: " + ", ".join(twice)
+            )
+        cards.append(
+            {
+                "card": card,
+                "options": [o["id"] for o in row["options"]],
+                "pick": row["pick"],
+                "premises": premises,
+                "uncertain_dependencies": [
+                    {"id": target, "text": " ".join(said)}
+                    for target, said in uncertain.items()
+                ],
+            }
+        )
+    return cards
+
+
+def _run(run_dir: Path, action: str) -> dict[str, Any]:
+    cards = draft_cards(run_dir)
+    if not cards:
+        return {"calls": []} if action == "brief" else {"checked": 0}
+    folder = run_dir / FOLDER
+    brief, reply = folder / BRIEF, folder / REPLY
+    _refuse_links(folder, brief, reply)
+    if action == "check":
+        try:
+            text = reply.read_text(encoding="utf-8")
+        except (OSError, UnicodeDecodeError) as exc:
+            raise lg.BadInput(f"cannot read {reply}: {exc}") from None
+        try:
+            flips = validate_sensitivity(text, cards)
+        except debate.DebateError as exc:
+            raise debate.DebateError(f"{exc} (reply file {reply})") from None
+        return {"checked": len(flips)}
+    try:
+        seat = debate.seats(debate._input(run_dir, debate.RESOLUTION))["judge"]
+    except (debate.DebateError, KeyError, TypeError) as exc:
+        raise lg.BadInput(f"{debate.RESOLUTION}: {exc}") from None
+    folder.mkdir(exist_ok=True)
+    contract._write_atomic(brief, sensitivity_brief(cards) + "\n")
+    call = {
+        "slot": "judge",
+        "agent": seat["agent"],
+        "requested_model": seat["model"],
+        "brief_path": str(brief),
+        "reply_path": str(reply),
+    }
+    return {"calls": [call]}
+
+
+def sensitivity_main(args: list[str]) -> None:
+    """`sensitivity brief|check --dir <run folder>`.
+
+    Reads the files `debate` reads, the checked replies in `debate/` and `edges.json`, and works
+    in the run folder's `sensitivity/` folder. It reserves no model call. Exit 0; 1 when a reply
+    is refused, with its named error and the reply file; 2 for bad input, a missing file, a file
+    that cannot be read as text or JSON, or a symbolic link among the files."""
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide sensitivity", allow_abbrev=False
+    )
+    parser.add_argument("action", choices=("brief", "check"))
+    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
+    ns = parser.parse_args(args)
+    debate.finish_command(ns.dir, lambda: _run(ns.dir, ns.action))
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index a438e921e..34cd30115 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -11,7 +11,7 @@ stage's files before the next stage starts. All files sit in the request's `outp
 | classify | the questions, `evidence.json`, `legend-map.json` | `classification.json`, `edges.json` | `deps` | the panel's `judge` seat |
 | debate | the open questions, `evidence.json` | the advocate replies and rebuttals in `debate/` | `debate check --round advocates`, then `debate check --round rebuttal` (the reply formats of `refs/roles/advocate.md`) | the panel's advocate seats |
 | judge | the replies, the evidence | the comparison and picks in `debate/` | `debate check --round judge` (the reply format of `refs/roles/judge.md`) | the panel's `judge` seat |
-| sensitivity | the draft picks and premises | the flip rows | the reply format of `refs/roles/judge.md` | the panel's `judge` seat |
+| sensitivity | the draft picks and premises | the flip rows in `sensitivity/` | `sensitivity check` (the reply format of `refs/roles/judge.md`) | the panel's `judge` seat |
 | cards | `request.json`, `classification.json`, `edges.json`, `evidence.json`, the judge replies, `templates/card.json`, `answers.json` after an owner answer | `cards/<id>.json` | none (`pack` checks them) | the panel's `judge` seat |
 | verify | the cards, `evidence.json` with `snapshots/`, `edges.json`, `run-record.jsonl` | `claims.json`, `checks.json` | `claims` | the panel's `verify` seat, in a context that ran no earlier stage; `run-record.jsonl` names each stage's context in a `{"stage", "context"}` line |
 | pack | the cards, `checks.json` | `checks.json` | `pack` | the session |
@@ -64,6 +64,14 @@ stage's files before the next stage starts. All files sit in the request's `outp
   judge` also writes `debate-unshown-notes.json` and one line of `run-record.jsonl` in `<dir>`.
   The command reserves no call: reserve and close each call with `models-ledger`, as
   above. An empty `calls` list means no question is open: mark `debate` and `judge` `skipped`.
+- The `sensitivity` stage: `sensitivity brief --dir <dir>` builds one draft card for each open
+  question (its options and pick from the checked judge reply, its premises from the evidence
+  entries that name the question, its uncertain dependencies from the `edges.json` rows that lead to
+  a question still open), writes `<dir>/sensitivity/judge.md` and prints the one call, in the form
+  `debate brief` prints. A premise with one of the first three labels is marked `"vary": false`.
+  Make the call, write the reply unchanged to `reply_path`, then run `sensitivity check --dir
+  <dir>`. The exit codes are those of `debate`, and it reserves no call. An empty `calls` list: mark
+  `sensitivity` `skipped`.
 - Card writing: the writer gets `request.json` (its options and their ids), `classification.json`,
   `edges.json`, `evidence.json`, the judge replies, the part of `refs/roles/judge.md` above "## Comparison", and
   `templates/card.json`. An open card keeps every option the request gave, under the request's id;
diff --git a/tests/review/decide/test_sensitivity_command.py b/tests/review/decide/test_sensitivity_command.py
new file mode 100644
index 000000000..9f80f9c46
--- /dev/null
+++ b/tests/review/decide/test_sensitivity_command.py
@@ -0,0 +1,243 @@
+"""`review decide sensitivity`: the draft cards, the judge's brief and the check of its reply.
+
+No model is called: the test writes the replies the seats would have given. Invented text only.
+"""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+from click.testing import CliRunner
+from test_debate_command import MODELS, judge_rows, make_run, through_rebuttal
+
+from superclaude.cli.main import main
+from superclaude.cli.review.decide.pipeline import legend as lg
+from superclaude.cli.review.decide.pipeline import sensitivity
+
+OWNER, DEFAULT = lg.OWNER_LABELS[0], "Agent-accepted default"
+
+
+def entry(name: str, questions: list[str], label: str) -> dict:
+    return {
+        "id": name,
+        "source": "/invented/record.md",
+        "quotation": f"The invented {name} line.",
+        "questions": questions,
+        "label": label,
+    }
+
+
+def judged_run(tmp_path: Path, count: int = 2) -> Path:
+    """A run folder whose debate is over: `count` open questions, each with a judge row.
+
+    d1 rests on an owner premise (e1) and an agent default (e2) and depends on d2, which is
+    open; an edge to a question that is not open would not count."""
+    run_dir = make_run(tmp_path, count=count + 1, still_open=count)
+    entries = [
+        entry("e1", ["d1"], OWNER),
+        entry("e2", ["d1", "d2"], DEFAULT),
+        entry("e3", ["d3"], DEFAULT),
+    ]
+    (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
+    closed = f"d{count + 1}"
+    edges = [
+        {
+            "card": "d1",
+            "depends_on": "d2",
+            "premise": "The second shed is built first.",
+        },
+        {"card": "d1", "depends_on": closed, "premise": "The last shed is settled."},
+    ]
+    (run_dir / "edges.json").write_text(json.dumps({"edges": edges}))
+    for call in through_rebuttal(run_dir):
+        Path(call["reply_path"]).write_text(json.dumps({"cards": judge_rows(call)}))
+    return run_dir
+
+
+def cli(run_dir: Path, action: str):
+    args = ["review", "decide", "sensitivity", action, "--dir", str(run_dir)]
+    return CliRunner().invoke(main, args)
+
+
+def call_of(run_dir: Path) -> dict:
+    out = cli(run_dir, "brief")
+    assert out.exit_code == 0, out.output
+    (call,) = json.loads(out.stdout.splitlines()[-1])["calls"]
+    return call
+
+
+def shown(call: dict) -> list[dict]:
+    """The cards the brief shows the judge."""
+    brief = Path(call["brief_path"]).read_text(encoding="utf-8")
+    return json.loads(brief.rsplit("```json\n", 1)[1].split("\n```", 1)[0])
+
+
+def flip(card: dict, premises: list[str]) -> dict:
+    return {
+        "premises": premises,
+        "change": "Without it the cheaper way wins.",
+        "alternate_winner": card["options"][0],
+        "reason": "cost",
+        "trigger": "A new quote arrives.",
+        "resolver": "The builder.",
+    }
+
+
+def answer(call: dict, cards: list[dict], skip: tuple[str, ...] = ()) -> None:
+    rows = []
+    for card in cards:
+        vary = [p["id"] for p in card["premises"] if p["vary"]]
+        vary += [d["id"] for d in card["uncertain_dependencies"]]
+        flips = [flip(card, [name]) for name in vary if name not in skip]
+        rows.append({"card": card["card"], "flips": flips})
+    Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))
+
+
+# ---- valid input ----
+
+
+def test_the_brief_holds_the_draft_cards_and_the_reply_is_checked(tmp_path):
+    run_dir = judged_run(tmp_path)
+    call = call_of(run_dir)
+    assert set(call) == {
+        "slot",
+        "agent",
+        "requested_model",
+        "brief_path",
+        "reply_path",
+    }
+    assert (call["slot"], call["requested_model"]) == ("judge", MODELS["judge"])
+    assert Path(call["brief_path"]).parent == run_dir / "sensitivity"
+    first, second = shown(call)
+    assert (first["card"], second["card"]) == ("d1", "d2")
+    judge = json.loads((run_dir / "debate" / "judge-judge-1.json").read_text())
+    row = judge["cards"][0]
+    assert first["options"] == [o["id"] for o in row["options"]]
+    assert first["pick"] == row["pick"]
+    assert [p["id"] for p in first["premises"]] == ["e1", "e2"]
+    assert first["premises"][1]["text"] == "The invented e2 line."
+    # only the edge to a question that is still open is an uncertain dependency
+    assert first["uncertain_dependencies"] == [
+        {"id": "d2", "text": "The second shed is built first."}
+    ]
+    assert [p["id"] for p in second["premises"]] == ["e2"]
+    assert second["uncertain_dependencies"] == []
+    answer(call, [first, second])
+    out = cli(run_dir, "check")
+    assert out.exit_code == 0, out.output
+    assert json.loads(out.stdout) == {"checked": 2}
+    assert sorted(p.name for p in (run_dir / "sensitivity").iterdir()) == [
+        "judge.json",
+        "judge.md",
+    ]
+
+
+def test_a_premise_with_an_owner_label_is_never_marked_to_be_varied(tmp_path):
+    run_dir = judged_run(tmp_path)
+    for label in lg.OWNER_LABELS:
+        entries = [entry("e1", ["d1", "d2"], label), entry("e2", ["d1"], DEFAULT)]
+        (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
+        cards = shown(call_of(run_dir))
+        marks = {(c["card"], p["id"]): p["vary"] for c in cards for p in c["premises"]}
+        assert marks == {("d1", "e1"): False, ("d1", "e2"): True, ("d2", "e1"): False}
+        assert "e1" not in sensitivity.to_vary(sensitivity.draft_cards(run_dir)[0])
+
+
+def test_an_id_shared_by_two_rows_of_a_card_is_refused_before_any_brief(tmp_path):
+    """A mark follows the id, so an owner premise that shared one would be varied."""
+    run_dir = judged_run(tmp_path)
+    shared = (
+        [entry("e1", ["d1"], OWNER), entry("e1", ["d1"], DEFAULT)],  # two premises
+        [entry("d2", ["d1"], OWNER)],  # a premise and the question d1 depends on
+    )
+    for entries in shared:
+        (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
+        for action in ("brief", "check"):
+            out = cli(run_dir, action)
+            assert out.exit_code == 2 and "an id names two" in out.output
+    assert not (run_dir / "sensitivity").exists()
+    # the same id on two different cards is no clash
+    entries = [entry("e1", ["d1"], OWNER), entry("e1", ["d2"], DEFAULT)]
+    (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
+    first, second = shown(call_of(run_dir))
+    assert (first["premises"][0]["vary"], second["premises"][0]["vary"]) == (
+        False,
+        True,
+    )
+
+
+def test_no_open_question_gives_no_call_and_exit_0(tmp_path):
+    run_dir = make_run(tmp_path, count=2, still_open=0)
+    out = cli(run_dir, "brief")
+    assert out.exit_code == 0 and json.loads(out.stdout) == {"calls": []}
+    out = cli(run_dir, "check")
+    assert out.exit_code == 0 and json.loads(out.stdout) == {"checked": 0}
+    assert not (run_dir / "sensitivity").exists()
+
+
+# ---- a refused reply ----
+
+
+def test_a_refused_reply_exits_1_with_its_named_error_and_file(tmp_path):
+    run_dir = judged_run(tmp_path)
+    call = call_of(run_dir)
+    cards = shown(call)
+    answer(call, cards, skip=("d2",))  # the uncertain dependency is not tested
+    out = cli(run_dir, "check")
+    assert out.exit_code == 1 and "E-UNTESTED" in out.output
+    assert call["reply_path"] in out.output
+    row = {"card": "d1", "flips": [flip(cards[0], ["e1"])]}  # the owner premise, varied
+    rows = [row, {"card": "d2", "flips": [flip(cards[1], ["e2"])]}]
+    Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))
+    out = cli(run_dir, "check")
+    assert out.exit_code == 1 and "E-OWNER-PREMISE" in out.output
+
+
+def test_a_refused_debate_reply_stops_the_brief_with_exit_1(tmp_path):
+    run_dir = judged_run(tmp_path)
+    (run_dir / "debate" / "judge-judge-1.json").write_text("no JSON here")
+    out = cli(run_dir, "brief")
+    assert out.exit_code == 1 and "E-BAD-REPLY" in out.output
+    assert not (run_dir / "sensitivity").exists()
+
+
+# ---- bad input, a missing file, a link ----
+
+
+def test_a_missing_or_unreadable_file_exits_2(tmp_path):
+    run_dir = judged_run(tmp_path)
+    out = cli(run_dir, "check")  # no reply yet
+    assert out.exit_code == 2 and "cannot read" in out.output
+    assert cli(tmp_path / "nowhere", "brief").exit_code == 2
+    call = call_of(run_dir)
+    Path(call["reply_path"]).write_bytes(b"\xff\xfe not text")
+    assert cli(run_dir, "check").exit_code == 2
+    for name in ("edges.json", "evidence.json", "panel-resolution.json"):
+        kept = (run_dir / name).read_text()
+        (run_dir / name).unlink()
+        assert cli(run_dir, "brief").exit_code == 2, name
+        (run_dir / name).write_text("{")
+        assert cli(run_dir, "brief").exit_code == 2, name
+        (run_dir / name).write_text(kept)
+    (run_dir / "debate" / "judge-judge-1.json").unlink()
+    assert cli(run_dir, "brief").exit_code == 2
+
+
+def test_a_symbolic_link_among_the_files_is_refused(tmp_path):
+    run_dir = judged_run(tmp_path)
+    outside = tmp_path / "outside"
+    outside.mkdir()
+    (run_dir / "sensitivity").symlink_to(outside)
+    assert cli(run_dir, "brief").exit_code == 2
+    assert list(outside.iterdir()) == []
+    (run_dir / "sensitivity").unlink()
+    call = call_of(run_dir)
+    (outside / "reply.json").write_text("{}")
+    Path(call["reply_path"]).symlink_to(outside / "reply.json")
+    assert cli(run_dir, "check").exit_code == 2
+    edges = run_dir / "edges.json"
+    (outside / "edges.json").write_text(edges.read_text())
+    edges.unlink()
+    edges.symlink_to(outside / "edges.json")
+    assert cli(run_dir, "brief").exit_code == 2
diff --git a/tests/review/decide/test_subcommand_registry.py b/tests/review/decide/test_subcommand_registry.py
index 2f126e0c6..6fd0ada50 100644
--- a/tests/review/decide/test_subcommand_registry.py
+++ b/tests/review/decide/test_subcommand_registry.py
@@ -31,6 +31,7 @@ NEW_NAMES = (
     "models-ledger",
     "quick-run",
     "debate",  # issue 1720
+    "sensitivity",  # issue 1720
 )
 PLAN_1_NAMES = ("intake", "finalize", "eval")
 NOT_REGISTERED = (
@@ -46,12 +47,12 @@ def run(*args: str):
     return CliRunner().invoke(main, ["review", "decide", *args])
 
 
-def test_there_are_fifteen_new_names():
-    assert len(NEW_NAMES) == 15 == len(set(NEW_NAMES))
+def test_there_are_sixteen_new_names():
+    assert len(NEW_NAMES) == 16 == len(set(NEW_NAMES))
     assert [entry[0] for entry in _NEW_COMMANDS] == list(NEW_NAMES)
 
 
-def test_help_lists_the_fourteen_new_names_and_the_plan_1_names():
+def test_help_lists_the_new_names_and_the_plan_1_names():
     out = run("--help")
     assert out.exit_code == 0, out.output
     listed = [

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/review/decide/pipeline/sensitivity.py b/src/superclaude/cli/review/decide/pipeline/sensitivity.py
index 6da91cdd4..0b826dfcc 100644
--- a/src/superclaude/cli/review/decide/pipeline/sensitivity.py
+++ b/src/superclaude/cli/review/decide/pipeline/sensitivity.py
@@ -128,20 +128,30 @@ def draft_cards(run_dir: Path) -> list[dict[str, Any]]:
         for edge in edges:
             if edge["card"] == card and edge["depends_on"] in still_open:
                 uncertain.setdefault(edge["depends_on"], []).append(edge["premise"])
+        premises = [
+            {
+                "id": str(e.get("id")),
+                "text": str(e.get("quotation") or ""),
+                "label": e.get("label"),
+            }
+            for e in entries
+            if card in (e.get("questions") or [])
+        ]
+        # A row is varied, and a flip row names it, by its id: two rows that shared one would
+        # share a mark, and an owner premise could then be varied.
+        ids = [p["id"] for p in premises] + list(uncertain)
+        twice = sorted({i for i in ids if ids.count(i) > 1})
+        if twice:
+            raise lg.BadInput(
+                f"{card}: an id names two premises, or a premise and a question it "
+                "depends on: " + ", ".join(twice)
+            )
         cards.append(
             {
                 "card": card,
                 "options": [o["id"] for o in row["options"]],
                 "pick": row["pick"],
-                "premises": [
-                    {
-                        "id": str(e.get("id")),
-                        "text": str(e.get("quotation") or ""),
-                        "label": e.get("label"),
-                    }
-                    for e in entries
-                    if card in (e.get("questions") or [])
-                ],
+                "premises": premises,
                 "uncertain_dependencies": [
                     {"id": target, "text": " ".join(said)}
                     for target, said in uncertain.items()
diff --git a/tests/review/decide/test_sensitivity_command.py b/tests/review/decide/test_sensitivity_command.py
index 745e7b861..9f80f9c46 100644
--- a/tests/review/decide/test_sensitivity_command.py
+++ b/tests/review/decide/test_sensitivity_command.py
@@ -144,6 +144,29 @@ def test_a_premise_with_an_owner_label_is_never_marked_to_be_varied(tmp_path):
         assert "e1" not in sensitivity.to_vary(sensitivity.draft_cards(run_dir)[0])
 
 
+def test_an_id_shared_by_two_rows_of_a_card_is_refused_before_any_brief(tmp_path):
+    """A mark follows the id, so an owner premise that shared one would be varied."""
+    run_dir = judged_run(tmp_path)
+    shared = (
+        [entry("e1", ["d1"], OWNER), entry("e1", ["d1"], DEFAULT)],  # two premises
+        [entry("d2", ["d1"], OWNER)],  # a premise and the question d1 depends on
+    )
+    for entries in shared:
+        (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
+        for action in ("brief", "check"):
+            out = cli(run_dir, action)
+            assert out.exit_code == 2 and "an id names two" in out.output
+    assert not (run_dir / "sensitivity").exists()
+    # the same id on two different cards is no clash
+    entries = [entry("e1", ["d1"], OWNER), entry("e1", ["d2"], DEFAULT)]
+    (run_dir / "evidence.json").write_text(json.dumps({"entries": entries}))
+    first, second = shown(call_of(run_dir))
+    assert (first["premises"][0]["vary"], second["premises"][0]["vary"]) == (
+        False,
+        True,
+    )
+
+
 def test_no_open_question_gives_no_call_and_exit_0(tmp_path):
     run_dir = make_run(tmp_path, count=2, still_open=0)
     out = cli(run_dir, "brief")

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T5.AC1 at=src/superclaude/cli/review/decide/pipeline/sensitivity.py:49 anchor="A premise carrying an owner label is never marked to be varied." chk=amiss:y,false:n,harm:n,constraint:n family=vary-by-id fix=In draft_cards refuse (BadInput, exit 2) a card whose premise ids repeat or equal one of its uncertain dependency ids, or decide each premise's mark from its own label instead of an id set; add one test for each collision. covers="A premise carrying an owner label is never marked to be varied." first=start origin=inherited: The brief marks a premise with `p["id"] in vary`, where `vary` is one set of ids holding non-owner premises and uncertain dependencies (line 35). draft_cards copies evidence ids unchecked (line 138), and the evidence gate does not require unique ids (evidence.py:203-248). An owner premise that shares its id with a non-owner entry of the same question, or with an open question the card depends on, comes out `"vary": true`. Probe result: `('e1', 'Owner answer', True)` and `('d2', 'Owner ruling', True)`; `sensitivity check` then accepts a flip row that varies it, with no E-OWNER-PREMISE.
F1.2 sev=blocking trigger=B2 ac=T5.AC1 at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:71 anchor=src/superclaude/cli/review/decide/pipeline/sensitivity.py:49 chk=amiss:n,false:y,harm:n,constraint:n family=vary-by-id fix=Fixed by the F1.1 code change; no wording change needed once ids cannot collide. first=A1 origin=new: stages.md says "A premise with one of the first three labels is marked `"vary": false`". The code at the anchor marks it true when its id collides, as in F1.1.
Saved-probe re-check hit locations (may be empty): after: src/superclaude/cli/review/decide/pipeline/sensitivity.py:49 src/superclaude/cli/review/decide/pipeline/sensitivity.py:133 src/superclaude/cli/review/decide/pipeline/sensitivity.py:156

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
