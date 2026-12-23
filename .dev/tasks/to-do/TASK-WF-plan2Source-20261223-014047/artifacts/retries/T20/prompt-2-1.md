e537d98106c9a86cb115eddba01d9986de90a7ac
Review one task for spec compliance.

Task brief: ## Task 20: Write the pipeline test suite of spec section 12

Depends on: Task 19

Builds from: `.dev/issues/917/spec/decide-spec.md` section 12 (items 1 to 13, 15 and 16) and section 11 ("Long runs"). Create `tests/skills/test_decide_pipeline_suite.py` and its fixtures in `tests/skills/decide/fixtures/` with the hash manifest: the converted exemplar replay and the counterexample as invented equivalents, field deletion, forged-authority mutations, reader and render mutations, owner-answer re-entry, the 40-card partial pack, served-model collision, boundaries (0, 1 and 40 decisions), recording and resume, contract and version guard, the exit-code collision test (20, 21 and 22 against the codes other tools use), owner answer through the CLI, the engine-edit guard, and the tools-free reader. The 40-card live dry run is not written here; the stage-timeout and call-cap stop are tested with a fake clock.

Covers: REQ-917007

Acceptance criteria:
- T20.AC1: `uv run pytest tests/skills/test_decide_pipeline_suite.py -v` passes and each of the listed groups has at least one test that fails when its mutation is removed from the code under test (shown by a mutation case in the file).
- T20.AC2: The fixture manifest hashes every fixture; no fixture holds text copied from a private session file.
- T20.AC3: The exit-code collision test lists the codes it checks and fails when a new tool uses 20, 21 or 22 for a different meaning.

Notes for this task: (1) The diff may hold records under .dev/ that are not part of the task. (2) Spec section 12 item 14 (the 40-card live dry run) is excluded by the task text. The two writer bullets of item 10 (concurrent and overlapping edit) belong to a writer this plan does not build; `record-plan` writes a plan file only. (3) The suite reuses helpers of the other Decide test files on purpose. (4) For each group, the mutation case removes the protection and runs the same scenario, which must then fail.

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
Start sha: e537d98106c9a86cb115eddba01d9986de90a7ac
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T20/full-2-1.diff (it is `git diff` of the start snapshot tree e537d98106c9a86cb115eddba01d9986de90a7ac against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/decide/fixtures/counterexample.json b/tests/skills/decide/fixtures/counterexample.json
index ecc2d8427..f2c4cbb72 100644
--- a/tests/skills/decide/fixtures/counterexample.json
+++ b/tests/skills/decide/fixtures/counterexample.json
@@ -54,7 +54,8 @@
     "agent notes treated as the owner's": "premises[0]: no evidence entry and not labelled",
     "five choices in one question": "one answer must not accept several cards",
     "no tested change": "flips: missing or empty",
-    "no implications": "effects: missing or empty"
+    "no implications": "effects: missing or empty",
+    "the second agent note treated as the owner's": "premises[1]: no evidence entry and not labelled"
   },
   "unexplained": [
     "Q17",
diff --git a/tests/skills/decide/fixtures/manifest.json b/tests/skills/decide/fixtures/manifest.json
index 0757c7335..52dd06b42 100644
--- a/tests/skills/decide/fixtures/manifest.json
+++ b/tests/skills/decide/fixtures/manifest.json
@@ -1,5 +1,5 @@
 {
-  "counterexample.json": "1c7b52cfe98b504ce9914d95e6c2880230b4297c87814c301bd26d453fbdd7fe",
+  "counterexample.json": "92b1379621c9b3796b8d6a164333021c205caf60ec43ff5b1b2443170417ccb8",
   "exemplar-replay.json": "57cb8f073fda20cf25e5b85a9927b2872ba4493c8adcffc242da112c1101b000",
   "owner-chat.txt": "0a69f8451e87a681a2f69f14839b0df75c46a925f710b17faae3f23e83ec43e0",
   "record.md": "e19104baedc59f336bd2033de7817914e0647a9dd08e0150f70cc9618a5c67b9"
diff --git a/tests/skills/test_decide_pipeline_suite.py b/tests/skills/test_decide_pipeline_suite.py
index 32ee42e3f..bb0424fca 100644
--- a/tests/skills/test_decide_pipeline_suite.py
+++ b/tests/skills/test_decide_pipeline_suite.py
@@ -9,6 +9,7 @@ scenario, which must then fail. All material is invented.
 from __future__ import annotations
 
 import ast
+import copy
 import json
 import re
 import shutil
@@ -38,12 +39,14 @@ from superclaude.cli.review.decide.pipeline import (
 from tests.review import test_review_manifest as engine
 from tests.review.decide.test_cards import (
     SKILL,
+    TEMPLATE,
     card,
     check_claims,
     cli,
     entries,
     read,
     replies,
+    walk,
     write,
 )
 from tests.review.decide.test_run import model_row, models_file
@@ -264,13 +267,18 @@ def counterexample(out: Path, patch: pytest.MonkeyPatch) -> None:
 @group("field deletion", without(cards, "_shape", lambda *args: None))
 def field_deletion(out: Path, patch: pytest.MonkeyPatch) -> None:
     assert said_by_gate(card()) == ""
-    for key in cards.template():
-        for broken in (
-            {k: v for k, v in card().items() if k != key},
-            card(**{key: ""}),
-        ):
-            sentences = said_by_gate(broken)
-            assert re.search(rf"card \S*: .*\b{key}\b", sentences), (key, sentences)
+    for where in walk(TEMPLATE):  # every key, nested ones too
+        for empty in (None, ""):  # removed, then blank
+            broken = copy.deepcopy(card())
+            holder: Any = broken
+            for key in where[:-1]:
+                holder = holder[key]
+            if empty is None:
+                del holder[where[-1]]
+            else:
+                holder[where[-1]] = empty
+            said = f": {claims.name(where)}: missing or empty"
+            assert said in said_by_gate(broken), where
     data = card()
     del data["options"][0], data["pick"]["beats_each_rival"][0], data["answer_lines"][0]
     assert "no `do nothing` option" in said_by_gate(data)
@@ -307,9 +315,12 @@ def forged_authority(out: Path, patch: pytest.MonkeyPatch) -> None:
         premises=[{"id": "p1", "text": "One coat.", "label": "Owner answer"}],
     )
     folder = build(out / "forged", [claimed], quoted=[default])
-    assert "does not carry this label" in "\n".join(s for s, _ in cards.pack(folder)[2])
-    check_claims(folder, "contradicted")  # and the verifier sends it back
-    assert read(folder, "checks.json")["cards"]["d1"]["state"] == "repair"
+    check_claims(folder, "contradicted")  # the verifier sends it back
+    held = read(folder, "checks.json")["cards"]["d1"]
+    assert held["state"] == "repair" and held["contradicted"]
+    folder = build(out / "gated", [claimed], quoted=[default])  # and so does the script
+    found = "\n".join(sentence for sentence, _ in cards.pack(folder)[2])
+    assert "does not carry this label" in found
 
 
 # ---- 5. reader and render mutations ----
@@ -416,7 +427,8 @@ def forty_cards(out: Path, patch: pytest.MonkeyPatch) -> None:
     render.render(out)
     pack = (out / "pack.md").read_text()
     assert "PARTIAL" in pack.splitlines()[0]
-    assert pack.index("**BLOCKED: card d2.**") < pack.index("Card d3, revision")
+    for blocked in ("d1", "d2"):  # the blocked cards come first
+        assert pack.index(f"**BLOCKED: card {blocked}.**") < pack.index("Card d3, rev")
     assert len(list((out / "views").glob("*.md"))) == 40
 
 
@@ -522,7 +534,11 @@ def version_guard(out: Path, patch: pytest.MonkeyPatch) -> None:
     printed = json.loads(shown.output)
     assert printed["schemas"] == contract.SCHEMAS
     assert printed["module_version"] and printed["min_cli_version"]
-    assert cli(run.contract_main, "--expect-version", "2") == contract.EXIT_MISMATCH
+    wrong = CliRunner().invoke(
+        main, ["review", "decide", "contract", "--expect-version", "2"]
+    )
+    assert wrong.exit_code == contract.EXIT_MISMATCH
+    assert "E-SCHEMA-MISMATCH" in wrong.output
     assert TOO_OLD in (SKILL / "SKILL.md").read_text(encoding="utf-8")
     for number, name in enumerate(
         (
@@ -532,10 +548,13 @@ def version_guard(out: Path, patch: pytest.MonkeyPatch) -> None:
         )
     ):
         folder = build(out / f"run{number}", cards_of("d1"))
-        assert cli(run.contract_main, "--run", str(folder)) == 0
+        resume = ["review", "decide", "contract", "--run", str(folder)]
+        assert CliRunner().invoke(main, resume).exit_code == 0
         path = home / ".claude" / name
         path.write_text(path.read_text() + "\nOne more line.\n")
-        assert cli(run.contract_main, "--run", str(folder)) == contract.EXIT_MISMATCH
+        refused = CliRunner().invoke(main, resume)
+        assert refused.exit_code == contract.EXIT_MISMATCH
+        assert "E-DIGEST-MISMATCH" in refused.output
 
 
 # ---- 12. exit codes ----
@@ -546,20 +565,27 @@ def version_guard(out: Path, patch: pytest.MonkeyPatch) -> None:
 # uses 3, "a card was sent back" (plan task 7).
 OTHER_TOOLS = {3, 4, 5, 6, 7, 10, 11, 12, 75, 128, 130}
 DECIDE_ONLY = {20: "PARTIAL", 21: "EMPTY", 22: "mismatch"}
-SHELL_EXIT = re.compile(r"^\s*(?:.*[;&|]\s*)?exit (20|21|22)\b")
+SHELL_EXIT = re.compile(r"\bexit (20|21|22)\b")
 
 
-def _exit_values(tree: ast.AST):
-    """Constants that leave a process: exit calls and values of names that say exit."""
+def _exit_values(tree: ast.Module):
+    """What can leave a process: the arguments of exit calls, the values of names that say
+    exit or rc, and in a script that exits, what its functions return."""
+    exits = False
     for node in ast.walk(tree):
         if isinstance(node, ast.Call):
-            called = ast.unparse(node.func)
-            if called in ("sys.exit", "exit", "SystemExit", "ctx.exit", "os._exit"):
-                yield from node.args[:1]
+            called = ast.unparse(node.func).rsplit(".", 1)[-1]
+            if called in ("exit", "_exit", "Exit", "SystemExit"):
+                exits = True
+                yield from [*node.args, *(k.value for k in node.keywords)]
         elif isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value:
             targets = getattr(node, "targets", None) or [node.target]
-            if re.search(r"EXIT|_RC\b", " ".join(map(ast.unparse, targets))):
-                yield from ast.walk(node.value)
+            if re.search(r"(?i)exit|_rc\b", " ".join(map(ast.unparse, targets))):
+                yield node.value
+    if exits:
+        for node in ast.walk(tree):
+            if isinstance(node, ast.Return) and node.value:
+                yield node.value
 
 
 def exit_code_users(root: Path) -> list[str]:
@@ -571,15 +597,40 @@ def exit_code_users(root: Path) -> list[str]:
         text = path.read_text(encoding="utf-8")
         if path.suffix == ".sh":
             for number, line in enumerate(text.splitlines(), 1):
-                if hit := SHELL_EXIT.match(line):
+                if hit := SHELL_EXIT.search(line.split("#")[0]):
                     found.append(f"{path.name}:{number} {hit.group(1)}")
             continue
         for value in _exit_values(ast.parse(text)):
-            if isinstance(value, ast.Constant) and value.value in DECIDE_ONLY:
-                found.append(f"{path.name}:{value.lineno} {value.value}")
+            for part in ast.walk(value):
+                if isinstance(part, ast.Constant) and type(part.value) is int:
+                    if part.value in DECIDE_ONLY:
+                        found.append(f"{path.name}:{part.lineno} {part.value}")
     return found
 
 
+@pytest.mark.parametrize(
+    "name,text",
+    [
+        ("a.py", "import sys\nsys.exit(21)\n"),
+        ("a.py", "raise SystemExit(20)\n"),
+        ("a.py", "import click\nraise click.exceptions.Exit(21)\n"),
+        ("a.py", "import typer\nraise typer.Exit(code=20)\n"),
+        ("a.py", "import sys\nsys.exit(21 if x else 0)\n"),
+        ("a.py", "import sys\ndef main():\n    return 21\nsys.exit(main())\n"),
+        ("a.py", "exit_busy = 22\n"),
+        ("a.py", "EXIT_OK, EXIT_BUSY = 0, 22\n"),
+        ("a.sh", "exit 20\n"),
+        ("a.sh", "if x; then exit 20; fi\n"),
+        ("a.sh", "x || { exit 21; }\n"),
+        ("a.sh", "else exit 22\n"),
+        ("a.sh", "  *) exit 20 ;;\n"),
+    ],
+)
+def test_the_exit_code_scan_sees_each_form(tmp_path, name, text):
+    (tmp_path / name).write_text(text)
+    assert exit_code_users(tmp_path)
+
+
 def add_a_tool(patch: pytest.MonkeyPatch, tmp_path: Path) -> None:
     """The mutation: a new tool that uses 21 for something else."""
     (tmp_path / "newtool").mkdir()
@@ -601,7 +652,10 @@ def exit_codes(out: Path, patch: pytest.MonkeyPatch) -> None:
 # ---- 13. the owner's answer through the command line ----
 
 
-@group("owner answer through the CLI", without(claims, "REPAIRS", 3))
+@group(
+    "owner answer through the CLI",
+    without(record, "record_plan", lambda run_dir, data: 0),
+)
 def answer_through_the_cli(out: Path, patch: pytest.MonkeyPatch) -> None:
     origin = {"kind": "worker", "reply_route": "person-only"}
     build(out, cards_of("d1", "d2", "d3"), origin=origin)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T20.AC3 at=tests/skills/test_decide_pipeline_suite.py:557 anchor="fails when a new tool uses 20, 21 or 22 for a different meaning" chk=y,n,n,n family=exit-scan-gaps fix=see every form of exit and assert each first=A1 origin=new: the scan missed click and typer Exit, expressions, returned codes and most shell forms.
F1.2 sev=blocking trigger=B2 ac=scope at=tests/skills/test_decide_pipeline_suite.py:311 anchor=src/superclaude/cli/review/decide/pipeline/claims.py:202 chk=n,y,n,n family=vacuous-verifier-step fix=run the canned verifier before the script check first=A1 origin=new: the verifier step covered no claims.
F1.3 sev=blocking trigger=B4 ac=scope at=tests/skills/test_decide_pipeline_suite.py:267 anchor="Remove each required field in turn, or set it to an empty string" chk=n,n,n,y family=field-deletion-top-level-only fix=walk the template first=A1 origin=new: nested fields were never removed.
F1.4 sev=blocking trigger=B4 ac=scope at=tests/skills/test_decide_pipeline_suite.py:253 anchor="Q17 and Q9 treated as owner rulings" chk=n,n,n,y family=unasserted-spec-outcome fix=assert them first=A1 origin=new: three named outcomes were not asserted.
Saved-probe re-check hit locations (may be empty): python: _exit_values, exit_code_users, check_claims, walk in tests/skills/test_decide_pipeline_suite.py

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
