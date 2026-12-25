ad55b99fc0b283355b990190928b2187af0a6145
Review one task for spec compliance.

Task brief: 
## Task 4: Add the debate command

Depends on: Task 3

The debate step has functions in `src/superclaude/cli/review/decide/pipeline/debate.py` and no command. Add `debate brief|check --dir D --round advocates|rebuttal|judge` as a row of `_NEW_COMMANDS` in `cli/review/decide/commands.py` (line 119). `brief` writes one file per seat and batch under `D/debate/` and prints `{"calls": [{"slot","agent","requested_model","brief_path","reply_path"}]}`; `check` validates the replies at those paths with the existing validators. Inputs: `request.json`, `classification.json` (open items only), `evidence.json`, `panel-resolution.json`. Each round validates earlier replies again, so nothing is stored twice. Saved files use the names `pipeline/claims.py` reads (from line 55). No model call is reserved by this command. Name the command in `refs/stages.md`.

Acceptance criteria:
T4.AC1: Exit 0 on success, 1 when a reply is refused (with its named error), 2 on bad input or a missing file; a symbolic link among the files is refused.
T4.AC2: No open question gives an empty `calls` list and exit 0.
T4.AC3: New `tests/review/decide/test_debate_command.py` covers valid input, a refused reply, a missing file and six questions (two batches).
T4.AC4: `tests/review/decide/test_subcommand_registry.py` lists fifteen new names.
T4.AC5: Start state: none, launch path unchanged: src/superclaude/cli/review/decide/commands.py:216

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
Start sha: ad55b99fc0b283355b990190928b2187af0a6145
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/review/decide/commands.py b/src/superclaude/cli/review/decide/commands.py
index 6f6e31d03..e7f6fb6e2 100644
--- a/src/superclaude/cli/review/decide/commands.py
+++ b/src/superclaude/cli/review/decide/commands.py
@@ -112,7 +112,8 @@ _forward_guarded(
     "Validate the model reply and write result.json (exit 0, 20, 21, 22, 1 or 2).",
 )
 _PIPELINE = "superclaude.cli.review.decide.pipeline"
-# The fourteen subcommands of plan 2 (Task 2). Each forwards its raw arguments to one named
+# The fourteen subcommands of plan 2 (Task 2), then the commands added after it (issue 1720).
+# Each forwards its raw arguments to one named
 # function in the module of the task that builds it; until that task replaces the function it
 # exits 1 with "not built". A replacing task edits its own module, never this table or the
 # registry test (M03). (name, module, function, one-line summary)
@@ -201,6 +202,12 @@ _NEW_COMMANDS = (
         "quick_run_main",
         "Prepare and finish a quick run.",
     ),
+    (
+        "debate",
+        f"{_PIPELINE}.debate",
+        "debate_main",
+        "Write the briefs of a debate round and check its replies.",
+    ),
 )
 
 
diff --git a/src/superclaude/cli/review/decide/pipeline/debate.py b/src/superclaude/cli/review/decide/pipeline/debate.py
index 2d12f6e25..b2a9595bd 100644
--- a/src/superclaude/cli/review/decide/pipeline/debate.py
+++ b/src/superclaude/cli/review/decide/pipeline/debate.py
@@ -7,19 +7,29 @@ others' objections, unnamed; the judge never learns which stance wrote what. A p
 advocates propose is shown to the judge once, with one advocate's notes, picked by their text, and
 the evidence references of all of them; the other notes are kept in the run folder. No text is
 refused for its wording.
+
+`review decide debate` (at the end of this module) writes the brief files of a round and checks
+its replies.
 """
 
 from __future__ import annotations
 
+import argparse
 import hashlib
 import json
 import re
+import sys
 from pathlib import Path
 from typing import Any
 
 from superclaude.cli.review.decide import contract
+from superclaude.cli.review.decide.pipeline import legend as lg
 from superclaude.cli.review.decide.pipeline import resolve as rs
-from superclaude.cli.review.decide.pipeline.quick import _ref_text, _refuse_links
+from superclaude.cli.review.decide.pipeline.quick import (
+    Refused,
+    _ref_text,
+    _refuse_links,
+)
 
 SEATS = ("judge", "advchg", "advmin", "advauth")
 STANCES = {"advchg": "change", "advmin": "minimal", "advauth": "authority"}
@@ -390,3 +400,157 @@ def validate_judge(
             raise DebateError(f"E-COMBINE: {what}: the pick is not one of its options")
         _check_reason(row, ids, what)
     return [by_card[c] for c in cards]
+
+
+# ----------------------------------------------------------------------- the command
+
+FOLDER = "debate"  # in the run folder: one brief and one reply file per call
+ROUNDS = ("advocates", "rebuttal", "judge")
+INPUTS = ("request.json", "classification.json", "evidence.json")
+RESOLUTION = "panel-resolution.json"
+
+
+def _input(run_dir: Path, name: str) -> Any:
+    path = run_dir / name
+    _refuse_links(run_dir, path)
+    return lg.read_json(path)
+
+
+def open_questions(run_dir: Path) -> list[dict[str, Any]]:
+    """The request's decisions that `classification.json` leaves `OPEN`, in request order."""
+    request, classes = (_input(run_dir, name) for name in INPUTS[:2])
+    problems = contract.validate_request(request)
+    if problems:
+        raise lg.BadInput("the request is not valid: " + "; ".join(problems))
+    items = classes.get("items") if isinstance(classes, dict) else None
+    if not (isinstance(items, list) and all(isinstance(i, dict) for i in items)):
+        raise lg.BadInput(f"{INPUTS[1]} has no `items` list of objects")
+    still = {i.get("id") for i in items if i.get("class") == "OPEN"}
+    known = {d["id"] for d in request["decisions"]}
+    if not still <= known:
+        raise lg.BadInput(f"{INPUTS[1]} names an id the request does not have")
+    return [d for d in request["decisions"] if d["id"] in still]
+
+
+def _evidence(run_dir: Path) -> list[dict[str, Any]]:
+    data = _input(run_dir, INPUTS[2])
+    entries = data.get("entries") if isinstance(data, dict) else None
+    if not (isinstance(entries, list) and all(isinstance(e, dict) for e in entries)):
+        raise lg.BadInput(f"{INPUTS[2]} has no `entries` list of objects")
+    return entries
+
+
+def _calls(
+    run_dir: Path, round_: str, groups: list[list[dict[str, Any]]]
+) -> list[dict[str, Any]]:
+    """Every call of a round: its seat and the brief and reply files of one batch."""
+    try:
+        seat = seats(_input(run_dir, RESOLUTION))
+    except (DebateError, KeyError, TypeError) as exc:
+        raise lg.BadInput(f"{RESOLUTION}: {exc}") from None
+    folder = run_dir / FOLDER
+    _refuse_links(folder)
+    calls = []
+    for number, group in enumerate(groups, 1):
+        for slot in ("judge",) if round_ == "judge" else tuple(STANCES):
+            stem = folder / f"{round_}-{slot}-{number}"
+            calls.append(
+                {
+                    "slot": slot,
+                    "agent": seat[slot]["agent"],
+                    "requested_model": seat[slot]["model"],
+                    "brief_path": str(stem.with_suffix(".md")),
+                    "reply_path": str(stem.with_suffix(".json")),
+                    "cards": [q["id"] for q in group],
+                }
+            )
+    return calls
+
+
+def _replies(
+    run_dir: Path, round_: str, groups: list[list[dict[str, Any]]], earlier: dict
+) -> dict[str, list[dict[str, Any]]]:
+    """`{slot: checked rows}` of a round. A reply file that is missing or is not text is bad
+    input; a reply the round's validator refuses is a `DebateError` that ends with the file."""
+    rows: dict[str, list[dict[str, Any]]] = {}
+    for call in _calls(run_dir, round_, groups):
+        path = Path(call["reply_path"])
+        _refuse_links(path)
+        try:
+            text = path.read_text(encoding="utf-8")
+        except (OSError, UnicodeDecodeError) as exc:
+            raise lg.BadInput(f"cannot read {path}: {exc}") from None
+        try:
+            if round_ == "advocates":
+                checked = validate_advocate(text, call["cards"])
+            elif round_ == "rebuttal":
+                checked = validate_rebuttal(text, call["cards"])
+            else:
+                checked = validate_judge(text, call["cards"], earlier)
+        except DebateError as exc:
+            raise DebateError(f"{exc} (reply file {path})") from None
+        rows.setdefault(call["slot"], []).extend(checked)
+    return rows
+
+
+def run_round(run_dir: Path, action: str, round_: str) -> dict[str, Any]:
+    """`brief` writes the round's brief files and lists its calls; `check` validates its
+    replies. Both validate the replies of every earlier round again, so no checked copy is
+    kept. Reply fields keep the names `claims.PROSE_FIELDS` lists for a card."""
+    questions = open_questions(run_dir)
+    if not questions:
+        return {"calls": []} if action == "brief" else {"round": round_, "checked": 0}
+    evidence, groups = _evidence(run_dir), batches(questions)
+    outputs: dict[str, list[dict[str, Any]]] = {}
+    rebuttals: dict[str, list[dict[str, Any]]] = {}
+    if round_ != "advocates" or action == "check":
+        outputs = _replies(run_dir, "advocates", groups, {})
+    if round_ == "judge" or (round_ == "rebuttal" and action == "check"):
+        rebuttals = _replies(run_dir, "rebuttal", groups, {})
+    if action == "check":
+        if round_ == "judge":
+            _replies(run_dir, "judge", groups, outputs)
+        return {"round": round_, "checked": len(_calls(run_dir, round_, groups))}
+    calls = _calls(run_dir, round_, groups)
+    (run_dir / FOLDER).mkdir(exist_ok=True)
+    for call in calls:
+        group = [q for q in questions if q["id"] in call["cards"]]
+        if round_ == "advocates":
+            brief = advocate_brief(call["slot"], group, evidence)
+        elif round_ == "rebuttal":
+            brief = rebuttal_brief(call["slot"], outputs, group, evidence)
+        else:
+            brief = judge_brief(group, evidence, outputs, rebuttals, run_dir)
+        _refuse_links(Path(call["brief_path"]), Path(call["reply_path"]))
+        contract._write_atomic(Path(call["brief_path"]), brief + "\n")
+    return {"calls": [{k: v for k, v in c.items() if k != "cards"} for c in calls]}
+
+
+def debate_main(args: list[str]) -> None:
+    """`debate brief|check --dir <run folder> --round advocates|rebuttal|judge`.
+
+    Reads `request.json`, `classification.json`, `evidence.json` and `panel-resolution.json` of
+    the run folder and writes its briefs in the `debate/` folder; `brief --round judge` also
+    keeps the notes the judge is not shown in the run folder (`_keep_unshown`). It reserves no
+    model call. Exit 0; 1 when a reply is refused, with its named error and the reply file; 2
+    for bad input, a missing file, a file that cannot be read as text or JSON, or a symbolic
+    link among the files."""
+    parser = argparse.ArgumentParser(
+        prog="superclaude review decide debate", allow_abbrev=False
+    )
+    parser.add_argument("action", choices=("brief", "check"))
+    parser.add_argument("--dir", type=Path, required=True, help="the run folder")
+    parser.add_argument("--round", required=True, choices=ROUNDS)
+    ns = parser.parse_args(args)
+    try:
+        if not ns.dir.is_dir():
+            raise lg.BadInput(f"no run folder {ns.dir}")
+        print(json.dumps(run_round(ns.dir, ns.action, ns.round)))
+    except DebateError as exc:
+        print(exc, file=sys.stderr)
+        sys.exit(1)
+    # ValueError: a run file that is not text or not JSON (a `DebateError` is caught above)
+    except (lg.BadInput, Refused, OSError, KeyError, TypeError, ValueError) as exc:
+        print(f"bad input: {exc}", file=sys.stderr)
+        sys.exit(2)
+    sys.exit(0)
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index 634cea3c1..a438e921e 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -9,8 +9,8 @@ stage's files before the next stage starts. All files sit in the request's `outp
 | legend | the request's records | `legend-map.json` | `legend` | `decide-collector` |
 | evidence | the named sources | `evidence.json`, `snapshots/` | `evidence` | `decide-collector` |
 | classify | the questions, `evidence.json`, `legend-map.json` | `classification.json`, `edges.json` | `deps` | the panel's `judge` seat |
-| debate | the open questions, `evidence.json` | the advocate replies and rebuttals | the reply formats of `refs/roles/advocate.md` | the panel's advocate seats |
-| judge | the replies, the evidence | the comparison and picks | the reply format of `refs/roles/judge.md` | the panel's `judge` seat |
+| debate | the open questions, `evidence.json` | the advocate replies and rebuttals in `debate/` | `debate check --round advocates`, then `debate check --round rebuttal` (the reply formats of `refs/roles/advocate.md`) | the panel's advocate seats |
+| judge | the replies, the evidence | the comparison and picks in `debate/` | `debate check --round judge` (the reply format of `refs/roles/judge.md`) | the panel's `judge` seat |
 | sensitivity | the draft picks and premises | the flip rows | the reply format of `refs/roles/judge.md` | the panel's `judge` seat |
 | cards | `request.json`, `classification.json`, `edges.json`, `evidence.json`, the judge replies, `templates/card.json`, `answers.json` after an owner answer | `cards/<id>.json` | none (`pack` checks them) | the panel's `judge` seat |
 | verify | the cards, `evidence.json` with `snapshots/`, `edges.json`, `run-record.jsonl` | `claims.json`, `checks.json` | `claims` | the panel's `verify` seat, in a context that ran no earlier stage; `run-record.jsonl` names each stage's context in a `{"stage", "context"}` line |
@@ -51,6 +51,19 @@ stage's files before the next stage starts. All files sit in the request's `outp
   again or resuming does not restart it. Reserve each call with `--stage` set to the running stage.
   Past the limit `models-ledger` refuses every new call ("stage timed out"): finish then, and the
   cards that have not passed are BLOCKED. Calls already running are not stopped.
+- The `debate` and `judge` stages: `debate brief --dir <dir> --round advocates` reads `request.json`,
+  `classification.json` (only its `OPEN` items are debated), `evidence.json` and
+  `panel-resolution.json`, writes one brief file per advocate seat and batch of five questions under
+  `<dir>/debate/`, and prints each call (`slot`, `agent`, `requested_model`, `brief_path`,
+  `reply_path`). Make each call (Agent with `subagent_type` = its `agent`, no `model`; the prompt is
+  the source rule of the decide skill, then the brief file's text), write the reply unchanged to
+  `reply_path`, then run `debate check --dir <dir> --round advocates`. Do the same with `--round
+  rebuttal`, and for the `judge` stage with `--round judge`. Each round checks the earlier replies
+  again. Exit 1 names the error and the refused reply file; exit 2 is a missing or unreadable file,
+  or a symbolic link among them. When several advocates propose the same option, `brief --round
+  judge` also writes `debate-unshown-notes.json` and one line of `run-record.jsonl` in `<dir>`.
+  The command reserves no call: reserve and close each call with `models-ledger`, as
+  above. An empty `calls` list means no question is open: mark `debate` and `judge` `skipped`.
 - Card writing: the writer gets `request.json` (its options and their ids), `classification.json`,
   `edges.json`, `evidence.json`, the judge replies, the part of `refs/roles/judge.md` above "## Comparison", and
   `templates/card.json`. An open card keeps every option the request gave, under the request's id;
diff --git a/tests/review/decide/test_debate_command.py b/tests/review/decide/test_debate_command.py
new file mode 100644
index 000000000..f5c84e417
--- /dev/null
+++ b/tests/review/decide/test_debate_command.py
@@ -0,0 +1,341 @@
+"""`review decide debate`: the brief files of each round and the check of their replies.
+
+No model is called: the test writes the replies the seats would have given. Invented text only.
+"""
+
+from __future__ import annotations
+
+import json
+from pathlib import Path
+
+import pytest
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+from superclaude.cli.review.decide.pipeline import claims, debate
+from superclaude.cli.review.decide.pipeline import resolve as rs
+
+MODELS = {
+    "judge": "qwen4-max",
+    "verify": "gpt-6-luna",
+    "advchg": "muse-ember-1.1",
+    "advmin": "grok-4.7",
+    "advauth": "kimi-k3",
+}
+
+
+def decision(n: int) -> dict:
+    return {
+        "id": f"d{n}",
+        "title": f"Synthetic choice {n}",
+        "question": f"Which colour should synthetic shed {n} be?",
+        "options": [{"id": "o1", "text": "Red"}, {"id": "o2", "text": "Blue"}],
+        "source_refs": [],
+    }
+
+
+def make_run(tmp_path: Path, count: int = 1, still_open: int | None = None) -> Path:
+    """A run folder with `count` questions, the first `still_open` of them open."""
+    run_dir = tmp_path / "run"
+    run_dir.mkdir()
+    still_open = count if still_open is None else still_open
+    files = {
+        "request.json": {
+            "schema": "decide-request/1",
+            "run_id": "20261223T100000Z-synthetic",
+            "output_dir": str(run_dir),
+            "repo": "IronbellyOrg/IronClaude",
+            "config": "standard",
+            "decisions": [decision(n) for n in range(1, count + 1)],
+        },
+        "classification.json": {
+            "items": [
+                {"id": f"d{n}", "class": "OPEN" if n <= still_open else "DECIDED"}
+                for n in range(1, count + 1)
+            ]
+        },
+        "evidence.json": {
+            "entries": [
+                {
+                    "id": "e1",
+                    "source": "/invented/record.md",
+                    "quotation": "The invented shed gets a green door.",
+                    "questions": ["d1"],
+                    "label": "Agent-accepted default",
+                }
+            ]
+        },
+        "panel-resolution.json": {
+            "reviewers": [{"slot_id": s, "model": m} for s, m in MODELS.items()]
+        },
+    }
+    for name, value in files.items():
+        (run_dir / name).write_text(json.dumps(value), encoding="utf-8")
+    return run_dir
+
+
+def cli(run_dir: Path, action: str, round_: str):
+    args = ["review", "decide", "debate", action, "--dir", str(run_dir)]
+    return CliRunner().invoke(main, [*args, "--round", round_])
+
+
+def calls_of(run_dir: Path, round_: str) -> list[dict]:
+    out = cli(run_dir, "brief", round_)
+    assert out.exit_code == 0, out.output
+    return json.loads(out.stdout.splitlines()[-1])["calls"]
+
+
+def cards_of(call: dict) -> list[str]:
+    """The question ids a brief holds, read from its `## Questions` block."""
+    brief = Path(call["brief_path"]).read_text(encoding="utf-8")
+    block = brief.split("## Questions\n\n```json\n", 1)[1].split("\n```", 1)[0]
+    return [q["id"] for q in json.loads(block)]
+
+
+def answer_advocates(calls: list[dict]) -> None:
+    for call in calls:
+        rows = [
+            {
+                "card": card,
+                "option": {"name": f"{call['slot']} way", "description": "Invented."},
+                "cost": "small",
+                "assumptions": [],
+                "objection": f"The other ways cost {call['slot']} a day.",
+            }
+            for card in cards_of(call)
+        ]
+        Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))
+
+
+def answer_rebuttals(calls: list[dict]) -> None:
+    for call in calls:
+        rows = [{"card": c, "answer": "It costs less."} for c in cards_of(call)]
+        Path(call["reply_path"]).write_text(json.dumps({"cards": rows}))
+
+
+def judge_rows(call: dict) -> list[dict]:
+    brief = Path(call["brief_path"]).read_text(encoding="utf-8")
+    block = brief.split("## Proposed options\n\n```json\n", 1)[1].split("\n```", 1)[0]
+    rows = []
+    for card in cards_of(call):
+        options = [p["option"] for p in json.loads(block) if p["card"] == card]
+        pick = options[0]["id"]
+        rows.append(
+            {
+                "card": card,
+                "options": options,
+                "pick": pick,
+                "reason": [
+                    {"over": o["id"], "criterion": "cost"}
+                    for o in options
+                    if o["id"] != pick
+                ],
+                "comparison": [
+                    {"option": o["id"], **dict.fromkeys(debate.CRITERIA, "noted")}
+                    for o in options
+                ],
+            }
+        )
+    return rows
+
+
+def through_rebuttal(run_dir: Path) -> list[dict]:
+    """Answer the first two rounds and return the judge's calls."""
+    answer_advocates(calls_of(run_dir, "advocates"))
+    answer_rebuttals(calls_of(run_dir, "rebuttal"))
+    return calls_of(run_dir, "judge")
+
+
+# ---- valid input ----
+
+
+def test_each_round_writes_its_briefs_and_checks_its_replies(tmp_path):
+    run_dir = make_run(tmp_path)
+    first = calls_of(run_dir, "advocates")
+    assert [c["slot"] for c in first] == ["advchg", "advmin", "advauth"]
+    assert set(first[0]) == {
+        "slot",
+        "agent",
+        "requested_model",
+        "brief_path",
+        "reply_path",
+    }
+    for call in first:
+        assert call["requested_model"] == MODELS[call["slot"]]
+        assert call["agent"] == rs.seat_agent(MODELS[call["slot"]])
+        assert Path(call["brief_path"]).parent == run_dir / "debate"
+        assert "green door" in Path(call["brief_path"]).read_text()
+    answer_advocates(first)
+    assert cli(run_dir, "check", "advocates").exit_code == 0
+    second = calls_of(run_dir, "rebuttal")
+    assert "## Objections" in Path(second[0]["brief_path"]).read_text()
+    answer_rebuttals(second)
+    assert cli(run_dir, "check", "rebuttal").exit_code == 0
+    (judge,) = calls_of(run_dir, "judge")
+    assert (judge["slot"], judge["requested_model"]) == ("judge", MODELS["judge"])
+    rows = judge_rows(judge)
+    Path(judge["reply_path"]).write_text(json.dumps({"cards": rows}))
+    out = cli(run_dir, "check", "judge")
+    assert out.exit_code == 0, out.output
+    assert json.loads(out.stdout) == {"round": "judge", "checked": 1}
+    # the command reserves no call and keeps no checked copy of a reply
+    kept = sorted(p.name for p in run_dir.iterdir())
+    assert kept == sorted(
+        ["debate", "request.json", "classification.json", "evidence.json"]
+        + ["panel-resolution.json"]
+    )
+    assert len(list((run_dir / "debate").iterdir())) == 14
+    # the reply's fields are ones the claim check knows as card fields
+    for field in ("options.name", "options.description", "comparison.cost"):
+        assert field in claims.PROSE_FIELDS
+
+
+def test_six_open_questions_make_two_batches(tmp_path):
+    run_dir = make_run(tmp_path, count=6)
+    first = calls_of(run_dir, "advocates")
+    assert len(first) == 6
+    assert [len(cards_of(c)) for c in first] == [5, 5, 5, 1, 1, 1]
+    judges = through_rebuttal(run_dir)
+    assert [cards_of(c) for c in judges] == [["d1", "d2", "d3", "d4", "d5"], ["d6"]]
+    for call in judges:
+        Path(call["reply_path"]).write_text(json.dumps({"cards": judge_rows(call)}))
+    out = cli(run_dir, "check", "judge")
+    assert out.exit_code == 0, out.output
+    assert json.loads(out.stdout)["checked"] == 2
+
+
+def test_only_the_open_questions_are_debated(tmp_path):
+    run_dir = make_run(tmp_path, count=3, still_open=1)
+    assert {tuple(cards_of(c)) for c in calls_of(run_dir, "advocates")} == {("d1",)}
+
+
+@pytest.mark.parametrize("round_", debate.ROUNDS)
+def test_no_open_question_gives_no_call_and_exit_0(tmp_path, round_):
+    run_dir = make_run(tmp_path, count=2, still_open=0)
+    (run_dir / "panel-resolution.json").unlink()  # nothing else is needed
+    assert calls_of(run_dir, round_) == []
+    out = cli(run_dir, "check", round_)
+    assert out.exit_code == 0 and json.loads(out.stdout)["checked"] == 0
+    assert not (run_dir / "debate").exists()
+
+
+# ---- a refused reply ----
+
+
+def test_a_refused_reply_exits_1_with_its_named_error(tmp_path):
+    run_dir = make_run(tmp_path)
+    first = calls_of(run_dir, "advocates")
+    answer_advocates(first)
+    Path(first[1]["reply_path"]).write_text("no JSON here")
+    for action, round_ in (("check", "advocates"), ("brief", "rebuttal")):
+        out = cli(run_dir, action, round_)
+        assert out.exit_code == 1 and "E-BAD-REPLY" in out.output
+        assert first[1]["reply_path"] in out.output  # which reply to ask for again
+    assert not list((run_dir / "debate").glob("rebuttal-*"))
+
+
+def test_a_reply_or_run_file_that_is_not_text_or_json_exits_2(tmp_path):
+    run_dir = make_run(tmp_path)
+    first = calls_of(run_dir, "advocates")
+    answer_advocates(first)
+    Path(first[0]["reply_path"]).write_bytes(b"\xff\xfe not text")
+    out = cli(run_dir, "check", "advocates")
+    assert out.exit_code == 2 and "cannot read" in out.output
+    assert "Traceback" not in out.output and out.exception.code == 2
+
+
+def test_the_notes_the_judge_is_not_shown_are_kept_in_the_run_folder(tmp_path):
+    run_dir = make_run(tmp_path)
+    first = calls_of(run_dir, "advocates")
+    for call in first:  # one option from all three, with different notes
+        row = {
+            "card": "d1",
+            "option": {"name": "Same way", "description": "Invented."},
+            "cost": f"the cost {call['slot']} sees",
+            "assumptions": [],
+            "objection": "The other ways take a day.",
+        }
+        Path(call["reply_path"]).write_text(json.dumps({"cards": [row]}))
+    answer_rebuttals(calls_of(run_dir, "rebuttal"))
+    calls_of(run_dir, "judge")
+    assert len(json.loads((run_dir / debate.UNSHOWN).read_text())) == 2
+    assert (run_dir / debate.RUN_RECORD).read_text() == debate.UNSHOWN_LINE + "\n"
+    (run_dir / debate.UNSHOWN).write_text("{")
+    out = cli(run_dir, "brief", "judge")
+    assert out.exit_code == 2 and out.exception.code == 2
+
+
+def test_a_judge_reply_that_drops_an_option_exits_1(tmp_path):
+    run_dir = make_run(tmp_path)
+    (judge,) = through_rebuttal(run_dir)
+    rows = judge_rows(judge)
+    rows[0]["options"] = rows[0]["options"][:1]
+    Path(judge["reply_path"]).write_text(json.dumps({"cards": rows}))
+    out = cli(run_dir, "check", "judge")
+    assert out.exit_code == 1 and "E-BAD-REPLY" in out.output
+
+
+# ---- bad input, a missing file, a link ----
+
+
+@pytest.mark.parametrize(
+    "name",
+    ["request.json", "classification.json", "evidence.json", "panel-resolution.json"],
+)
+def test_a_missing_or_unreadable_input_file_exits_2(tmp_path, name):
+    run_dir = make_run(tmp_path)
+    (run_dir / name).unlink()
+    assert cli(run_dir, "brief", "advocates").exit_code == 2
+    (run_dir / name).write_text("{")
+    assert cli(run_dir, "brief", "advocates").exit_code == 2
+    assert not (run_dir / "debate").exists()
+
+
+def test_a_missing_reply_or_run_folder_or_slot_exits_2(tmp_path):
+    run_dir = make_run(tmp_path)
+    assert cli(tmp_path / "nowhere", "brief", "advocates").exit_code == 2
+    calls_of(run_dir, "advocates")
+    out = cli(run_dir, "check", "advocates")
+    assert out.exit_code == 2 and "cannot read" in out.output
+    assert cli(run_dir, "brief", "judge").exit_code == 2
+    short = {"reviewers": [{"slot_id": "judge", "model": "qwen4-max"}]}
+    (run_dir / "panel-resolution.json").write_text(json.dumps(short))
+    out = cli(run_dir, "brief", "advocates")
+    assert out.exit_code == 2 and "E-SEAT-MISSING" in out.output
+
+
+def test_a_class_for_an_id_the_request_lacks_exits_2(tmp_path):
+    run_dir = make_run(tmp_path)
+    items = {"items": [{"id": "d9", "class": "OPEN"}]}
+    (run_dir / "classification.json").write_text(json.dumps(items))
+    assert cli(run_dir, "brief", "advocates").exit_code == 2
+
+
+def test_a_symbolic_link_among_the_files_is_refused(tmp_path):
+    run_dir = make_run(tmp_path)
+    outside = tmp_path / "outside"
+    outside.mkdir()
+    (run_dir / "debate").symlink_to(outside)
+    assert cli(run_dir, "brief", "advocates").exit_code == 2
+    assert list(outside.iterdir()) == []
+    (run_dir / "debate").unlink()
+    first = calls_of(run_dir, "advocates")
+    answer_advocates(first)
+    reply = Path(first[0]["reply_path"])
+    (outside / "reply.json").write_text(reply.read_text())
+    reply.unlink()
+    reply.symlink_to(outside / "reply.json")
+    assert cli(run_dir, "check", "advocates").exit_code == 2
+    reply.unlink()
+    answer_advocates(first)
+    evidence = run_dir / "evidence.json"
+    (outside / "evidence.json").write_text(evidence.read_text())
+    evidence.unlink()
+    evidence.symlink_to(outside / "evidence.json")
+    assert cli(run_dir, "check", "advocates").exit_code == 2
+
+
+def test_a_bad_round_or_action_is_a_usage_error(tmp_path):
+    run_dir = make_run(tmp_path)
+    assert cli(run_dir, "brief", "closing").exit_code == 2
+    assert cli(run_dir, "write", "advocates").exit_code == 2
diff --git a/tests/review/decide/test_subcommand_registry.py b/tests/review/decide/test_subcommand_registry.py
index 0a3b37cd2..2f126e0c6 100644
--- a/tests/review/decide/test_subcommand_registry.py
+++ b/tests/review/decide/test_subcommand_registry.py
@@ -1,4 +1,5 @@
-"""`superclaude review decide` registers the fourteen plan 2 subcommands (Task 2).
+"""`superclaude review decide` registers the fourteen plan 2 subcommands (Task 2) and the
+commands issue 1720 added.
 
 The test never requires a name to still be a stub (M03): a task that builds one replaces the
 function in its own module and edits neither `commands.py` nor this file.
@@ -29,6 +30,7 @@ NEW_NAMES = (
     "shadow-tally",
     "models-ledger",
     "quick-run",
+    "debate",  # issue 1720
 )
 PLAN_1_NAMES = ("intake", "finalize", "eval")
 NOT_REGISTERED = (
@@ -44,8 +46,8 @@ def run(*args: str):
     return CliRunner().invoke(main, ["review", "decide", *args])
 
 
-def test_there_are_fourteen_new_names():
-    assert len(NEW_NAMES) == 14 == len(set(NEW_NAMES))
+def test_there_are_fifteen_new_names():
+    assert len(NEW_NAMES) == 15 == len(set(NEW_NAMES))
     assert [entry[0] for entry in _NEW_COMMANDS] == list(NEW_NAMES)
 
 

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/cli/review/decide/pipeline/debate.py b/src/superclaude/cli/review/decide/pipeline/debate.py
index 885a27e3f..b2a9595bd 100644
--- a/src/superclaude/cli/review/decide/pipeline/debate.py
+++ b/src/superclaude/cli/review/decide/pipeline/debate.py
@@ -470,22 +470,25 @@ def _calls(
 def _replies(
     run_dir: Path, round_: str, groups: list[list[dict[str, Any]]], earlier: dict
 ) -> dict[str, list[dict[str, Any]]]:
-    """`{slot: checked rows}` of a round. A missing reply file is bad input; a reply the
-    round's validator refuses is a `DebateError`."""
+    """`{slot: checked rows}` of a round. A reply file that is missing or is not text is bad
+    input; a reply the round's validator refuses is a `DebateError` that ends with the file."""
     rows: dict[str, list[dict[str, Any]]] = {}
     for call in _calls(run_dir, round_, groups):
         path = Path(call["reply_path"])
         _refuse_links(path)
         try:
             text = path.read_text(encoding="utf-8")
-        except OSError as exc:
+        except (OSError, UnicodeDecodeError) as exc:
             raise lg.BadInput(f"cannot read {path}: {exc}") from None
-        if round_ == "advocates":
-            checked = validate_advocate(text, call["cards"])
-        elif round_ == "rebuttal":
-            checked = validate_rebuttal(text, call["cards"])
-        else:
-            checked = validate_judge(text, call["cards"], earlier)
+        try:
+            if round_ == "advocates":
+                checked = validate_advocate(text, call["cards"])
+            elif round_ == "rebuttal":
+                checked = validate_rebuttal(text, call["cards"])
+            else:
+                checked = validate_judge(text, call["cards"], earlier)
+        except DebateError as exc:
+            raise DebateError(f"{exc} (reply file {path})") from None
         rows.setdefault(call["slot"], []).extend(checked)
     return rows
 
@@ -527,8 +530,10 @@ def debate_main(args: list[str]) -> None:
     """`debate brief|check --dir <run folder> --round advocates|rebuttal|judge`.
 
     Reads `request.json`, `classification.json`, `evidence.json` and `panel-resolution.json` of
-    the run folder and works in its `debate/` folder. It reserves no model call. Exit 0; 1 when
-    a reply is refused, with its named error; 2 for bad input, a missing file or a symbolic
+    the run folder and writes its briefs in the `debate/` folder; `brief --round judge` also
+    keeps the notes the judge is not shown in the run folder (`_keep_unshown`). It reserves no
+    model call. Exit 0; 1 when a reply is refused, with its named error and the reply file; 2
+    for bad input, a missing file, a file that cannot be read as text or JSON, or a symbolic
     link among the files."""
     parser = argparse.ArgumentParser(
         prog="superclaude review decide debate", allow_abbrev=False
@@ -544,7 +549,8 @@ def debate_main(args: list[str]) -> None:
     except DebateError as exc:
         print(exc, file=sys.stderr)
         sys.exit(1)
-    except (lg.BadInput, Refused, OSError, KeyError, TypeError) as exc:
+    # ValueError: a run file that is not text or not JSON (a `DebateError` is caught above)
+    except (lg.BadInput, Refused, OSError, KeyError, TypeError, ValueError) as exc:
         print(f"bad input: {exc}", file=sys.stderr)
         sys.exit(2)
     sys.exit(0)
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index 775297104..a438e921e 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -59,8 +59,10 @@ stage's files before the next stage starts. All files sit in the request's `outp
   the source rule of the decide skill, then the brief file's text), write the reply unchanged to
   `reply_path`, then run `debate check --dir <dir> --round advocates`. Do the same with `--round
   rebuttal`, and for the `judge` stage with `--round judge`. Each round checks the earlier replies
-  again. Exit 1 names the refused reply; exit 2 is a missing or unreadable file, or a symbolic link
-  among them. The command reserves no call: reserve and close each call with `models-ledger`, as
+  again. Exit 1 names the error and the refused reply file; exit 2 is a missing or unreadable file,
+  or a symbolic link among them. When several advocates propose the same option, `brief --round
+  judge` also writes `debate-unshown-notes.json` and one line of `run-record.jsonl` in `<dir>`.
+  The command reserves no call: reserve and close each call with `models-ledger`, as
   above. An empty `calls` list means no question is open: mark `debate` and `judge` `skipped`.
 - Card writing: the writer gets `request.json` (its options and their ids), `classification.json`,
   `edges.json`, `evidence.json`, the judge replies, the part of `refs/roles/judge.md` above "## Comparison", and
diff --git a/tests/review/decide/test_debate_command.py b/tests/review/decide/test_debate_command.py
index 72ba3c2a3..f5c84e417 100644
--- a/tests/review/decide/test_debate_command.py
+++ b/tests/review/decide/test_debate_command.py
@@ -230,9 +230,41 @@ def test_a_refused_reply_exits_1_with_its_named_error(tmp_path):
     for action, round_ in (("check", "advocates"), ("brief", "rebuttal")):
         out = cli(run_dir, action, round_)
         assert out.exit_code == 1 and "E-BAD-REPLY" in out.output
+        assert first[1]["reply_path"] in out.output  # which reply to ask for again
     assert not list((run_dir / "debate").glob("rebuttal-*"))
 
 
+def test_a_reply_or_run_file_that_is_not_text_or_json_exits_2(tmp_path):
+    run_dir = make_run(tmp_path)
+    first = calls_of(run_dir, "advocates")
+    answer_advocates(first)
+    Path(first[0]["reply_path"]).write_bytes(b"\xff\xfe not text")
+    out = cli(run_dir, "check", "advocates")
+    assert out.exit_code == 2 and "cannot read" in out.output
+    assert "Traceback" not in out.output and out.exception.code == 2
+
+
+def test_the_notes_the_judge_is_not_shown_are_kept_in_the_run_folder(tmp_path):
+    run_dir = make_run(tmp_path)
+    first = calls_of(run_dir, "advocates")
+    for call in first:  # one option from all three, with different notes
+        row = {
+            "card": "d1",
+            "option": {"name": "Same way", "description": "Invented."},
+            "cost": f"the cost {call['slot']} sees",
+            "assumptions": [],
+            "objection": "The other ways take a day.",
+        }
+        Path(call["reply_path"]).write_text(json.dumps({"cards": [row]}))
+    answer_rebuttals(calls_of(run_dir, "rebuttal"))
+    calls_of(run_dir, "judge")
+    assert len(json.loads((run_dir / debate.UNSHOWN).read_text())) == 2
+    assert (run_dir / debate.RUN_RECORD).read_text() == debate.UNSHOWN_LINE + "\n"
+    (run_dir / debate.UNSHOWN).write_text("{")
+    out = cli(run_dir, "brief", "judge")
+    assert out.exit_code == 2 and out.exception.code == 2
+
+
 def test_a_judge_reply_that_drops_an_option_exits_1(tmp_path):
     run_dir = make_run(tmp_path)
     (judge,) = through_rebuttal(run_dir)

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B1 ac=T4.AC1 at=src/superclaude/cli/review/decide/pipeline/debate.py:480 anchor="1 when a reply is refused (with its named error)" chk=y,n,n,n family=uncaught-valueerror fix=catch ValueError (UnicodeDecodeError) beside OSError at debate.py:481 and treat it as a refused reply (exit 1, E-BAD-REPLY) or bad input (exit 2); add one test with a non-UTF-8 reply file covers="Exit 0 on success, 1 when a reply is refused (with its named error), 2 on bad input or a missing file" first=A1 origin=new: a reply file that is not valid UTF-8 raises UnicodeDecodeError, which neither debate.py:481 (OSError only) nor debate.py:544-547 catches; probe gave a traceback and exit 1 with no named error, and stages.md:62 says an unreadable file is exit 2. Same family: a corrupt debate-unshown-notes.json makes `brief --round judge` end with an uncaught JSONDecodeError from debate.py:232.
F1.2 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:62 anchor=src/superclaude/cli/review/decide/pipeline/debate.py:160 chk=n,y,n,n family=exit1-message fix=put the slot or reply path in the DebateError raised from _replies (wrap the validator call at debate.py:483-488), or reword stages.md to "names the error" first=A1 origin=new: stages.md says "Exit 1 names the refused reply", but the message is only "E-BAD-REPLY: advocate output: ..." (probe output: "E-BAD-REPLY: advocate output: Expecting value: line 1 column 1 (char 0)"); with three advocate seats per batch it does not say which reply file to redo.
Saved-probe re-check hit locations (may be empty): src/superclaude/cli/review/decide/pipeline/debate.py:232, :235 and :480; src/superclaude/skills/sc-decide-protocol/refs/stages.md:62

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
