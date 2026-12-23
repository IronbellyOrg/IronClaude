f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b
Review one task for spec compliance.

Task brief: ## Task 19: Build recording, run assembly, the version guard and the collision report

Depends on: Task 5, Task 6, Task 15, Task 16, Task 17, Task 18

Builds from: `.dev/issues/917/spec/decide-spec.md` sections 9 and 11 ("Contract", "Version guard", "Long runs"); `./source.md` sections 5 (S9) and 7 (B1 answered, option a); `.dev/issues/917/spec/contract.md` sections 4 and 5; `.dev/issues/917/owner-direction-20261217-addendum-2.md` row 6. Create `src/superclaude/cli/review/decide/pipeline/record.py`, `run.py` and `collision.py`, finish `src/superclaude/skills/sc-decide-protocol/refs/stages.md` (one row per stage with inputs, outputs, gate id and agent), and replace the `contract`, `answer` and `record-plan` stubs. `run.py` holds the stage order, the call cap, `max_parallel`, the stage timeout with a background state file for a stage over 120 seconds, the digests of the rubric, the stage table, the card template, the legend parser and the agent files, resume that refuses a run whose digests differ, and the states READY, PARTIAL, EMPTY and AWAITING_OWNER. `contract` prints the schema strings, the module version and the minimum CLI version. `collision.py` reports "independence unknown" when `models.jsonl` shows two roles served by one model or an unknown served model, and records every overlap in `models.jsonl`; as the owner answered B1 option (a) "for now", the grader, the reader and the collector (the gate instruments) are exempt from the collision warning while their overlap is still written to `models.jsonl`, and every other overlap is reported. Edit the section 6 note of `.dev/issues/917/spec/decide-spec.md` with a revision line that records the exemption and names issue 1438 as the follow-up that may replace it.

Covers: REQ-917004, REQ-917005, REQ-917006

Acceptance criteria:
- T19.AC1: A changed rubric file, stage table or agent file makes resume refuse the run; a schema mismatch exits 22 with a named error; the `contract` output carries the schema strings and the minimum CLI version (a test), and the version-guard text of Task 7 is the one the skill prints for an older CLI.
- T19.AC2: A `models.jsonl` with one served model for two seats gives "independence unknown" and no independence pass; a deep run whose grader and judge are on the same model is exempt from the warning but the overlap is present in `models.jsonl` (a test for each); a seat that collides with another seat is reported.
- T19.AC3: `answer` re-enters only the cards the answer names in `edges.json`, `record-plan` rejects an edit for an unanswered card, and a card that used its two repairs gets exactly one more after an owner answer; each has a test.
- T19.AC4: The write-set test of Task 8 is extended in this task's own test file to a stubbed standard run.
- Start state: none, reads no runtime id at start: src/superclaude/cli/review/decide/commands.py:99

Notes for this task: (1) The diff also holds a small change the coordinator ordered for the earlier card task after this task's start: the refusal message about an unlabelled percentage and the matching sentence in refs/roles/judge.md, spec and test. It is in scope and not part of this task's criteria. (2) Requirements carried from earlier tasks: the run writes a {"stage", "context"} line per stage for the claim check; refs/stages.md has rows for the pack, render and blind-read stages; the blind reader gets reader/<id>.md and a person sees views/<id>.md; the card writer is given the shared part of refs/roles/judge.md. (3) Choices made where the plan and spec are silent are listed in the diff's docstrings: a pick the request did not offer gives a failed row; AWAITING_OWNER needs a reply route; default call cap 9 per decision with a floor of 45; overlaps are a field on the call rows of models.jsonl.
(4) The coordinator approved, on 2026-12-23, Task 19 editing `contract.py` despite the plan's single-writer line ("keep the change in contract.py; one shared result writer is better than two. The approval covers Task 19 only"), with conditions: the writer applies its checks to rows of the full pipeline too (an ok row without a pick is allowed only when its class is not OPEN or the request gave no options, and an unknown option is refused unless the pipeline added that option itself); the existing tests of v0 and the quick routes pass without being edited; all other blocking faults of the first review are fixed; contract.py is final before the lock of study 2. That approval is in force: the edit of contract.py is not a finding.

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
Start sha: f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T19/diff-2-1.diff (it is `git diff` of the start snapshot tree f5f936b3c3246aa627f8ce1bfb36cbbc1fa0d55b against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/issues/917/spec/contract.md b/.dev/issues/917/spec/contract.md
index dbbc9fda8..5edb30052 100644
--- a/.dev/issues/917/spec/contract.md
+++ b/.dev/issues/917/spec/contract.md
@@ -80,7 +80,7 @@ The eval compares configurations, and a configuration may be the v0 baseline wit
 | `id` | yes | The request's decision id |
 | `class` | yes | `DECIDED`, `LOCKED`, `MOVED` or `OPEN`; v0 always writes `OPEN` |
 | `status` | yes | `ok`, `BLOCKED` or `failed`. A row BLOCKED because the call cap stopped the run carries `pick_option_id: null`, `pick_text: ""` and the reason (`cap reached`) in `rationale`, like a failed row |
-| `pick_option_id` | yes | The chosen option's id, or `null` when the request gave no options or when `status` is `failed` (amended 2026-12-17, Track A round 3: a failed row never carries an invented pick) |
+| `pick_option_id` | yes | The chosen option's id, or `null` when the request gave no options or when `status` is `failed` (amended 2026-12-17, Track A round 3: a failed row never carries an invented pick) **[rev 2026-12-23]** Also `null` on an `ok` row whose `class` is not `OPEN`: nothing is recommended. |
 | `pick_text` | yes | The chosen option in words, one sentence; the empty string when `status` is `failed` |
 | `confidence_level` | no | `high`, `moderate` or `low`; labelled uncalibrated like every confidence (spec section 2) |
 | `rationale` | yes | Why this pick, in plain English, at most 150 words; for the pipeline the card's `beats_each_rival` condensed |
diff --git a/src/superclaude/cli/review/decide/contract.py b/src/superclaude/cli/review/decide/contract.py
index 67b6b8ae5..e1f8bff48 100644
--- a/src/superclaude/cli/review/decide/contract.py
+++ b/src/superclaude/cli/review/decide/contract.py
@@ -450,6 +450,30 @@ def _blocked_row(row_id: str, cause: str) -> dict[str, Any]:
     }
 
 
+def _graded_problems(
+    request: Any, graded: list[dict[str, Any]], added: dict[str, set[str]]
+) -> list[str]:
+    """Problems with rows the full pipeline built itself, under the same pick rules as a graded
+    reply. `added` holds, by decision id, the option ids the pipeline added to the request's."""
+    problems = [p for row in graded for p in validate_row(row)]
+    decisions = request["decisions"]
+    if [r.get("id") for r in graded] != [d["id"] for d in decisions]:
+        return [*problems, "one row for each decision, in the order of the request"]
+    for decision, row in zip(decisions, graded):
+        asked = {o["id"] for o in decision.get("options") or []}
+        where, pick = f"row {row.get('id')}", row.get("pick_option_id")
+        status = row.get("status")
+        if status != "ok":
+            if pick is not None:
+                problems.append(f"{where}: only an ok row has a pick")
+        elif pick is None:
+            if asked and row.get("class") == "OPEN":
+                problems.append(f"{where}: an OPEN row with options needs a pick")
+        elif pick not in asked | added.get(decision["id"], set()):
+            problems.append(f"{where}: option id not in the request and not added")
+    return problems
+
+
 def _build(
     path: Path,
     request: Any,
@@ -463,6 +487,7 @@ def _build(
     blocked: dict[str, str] | None = None,
     calls: dict[str, Any] | None = None,
     graded: list[dict[str, Any]] | None = None,
+    added: dict[str, set[str]] | None = None,
     awaiting: bool = False,
 ) -> tuple[int, dict[str, Any] | None, list[str]]:
     """(exit code, result object or None, error lines). Touches no file."""
@@ -496,9 +521,7 @@ def _build(
     if needs_pack and pack_path is None:
         problems.append(f"config {config!r} writes a pack, so pack_path is required")
     if graded is not None:
-        problems += [p for row in graded for p in validate_row(row)]
-        if [r.get("id") for r in graded] != [d["id"] for d in request["decisions"]]:
-            problems.append("one row for each decision, in the order of the request")
+        problems += _graded_problems(request, graded, added or {})
     if problems:
         return EXIT_USAGE, None, problems
     if not request["decisions"]:
@@ -584,6 +607,7 @@ def write_result(
     blocked: dict[str, str] | None = None,
     calls: dict[str, Any] | None = None,
     graded: list[dict[str, Any]] | None = None,
+    added: dict[str, set[str]] | None = None,
     awaiting: bool = False,
 ) -> int:
     """Check the reply rows, write result.json atomically, return the exit code.
@@ -611,6 +635,7 @@ def write_result(
         blocked=blocked,
         calls=calls,
         graded=graded,
+        added=added,
         awaiting=awaiting,
     )
     for line in errors:
diff --git a/src/superclaude/cli/review/decide/pipeline/cards.py b/src/superclaude/cli/review/decide/pipeline/cards.py
index 2b3bdb13e..145a8db3a 100644
--- a/src/superclaude/cli/review/decide/pipeline/cards.py
+++ b/src/superclaude/cli/review/decide/pipeline/cards.py
@@ -475,6 +475,11 @@ def uncovered(
     return [str(d["id"]) for d in request["decisions"] if d["id"] not in covered]
 
 
+def stopped(missing: list[str], checks: dict[str, Any]) -> list[str]:
+    """The decisions with no card that the run gave up on, such as at the call cap."""
+    return [d for d in missing if checks.get(d, {}).get("state") == "blocked"]
+
+
 def load(run_dir: Path) -> tuple[list[tuple[Path, dict[str, Any], str]], dict, dict]:
     """The card files, what `checks.json` holds for them, and the evidence entries by id."""
     rows = claims._load(run_dir, evidence.EVIDENCE_FILE, "entries", [])
@@ -489,7 +494,9 @@ def pack(run_dir: Path) -> tuple[str, dict[str, str], list[tuple[str, str]]]:
     """Gates every card that is not BLOCKED and records the outcome in `checks.json`."""
     cards, checks, entries = load(run_dir)
     ids = {card["id"] for _, card, _ in cards}
-    missing = uncovered(run_dir, cards)
+    uncarded = uncovered(run_dir, cards)
+    blocked = stopped(uncarded, checks)
+    missing = [d for d in uncarded if d not in blocked]
     problems = {d: [(f"decision {d}: it has no card", "")] for d in missing}
     for _, card, digest in cards:
         held = checks.get(card["id"], {})
@@ -513,6 +520,7 @@ def pack(run_dir: Path) -> tuple[str, dict[str, str], list[tuple[str, str]]]:
         for _, card, digest in cards
     }
     claims._write(run_dir / claims.CHECKS_FILE, {"cards": checks})
+    states.update(dict.fromkeys(blocked, "BLOCKED"))
     open_problems = [
         line
         for card, lines in problems.items()
diff --git a/src/superclaude/cli/review/decide/pipeline/render.py b/src/superclaude/cli/review/decide/pipeline/render.py
index 99691e76a..ce5ee5c77 100644
--- a/src/superclaude/cli/review/decide/pipeline/render.py
+++ b/src/superclaude/cli/review/decide/pipeline/render.py
@@ -176,7 +176,9 @@ def render(run_dir: Path) -> Path:
     `reader/<id>.md` is the card alone, the blind reader's input. `views/<id>.md` is what a person
     sees: a card that has not passed says so first, with its defects."""
     loaded, checks, entries = cards.load(run_dir)
-    missing = cards.uncovered(run_dir, loaded)
+    uncarded = cards.uncovered(run_dir, loaded)
+    blocked = cards.stopped(uncarded, checks)
+    missing = [d for d in uncarded if d not in blocked]
     states = {
         card["id"]: cards.card_state(checks.get(card["id"], {}), digest)
         for _, card, digest in loaded
@@ -195,8 +197,17 @@ def render(run_dir: Path) -> Path:
         ((card, digest) for _, card, digest in loaded),
         key=lambda row: states[row[0]["id"]] != "BLOCKED",
     )
-    out = [f"# Decision pack: {cards.delivery(states, missing)}", "", NOT_APPROVAL, ""]
+    delivered = {**states, **dict.fromkeys(blocked, "BLOCKED")}
+    out = [
+        f"# Decision pack: {cards.delivery(delivered, missing)}",
+        "",
+        NOT_APPROVAL,
+        "",
+    ]
     out += [f"Decision {cards.safe(d)} has no card." for d in missing]
+    for d in blocked:
+        why = "; ".join(cards.safe(x) for x in checks[d].get("defects") or [])
+        out.append(f"**BLOCKED: decision {cards.safe(d)} has no card.** {why}")
     if ordered:
         out += ["| Card | Question | Status | State |", "|---|---|---|---|"]
         for card, _ in ordered:
@@ -205,7 +216,7 @@ def render(run_dir: Path) -> Path:
                 f"| {_cell(shown.get('id'))} | {_cell(shown.get('question'))} "
                 f"| {_cell(shown.get('class'))} | {states[card['id']]} |"
             )
-    elif not missing:
+    elif not uncarded:
         out.append("No decisions were supplied.")
     for card, digest in ordered:
         card_id, held = card["id"], checks.get(card["id"], {})
diff --git a/src/superclaude/cli/review/decide/pipeline/run.py b/src/superclaude/cli/review/decide/pipeline/run.py
index 4c03ba385..dd86bfec0 100644
--- a/src/superclaude/cli/review/decide/pipeline/run.py
+++ b/src/superclaude/cli/review/decide/pipeline/run.py
@@ -216,19 +216,12 @@ def _card_row(
         row.update(pick_option_id=None, pick_text="", rationale=why)
         return {**row, "card_path": str(path.resolve())}
     names = {o["id"]: o["name"] for o in card["options"]}
-    asked = {o["id"] for o in decision.get("options") or []}
-    if asked and pick["option_id"] not in asked:
-        # the row cannot name an option the request did not give
-        row.update(status="failed", pick_option_id=None, pick_text="")
-        row["rationale"] = (
-            "the card recommends an option the request did not give; read the card"
-        )
-        return {**row, "card_path": str(path.resolve())}
     words = " ".join(
         f"Over {names[r['over']]}: {r['why']}" for r in pick["beats_each_rival"]
     ).split()
+    # the pipeline may add options (contract section 2); with none asked, the id is null
     row.update(
-        pick_option_id=pick["option_id"] if asked else None,
+        pick_option_id=pick["option_id"] if decision.get("options") else None,
         pick_text=names[pick["option_id"]],
         confidence_level=pick["confidence_level"],
         rationale=" ".join(words[: contract.MAX_RATIONALE_WORDS]),
@@ -242,6 +235,12 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
     request = _request(run_dir)
     out, models_path = run_dir / "result.json", run_dir / models.MODELS
     claims._refuse_links(out, models_path)
+    given = len(record.answers(run_dir))
+    if out.exists() and given > state.get("answers_at_finish", 0):
+        if lg.read_json(out).get("state") == "AWAITING_OWNER":
+            aside = run_dir / f"result.awaiting-{given}.json"
+            claims._refuse_links(aside)
+            out.rename(aside)
     if not models_path.exists():
         models_path.write_text("", encoding="utf-8")
     cap = state["call_cap"]
@@ -258,7 +257,14 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
         for _, card, digest in loaded:
             held = checks.get(card["id"], {})
             if cards.card_state(held, digest) not in ("passed", "BLOCKED"):
-                checks[card["id"]] = {**held, "state": "blocked", "defects": [CAP]}
+                checks[card["id"]] = {
+                    **held,
+                    "state": "blocked",
+                    "defects": [CAP],
+                    "defects_sha256": digest,
+                }
+        for rid in cards.uncovered(run_dir, loaded):
+            checks[rid] = {"state": "blocked", "defects": [CAP]}
         claims._block_dependents(run_dir, checks)
         claims._write(run_dir / claims.CHECKS_FILE, {"cards": checks})
     if not request["decisions"]:
@@ -274,6 +280,7 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
             calls=calls,
         )
     graded: list[dict[str, Any]] = []
+    added: dict[str, set[str]] = {}  # the option ids the pipeline added, by decision
     unfinished: list[str] = []
     waiting = False
     answered = {a["card"] for a in record.answers(run_dir)}
@@ -287,8 +294,8 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
             ),
             None,
         )
-        held = checks.get(found[1]["id"], {}) if found else {}
-        card_state = cards.card_state(held, found[2]) if found else "open"
+        held = checks.get(found[1]["id"] if found else rid, {})
+        card_state = cards.card_state(held, found[2] if found else "")
         if card_state == "BLOCKED":
             if held.get("blocked_by"):
                 cause = f"it depends on the blocked card {held['blocked_by']}"
@@ -299,6 +306,8 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
             graded.append(contract._blocked_row(rid, cause))
         elif card_state == "passed" and not cards.gate(found[1], ids, entries):
             graded.append(_card_row(decision, found[1], found[0]))
+            asked = {o["id"] for o in decision.get("options") or []}
+            added[rid] = {o["id"] for o in cards._rows(found[1], "options")} - asked
             waiting |= found[1]["class"] == "OPEN" and found[1]["id"] not in answered
         elif len(held_calls) >= cap:
             graded.append(contract._blocked_row(rid, CAP))
@@ -309,6 +318,8 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
             claims.EXIT_REPAIR,
             "E-NOT-FINISHED: no card has passed for " + ", ".join(unfinished),
         )
+    state["answers_at_finish"] = given
+    claims._write(run_dir / STATE_FILE, state)
     render.render(run_dir)
     independence = collision.report(run_dir)
     extra.update(
@@ -328,6 +339,7 @@ def finish(run_dir: Path, state: dict[str, Any]) -> int:
         extra=extra,
         calls=calls,
         graded=graded,
+        added=added,
         # someone can answer: the run waits for the owner while an open card has no answer
         awaiting=waiting
         and origin.get("reply_route") in ("dispatch-reply", "person-only"),
diff --git a/src/superclaude/skills/sc-decide-protocol/refs/stages.md b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
index 86fa4464b..ec115b4f6 100644
--- a/src/superclaude/skills/sc-decide-protocol/refs/stages.md
+++ b/src/superclaude/skills/sc-decide-protocol/refs/stages.md
@@ -12,7 +12,7 @@ stage's files before the next stage starts. All files sit in the request's `outp
 | debate | the open questions, `evidence.json` | the advocate replies and rebuttals | the reply formats of `refs/roles/advocate.md` | the panel's advocate seats |
 | judge | the replies, the evidence | the comparison and picks | the reply format of `refs/roles/judge.md` | the panel's `judge` seat |
 | sensitivity | the draft picks and premises | the flip rows | the reply format of `refs/roles/judge.md` | the panel's `judge` seat |
-| cards | the judge replies, `templates/card.json` | `cards/<id>.json` | none (`pack` checks them) | the panel's `judge` seat |
+| cards | the judge replies, `templates/card.json`, `answers.json` after an owner answer | `cards/<id>.json` | none (`pack` checks them) | the panel's `judge` seat |
 | verify | the cards, `evidence.json` with `snapshots/`, `edges.json`, `run-record.jsonl` | `claims.json`, `checks.json` | `claims` | the panel's `verify` seat, in a context that ran no earlier stage; `run-record.jsonl` names each stage's context in a `{"stage", "context"}` line |
 | pack | the cards, `checks.json` | `checks.json` | `pack` | the session |
 | render | the cards, `checks.json` | `reader/<id>.md`, `views/<id>.md`, `pack.md` | `render` | the session |
@@ -37,8 +37,11 @@ stage's files before the next stage starts. All files sit in the request's `outp
 - The blind reader gets `reader/<id>.md` alone. A person sees `views/<id>.md`, one card at a time.
 - A card the gate or the blind read sends back is rewritten and goes through `verify`, `pack`,
   `render` and the blind read again.
-- An owner answer: `answer --dir <dir> --answer <file>`, then the stages from `verify` on for the
-  cards it names as `reentered`. `record-plan --dir <dir> --edits <file>` writes the plan; nothing
+- An owner answer: `answer --dir <dir> --answer <file>`. Each card it names as `reentered` starts
+  again at the earliest stage the answer affects: `classify` when it changes the question's class,
+  then `classify`'s dependency list, `sensitivity` when it changes a premise or its label, and in
+  every case `cards`, where the writer gets `answers.json` and rewrites the card, then `verify`
+  through `finish`. A waiting result is set aside and written anew. `record-plan --dir <dir> --edits <file>` writes the plan; nothing
   is written to GitHub.
 
 ## Classification brief
diff --git a/tests/review/decide/test_run.py b/tests/review/decide/test_run.py
index 3f3d88b06..435be90e7 100644
--- a/tests/review/decide/test_run.py
+++ b/tests/review/decide/test_run.py
@@ -433,17 +433,63 @@ def test_a_run_stopped_by_the_call_cap_is_partial(tmp_path):
     assert result["calls"] == {"used": 1, "cap": 1, "by_stage": {"blind-read": 1}}
     text = (out / "pack.md").read_text()
     assert "# Decision pack: PARTIAL" in text and "**BLOCKED: card d2.**" in text
+    assert "cap reached" in text and "earlier version" not in text
 
 
-def test_a_pick_the_request_did_not_give_is_not_reported_as_one(tmp_path):
+def test_an_option_the_pipeline_added_is_reported_as_the_pick(tmp_path):
     out = stubbed(tmp_path, "d1")
     data = json.loads((out / "request.json").read_text())
     data["decisions"][0]["options"] = [{"id": "o1", "text": "bare"}]
     (out / "request.json").write_text(json.dumps(data))
     passed(out)
-    assert contract_cli("--run", str(out), "--finish") == 20
+    assert contract_cli("--run", str(out), "--finish") == 0
     row = read(out, "result.json")["decisions"][0]
-    assert row["status"] == "failed" and row["pick_option_id"] is None
+    assert row["status"] == "ok" and row["pick_option_id"] == "o3"
+
+
+def test_an_answered_run_is_finished_again(tmp_path):
+    origin = {"kind": "worker", "reply_route": "person-only"}
+    out = stubbed(tmp_path, "d1", origin=origin)
+    passed(out)
+    assert contract_cli("--run", str(out), "--finish") == 0
+    assert read(out, "result.json")["state"] == "AWAITING_OWNER"
+    assert contract_cli("--run", str(out), "--finish") == 2  # nothing was answered
+    answer(out, said("d1"))
+    passed(out)
+    assert contract_cli("--run", str(out), "--finish") == 0
+    assert read(out, "result.json")["state"] == "READY"
+    assert read(out, "result.awaiting-1.json")["state"] == "AWAITING_OWNER"
+
+
+def test_a_decided_card_gives_an_ok_row_with_no_pick(tmp_path):
+    out = stubbed(tmp_path, "d1")
+    data = card(
+        "d1",
+        aliases=["d1"],
+        authority_labels=["Owner answer"],
+        premise_ids=["e1"],
+        premises=[{"id": "e1", "text": "Green it is.", "label": "Owner answer"}],
+        options="none: the question is closed",
+        pick="none: the question is closed",
+        flips="none: the question is closed",
+        answer_lines=["none: no answer is asked"],
+        **{"class": "DECIDED"},
+    )
+    write(out, data)
+    evidence = read(out, "evidence.json")
+    evidence["entries"][0]["label"] = "Owner answer"
+    (out / "evidence.json").write_text(json.dumps(evidence))
+    check_claims(out)
+    render.render(out)
+    reader, grader = replies(out, "d1", option_count=0)
+    assert blindread.score(out, "d1", reader, grader)["verdict"] == "PASS"
+    assert contract_cli("--run", str(out), "--finish") == 0
+    row = read(out, "result.json")["decisions"][0]
+    assert (row["class"], row["status"], row["pick_option_id"]) == (
+        "DECIDED",
+        "ok",
+        None,
+    )
 
 
 def test_a_run_with_no_decisions_is_empty(tmp_path):
@@ -453,3 +499,65 @@ def test_a_run_with_no_decisions_is_empty(tmp_path):
     assert contract_cli("--run", str(out), "--finish") == 21
     result = read(out, "result.json")
     assert result["state"] == "EMPTY" and result["pack_path"] is None
+
+
+def test_a_decision_the_cap_left_without_a_card_is_blocked_in_the_pack(tmp_path):
+    out = stubbed(tmp_path, "d1", "d2", call_cap=1)
+    (out / "cards/d2.json").unlink()
+    passed(out)
+    held = {"attempt_id": "a0001", "kind": "call", "stage": "blind-read"}
+    (out / "reservations.jsonl").write_text(json.dumps(held) + "\n")
+    assert contract_cli("--run", str(out), "--finish") == 20
+    text = (out / "pack.md").read_text()
+    assert "# Decision pack: PARTIAL" in text
+    assert "**BLOCKED: decision d2 has no card.** cap reached" in text
+
+
+@pytest.mark.parametrize(
+    "row,added,said",
+    [
+        ({}, set(), None),
+        ({"pick_option_id": None}, set(), "an OPEN row with options needs a pick"),
+        ({"pick_option_id": None, "class": "DECIDED"}, set(), None),
+        ({"pick_option_id": "opt-9"}, set(), "not in the request and not added"),
+        ({"pick_option_id": "opt-9"}, {"opt-9"}, None),
+        ({"status": "failed"}, set(), "only an ok row has a pick"),
+        ({"status": "BLOCKED", "pick_option_id": None}, set(), None),
+    ],
+)
+def test_the_result_writer_checks_the_rows_of_the_full_pipeline(
+    tmp_path, row, added, said, capsys
+):
+    request(tmp_path, "d1")
+    asked = json.loads((tmp_path / "request.json").read_text())
+    built = {"id": "d1", "class": "OPEN", "status": "ok", "pick_option_id": "o3"}
+    built.update(pick_text="Paint it green", rationale="Bare wood rots.")
+    built.update(row)
+    now = "2026-01-02T03:04:05Z"
+    code = contract.write_result(
+        tmp_path / "result.json",
+        asked,
+        None,
+        tmp_path / "models.jsonl",
+        now,
+        now,
+        pack_path=tmp_path / "pack.md",
+        graded=[built],
+        added={"d1": added},
+    )
+    if said is None:
+        assert code in (0, 20) and (tmp_path / "result.json").exists()
+    else:
+        assert code == 2 and said in capsys.readouterr().err
+        assert not (tmp_path / "result.json").exists()
+
+
+def test_a_request_with_no_options_needs_no_pick_id(tmp_path):
+    out = stubbed(tmp_path, "d1")
+    data = json.loads((out / "request.json").read_text())
+    del data["decisions"][0]["options"]
+    (out / "request.json").write_text(json.dumps(data))
+    passed(out)
+    assert contract_cli("--run", str(out), "--finish") == 0
+    row = read(out, "result.json")["decisions"][0]
+    assert row["pick_option_id"] is None and row["pick_text"] == "Paint it green"
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:320 anchor=src/superclaude/cli/review/decide/contract.py:478 chk=n,y,n,n family=owner-reentry fix=let finish set aside an earlier AWAITING_OWNER result once an answer is recorded, and test it first=A1 origin=new: the second finish is refused with 'result file already exists', so the result stays AWAITING_OWNER for good.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/contract.py:73 anchor="`commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only" chk=n,n,n,y family=single-writer fix=get the coordinator's approval and record it, or move the change out of contract.py first=A1 origin=new: the task edits contract.py, which the plan reserves for Tasks 1 and 2.
F1.3 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:216 anchor="`.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source" chk=n,n,n,y family=result-row fix=obey the contract for a card with no pick or amend it with a dated line, and test first=A1 origin=new: an ok row with options given has a null pick_option_id, which the contract allows only without options or on a failed row.
F1.4 sev=blocking trigger=B4 ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:219 anchor="`.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source" chk=n,n,n,y family=result-row fix=report the added option's id and name with status ok first=A1 origin=new: a pick of an option the pipeline added is reported as failed; the contract lets the pipeline add options.
F1.5 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:261 anchor=src/superclaude/cli/review/decide/pipeline/render.py:224 chk=n,y,n,n family=call-cap-delivery fix=set defects_sha256 when the cap blocks a card, and assert the banner first=A1 origin=new: a capped card is printed as 'found in an earlier version of the card', which is false.
F1.6 sev=blocking trigger=B2 ac=scope at=src/superclaude/cli/review/decide/pipeline/run.py:303 anchor=src/superclaude/cli/review/decide/pipeline/cards.py:463 chk=n,y,n,n family=call-cap-delivery fix=show decisions stopped by the cap as BLOCKED in the pack and head it PARTIAL first=A1 origin=new: result.json says PARTIAL while the pack says NOT_READY and 'has no card'.
F1.7 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-decide-protocol/refs/stages.md:40 anchor=.dev/issues/917/spec/decide-spec.md:330 chk=n,y,n,n family=owner-reentry fix=re-entry at the earliest affected stage, and give the card writer answers.json first=A1 origin=new: followed as written the unchanged card passes again without reflecting the answer.
Saved-probe re-check hit locations (may be empty): !=
"""Problems
"independence")
"independence",
("digests",
(graded,
+=
.dev/issues/917/spec/contract.md:52
.dev/issues/917/spec/contract.md:53
.dev/issues/917/spec/contract.md:82
.dev/issues/917/spec/contract.md:83
.dev/issues/917/spec/contract.md:84
.dev/issues/917/spec/contract.md:95
436:
453:def
454:
456:
458:
460:
462:
489:
491:
523:
524:
532:
550:
609:
611:
637:
639:
77:
=
None
[])
[d["id"]
[p
[r.get("id")
_grade(request,
_graded_problems(
_graded_problems(request,
a
added
as
awaiting
awaiting=awaiting,
built
d
decision,
decisions]
else
extras
for
full
graded
graded)
graded,
graded=graded,
graded]
if
in
is
itself,
key
not
or
p
pick
pipeline
problems
r
request
results,
row
rows
rows)
rules
same
src/superclaude/cli/review/decide/pipeline/cards.py:468
src/superclaude/cli/review/decide/pipeline/cards.py:497
src/superclaude/cli/review/decide/pipeline/cards.py:516
src/superclaude/cli/review/decide/pipeline/render.py:179
src/superclaude/cli/review/decide/pipeline/render.py:235
src/superclaude/cli/review/decide/pipeline/run.py:216
src/superclaude/cli/review/decide/pipeline/run.py:224
src/superclaude/cli/review/decide/pipeline/run.py:238
src/superclaude/cli/review/decide/pipeline/run.py:239
src/superclaude/cli/review/decide/pipeline/run.py:240
src/superclaude/cli/review/decide/pipeline/run.py:263
src/superclaude/cli/review/decide/pipeline/run.py:264
src/superclaude/cli/review/decide/pipeline/run.py:266
src/superclaude/cli/review/decide/pipeline/run.py:267
src/superclaude/cli/review/decide/pipeline/run.py:286
src/superclaude/cli/review/decide/pipeline/run.py:302
src/superclaude/cli/review/decide/pipeline/run.py:303
src/superclaude/cli/review/decide/pipeline/run.py:305
src/superclaude/cli/review/decide/pipeline/run.py:311
src/superclaude/cli/review/decide/pipeline/run.py:313
src/superclaude/cli/review/decide/pipeline/run.py:321
src/superclaude/cli/review/decide/pipeline/run.py:343
src/superclaude/cli/review/decide/pipeline/run.py:60
src/superclaude/cli/review/decide/pipeline/run.py:61
src/superclaude/cli/review/decide/pipeline/run.py:64
src/superclaude/skills/sc-decide-protocol/refs/stages.md:15
src/superclaude/skills/sc-decide-protocol/refs/stages.md:40
src/superclaude/skills/sc-decide-protocol/refs/stages.md:41
src/superclaude/skills/sc-decide-protocol/refs/stages.md:43
src/superclaude/skills/sc-decide-protocol/refs/stages.md:55
src/superclaude/skills/sc-decide-protocol/refs/stages.md:58
the
under
validate_row(row)]
with
zip(decisions,
{})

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
