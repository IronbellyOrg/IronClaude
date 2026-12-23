8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 9: Write the Wave 5 body, the skill row and the allowed command row

Depends on: Task 8

Replace the placeholder body of `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md` with the built wave, at most 60 lines, heading `# Wave 5: Watch the worker`, the line `Template: templates/escalation.md`, and the words `issue 716` and `issue 1623` (the test needs a three-digit issue number). The body says, in plain bullets: the trigger is each `[ASK-RELAY] <ask id>` message of this wake and never the outstanding list or the old backlog; first show the relay to the person word for word as the worker contract already requires, then run `superclaude asks decide build <ask id>` and, when it refuses, stop there (the question goes to the person as today, with no draft); otherwise start one one-shot subagent (general-purpose) whose brief says to run `/sc:decide` on the printed `request.json` through the Skill tool and to return only the run folder path; then run `superclaude asks decide route <ask id> --run-dir <folder>`, adding `--live` only when the owner's own chat words allowing live answering are recorded word for word in the coordinator's run notes (until then every result is a draft: show it to the person labelled "a recommendation, not an owner decision"); on `answer` send `reply_text` with `orca orchestration reply --id <message id>`, where the message id is the id of the worker's `question` message as shown by `orca orchestration check`, and tell the person in one line; when that id is not known, send nothing and relay the ask to the person; on `escalate` give the person Decide's pick and rationale as a draft using `templates/escalation.md`; never answer a screen question, a Ruling, a grant row, a plan approval or a permission prompt; never run Decide twice for one ask id (`build` refuses it); a question of fact may instead be answered with `asks decide reply-text --kind fact` and a cited source; an owner answer that overrules a sent Decide answer is sent with `--kind owner`; neither a fact reply nor an owner reply needs the owner's live words, and only a Decide answer waits for them; whenever the coordinator shows the outstanding decisions it prints `superclaude asks decide sent --since <the time of its previous owner report, kept in its run notes>` right after them; the rule itself is the section "Routing a Decide result" of `docs/reference/decision-ledger.md`. Edit `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`: the wave 5 row (line 64) names the real commands (`superclaude asks decide build`, `route`, `reply-text`, `sent`, `orca orchestration reply`) in place of `superclaude coordinator answer-check` and `escalate`, which do not exist; add a row `orca orchestration reply` (Run by `coordinator`, Where `Wave 5 and refs/watch.md`, Condition `only after asks decide route --live printed answer, or for a fact or owner reply built by asks decide reply-text`) to the "Allowed Orca commands" table (line 76; the table allows at most 12 rows); and change the sentences that say only waves 0 and 9 are built (the description in the front matter and the paragraph at line 15) so they include wave 5. Edit `tests/skills/test_coordinator_protocol.py`: `BUILT_WAVES = {0, 5, 9}` and its comment (lines 27 and 28), and `test_twelve_allowed_rows_pass_and_a_thirteenth_fails` (lines 691 to 697) so it counts the rows of the real table and adds exactly enough rows to reach 12 and then one more, keeping its two assertions. Add `tests/skills/test_coordinator_decide_step.py`. Run `make sync-dev`; never stage `.claude/`.

Covers: REQ-1623001, REQ-1623002, REQ-1623003, REQ-1623004

Acceptance criteria:
- T9.AC1: `tests/skills/test_coordinator_protocol.py` (with its two edits), `tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_return_contract.py` and `tests/skills/test_coordinator_startup_contract.py` pass, including the exact-14 path count (no file is added), the ref length cap of 60 lines, the forbidden-text and write-verb checks of `check_refs`, and the allowed Orca command table check with three rows.
- T9.AC2: The new test fails when any one of these sentences is removed from `refs/watch.md`: the relay is shown to the person first; the trigger is a newly relayed ask and never the backlog; `--live` is added only after the owner's own words are recorded and every result is a draft before that, and only a Decide answer waits for those words, a fact or owner reply does not; a screen question, a Ruling, a grant row, a plan approval and a permission prompt are never answered; Decide is never run twice for one ask id; the sent answers are printed after the outstanding decisions with `--since`; the reply id is the id of the worker's `question` message as `check` shows it, and nothing is sent when that id is unknown.
- T9.AC3: `make verify-sync` passes after `make sync-dev`, and `git status --short` shows no path under `.claude/`.
- T9.AC4: Start state: none, launch path unchanged: src/superclaude/skills/sc-coordinator-protocol/SKILL.md:64
Global constraints: 

- Allowed files: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/`, `src/superclaude/skills/sc-coordinator-protocol/`, `src/superclaude/core/WORKER-CONTRACT.md`, `docs/reference/decision-ledger.md`, and tests under `tests/`. No file under `src/superclaude/cli/review/decide/` is edited. The diff is planned at under 1,200 changed lines. A task that finds it needs a file outside this list, a GitHub write, or a change to an existing test other than the four in-place edits named below makes no edit and ends with one `DECISION NEEDED:` line naming the file or test.
- Four in-place edits of existing tests are part of the plan and need no question: the `BUILT_WAVES` constant and its comment in `tests/skills/test_coordinator_protocol.py` (Task 9, the step issues 785 and 784 took for waves 0 and 9); the same file's `test_twelve_allowed_rows_pass_and_a_thirteenth_fails` (Task 9), which assumes the real table has 2 rows and must read its start count from the real table; and the two lists of `asks` command names in `tests/asks/test_asks.py` near line 1563 (Task 8). Any other existing assertion that fails is a stop, not an edit. Task 3 must keep `tests/asks/test_asks.py` lines 1247 to 1278 passing as they are.
- Decision adapter: there is one adapter, the `superclaude asks decide` group (subcommands `build`, `route`, `reply-text`, `sent`), and the plan-2 pair `superclaude review decide from-relay` and `reply-text` is not built. Reasons: the ledger stores a marker ask's question as one flattened line (no newlines), so a relay body cannot be parsed into options, while the ledger row plus the `classified` annotation of Task 2 can; the plan-2 tasks that the pair needs (its Tasks 1, 2 and 7) are not built; one group keeps the ledger code in `asks`.
- Decision v0 recording: a v0 result is recorded with `--pipeline standard --config v0`. The pipeline value is the `depth` that the v0 `result.json` carries (it defaults to `standard`), the config is the result's `config` (`v0`), and `PIPELINES` in `decision_record.py` is not changed, so no stored line and no older reader is affected.
- Decision runner: Decide runs in a one-shot subagent of the coordinator (the Agent tool, general-purpose type) that runs `/sc:decide <request.json>` through the Skill tool and returns only the run folder path. No Orca Task is started.
- Decision live gate (the first review's finding that live answering departs from the issue's "Start with shadow recording" and from the worker contract's rule that only the person settles a terminal ask, which every Dispatch ask also is because the ask format puts the `DECISION NEEDED:` line first): `superclaude asks decide route` prints `answer` only when it is called with `--live`. Without `--live` the result is `escalate` with reason `shadow_phase`, the route it would have given is recorded as `would_route`, and the coordinator shows the draft to the owner. The coordinator passes `--live` only after the owner's own chat words allow live answering, recorded word for word in its run notes. The final result file of the run raises that one owner question; nothing in this plan turns `--live` on. Every ask drafted in the shadow phase is recorded as decided, so `build` refuses it as `already_decided` and a later `route --live` on that folder is an `event_conflict`; once live answering is on, only asks first seen later can be answered by Decide, and the older ones stay with the person.
- Decision backlog guard: the `classified` annotation is written only when an ask is first ingested after this change, never backfilled. `asks decide build` refuses an ask with no `classified` category, so the 250 old open entries never reach Decide. A `classified` write that fails (a lock timeout) is not retried: the ask goes to the owner, and the failure is listed in the tick's `unwritten` summary.
- Decision worker confidence: the ask block has no confidence field for the asker's `Recommend:` line, so the worker side of a disagreement is always read as not high; every disagreement escalates until the ask format carries a confidence. The routing function still takes the worker confidence as an argument so the both-high path is tested.
- Decision screen rule: the sentences of `src/superclaude/core/WORKER-CONTRACT.md` that begin "The coordinator never answers an S14 ask by assumption" and "No order changes WC-3 and WC-13" are not edited. The S14 relay of every `[ASK-RELAY]` message to the person stays as written: the coordinator shows each relay to the person first, then runs Decide.
- Lifecycle of a Decide-answered Dispatch ask: it stays open in the ledger until the owner answers or withdraws it (a Dispatch ask's tool result never closes it). `superclaude asks decide sent` lists every open ask whose latest route is `answer`, plus every ask with a route `answer` line recorded at or after `--since`, so an answer is reported once the owner has seen it and never lost by closing early. The coordinator passes `--since` with the time of its previous owner report from its run notes.
- The escalation rule, written once here (Task 5 implements it, Task 11 copies it into the reference document, and a test keeps the two equal). The checks run in this order; the first that fires gives `escalate` with its token, and `answer` is given only when none fires and `--live` is set:
- `not_dispatch`: the ledger row's `kind` is not `dispatch`, or its `dispatch` field is empty (a marker, selection or file question is a screen question; a transcript-row Dispatch ask has no id to reply to).
- `no_category`: no `classified` annotation, or its category is not one of `fact`, `prior-answer`, `open-decision`, `high-stakes`, `owner-only`.
- `bad_quality`: the classified `quality` list holds a hard-fail id of the ask format (the set `_HARD` at `src/superclaude/cli/sweep/ask_format.py` line 95) or `unparsed`.
- `category_reserved`: the category is `high-stakes`, `owner-only` or `prior-answer`.
- `reserved_action`: the question line, an option label or an option effect contains one of these stems or phrases, matched case-insensitively with each entry word taken as a word stem (a text word that starts with it matches, so `merg` matches merge, merging and merged): ruling, plan approval, approv the plan, plan hash, grant, permiss, merg, push, publish, releas, delet, forc, paid run, instal, clos the issue. The matched word is printed so the list can be tuned; no hit rate is claimed.
- `multi_question`: the classified fields hold `multi_select: true`, or the quality list holds `multi_question`.
- `repeat`: another decision line of the same ask id, with a different `attempt`, has route `answer`, or another ask of the same worktree with the same normalised question text (lower case, spaces collapsed) has one. The line written by the same `pipeline`, `config` and `attempt` never counts.
- `no_result`: the run folder holds no readable `result.json`.
- `not_ready`: the result's `state` is not `READY`.
- `unknown_config`: the result's `config` is not `v0`.
- `row_failed`: the decision row's `status` is `failed` or `BLOCKED`.
- `no_pick`: `pick_option_id` is null or is not one of the request's option ids.
- `confidence_low`: `confidence_level` is not `high`; a missing level counts as low.
- `disagrees`: the asker's `Recommend:` label is not `none` and differs (case-insensitive) from Decide's pick label, unless both Decide's confidence and the worker's confidence are `high`.
- `shadow_phase`: every check above passed but `--live` was not given.
- `asks decide build` refuses, with no Decide run and no draft, for these tokens only: `unmatched` (no such ask id), `not_open` (the ask is answered or withdrawn), `already_decided` (the ask id already has any `decided` line), `no_category`, `bad_quality`, `multi_question`, `fewer_than_two_options`. A question of fact with fewer than two options is answered by the coordinator through `reply-text --kind fact`, not through Decide.
- A sent answer is labelled as a Decide recommendation and never as the owner's answer; a fact reply is labelled "Not an owner decision" (owner answer OD-2, `.dev/issues/917/owner-direction-20261217-addendum-2.md`, row 2: yes, on the condition that the receiving worker validates that the cited evidence exists and says what is claimed, with deterministic tool calls where possible). A reply built from the owner's recorded words quotes them verbatim with channel and date.
- Reuse of issue 917 plan 2 (the task package TASK-WF-mergedDesignSpec-20261217-222137): its Task 21 becomes Tasks 1 to 3 here, corrected against the code; its Task 22 becomes Tasks 4, 6 and 8; its Task 23 becomes Task 9, with the body in the existing `refs/watch.md` because a new `refs/relay-handling.md` would change the exact-14 path pin; its Task 24 becomes Tasks 6 and 10; its Tasks 25 to 27 (file questions, shadow recorder and table) are out of scope, because the ledger already holds the Decide result, its `would_route` and the owner's later answer, so a match rate can be computed later without a recorder.
- Out of scope: the panel pipeline and depths, the dashboard answer path, automatic permission approval, any change to the screen-question rule, and answering a Ruling, grant row, plan approval or permission prompt in any case.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; nothing under `.claude/` is ever staged. Tests use invented text only and run with `uv run pytest`. The regression gates are `make lint`, `make verify-sync` and `uv run pytest tests/`.
Start sha: 8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Diff against the start snapshot: 
```diff
diff --git a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
index e450563a1..5618810b3 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:coordinator-protocol
-description: "Behavioral protocol skeleton for /sc:coordinator: the long-running session of one project that plans work, starts one worker per Task and reads each worker's report. This version holds the layout (a file table, a table of numbered waves whose refs are read one at a time, three stub-first output templates) the built Wave 0, which loads the running Orca's own orchestration guide and stops if it cannot be read, and the built result block of Wave 9; the other wave bodies arrive with later items."
+description: "Behavioral protocol skeleton for /sc:coordinator: the long-running session of one project that plans work, starts one worker per Task and reads each worker's report. This version holds the layout (a file table, a table of numbered waves whose refs are read one at a time, three stub-first output templates) the built Wave 0, which loads the running Orca's own orchestration guide and stops if it cannot be read, the built Decide step of Wave 5, and the built result block of Wave 9; the other wave bodies arrive with later items."
 allowed-tools: Read, Write, Edit, Bash
 ---
 
@@ -12,7 +12,7 @@ mcp-servers: []
 
 # /sc:coordinator protocol
 
-The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation section that makes the session load this skill before any other output; the project `.claude/commands/sc/coordinator.md` copy serves a dev checkout. This skill fixes the layout of the coordinator's runtime workflow. Waves 0 and 9 are built (the guide loader, and the result block printed last); every other wave's body is left to a later item, and its ref says so in its own text.
+The command (`~/.claude/commands/sc/coordinator.md`) holds the Activation section that makes the session load this skill before any other output; the project `.claude/commands/sc/coordinator.md` copy serves a dev checkout. This skill fixes the layout of the coordinator's runtime workflow. Waves 0, 5 and 9 are built (the guide loader, the Decide step for relayed worker questions, and the result block printed last); every other wave's body is left to a later item, and its ref says so in its own text.
 
 `<skill base>` is the directory that holds this `SKILL.md` (`~/.claude/skills/sc-coordinator-protocol/` when installed; the project `.claude/skills/sc-coordinator-protocol/` copy in a dev checkout). Read other skill files from the installed copy first and from the project copy second.
 
@@ -61,7 +61,7 @@ Run the waves in order. Each ref is read only when the session reaches that wave
 | 2 | Start the worker | `refs/start-worker.md` | `orca orchestration worker-start`, `superclaude coordinator state` | none | the worker is running and its pending launch file is gone |
 | 3 | Plan approval | `refs/plan-approval.md` | `superclaude coordinator plan-check`, `state` | none | the plan passed review on disk and the worker is sent on (O1), a failed review runs the automatic fix cycle first, and the person's own answer is recorded only after a missing review or an escalation |
 | 4 | Hand the worker its chain | `refs/chain.md` | `superclaude coordinator plan-check` | none | the worker holds a chain that names the filed plan |
-| 5 | Watch the worker | `refs/watch.md` | `superclaude coordinator answer-check`, `escalate` | `templates/escalation.md` | every worker question is answered by rule or sits in a filed escalation |
+| 5 | Watch the worker | `refs/watch.md` | `superclaude asks decide build`, `route`, `reply-text`, `sent`, `orca orchestration reply` | `templates/escalation.md` | every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation |
 | 6 | Pull request | `refs/pull-request.md` | `/sc:pr-submit --monitor 3` in the worker's session or by the coordinator when the launch guard blocks it (O2, O3), `superclaude coordinator state` | none | the pull request is open and watched |
 | 7 | Merge gate | `refs/merge-gate.md` | `superclaude coordinator merge-gate`, `merge` | none | the gate output is shown and either the owner's own pull request meets the conditions of standing order O5, or the person's typed go for that one pull request is recorded |
 | 8 | Closeout and hand-back | `refs/closeout.md` | `/sc:closeout`, `superclaude coordinator audit`, `handback` | `templates/handoff.md` | closeout ran only under a go that names the close (or, on the owner's own pull requests, standing order O5) and every not-done issue is handed back for re-approval |
@@ -77,6 +77,7 @@ Every Orca command named anywhere in this skill folder (this file, `refs/`, `tem
 |---|---|---|---|
 | `orca skills get orchestration` | coordinator | Wave 0 and `scripts/load-guide.sh` | none |
 | `orca orchestration worker-start` | coordinator | Wave 2 and `refs/start-worker.md` | only after Wave 0 succeeded |
+| `orca orchestration reply` | coordinator | Wave 5 and `refs/watch.md` | only after `asks decide route --live` printed `answer`, or for a fact or owner reply built by `asks decide reply-text` |
 
 ## Stub-first output files
 
diff --git a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
index 5950328ff..2ade4cc0b 100644
--- a/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
+++ b/src/superclaude/skills/sc-coordinator-protocol/refs/watch.md
@@ -1,8 +1,22 @@
 # Wave 5: Watch the worker
 
-Scaffolding: this file is a placeholder. The wave body is owned by a later child of issue 716.
+Owner: issue 716 (the coordinator waves); the Decide step of this wave is issue 1623.
+Template: templates/escalation.md
+Commands: `superclaude asks decide build`, `route`, `reply-text`, `sent`, and `orca orchestration reply`.
+Ends when: every worker question is answered by rule, shown to the person with its draft, or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.
 
-Purpose: read the worker's reports and questions, answer by rule, and escalate to the person when no rule fits.
-Commands: `superclaude coordinator answer-check`, `superclaude coordinator escalate`, Orca's check and wait verbs of the orchestration family (SPEC FR-26, FR-37; verbs not built yet).
-Template: `templates/escalation.md`
-Ends when: every worker question is answered by rule or sits in a filed escalation; the coordinator answers none of the worker's permission prompts.
+Do this for each `[ASK-RELAY] <ask id>` message of this wake:
+
+- Trigger: the trigger is a newly relayed ask, never the outstanding list or the old backlog.
+- Show the relay to the person first, word for word, as the worker contract already requires.
+- Run `superclaude asks decide build <ask id>`. When it refuses, stop there: the question goes to the person as today, with no draft.
+- Otherwise start one one-shot subagent (general-purpose). Its brief: run `/sc:decide` on the printed `request.json` through the Skill tool and return only the run folder path.
+- Run `superclaude asks decide route <ask id> --run-dir <folder>`. Add `--live` only when the owner's own chat words that allow live answering are recorded word for word in your run notes. Until then every result is a draft: show it to the person labelled "a recommendation, not an owner decision".
+- On `answer`, send `reply_text` with `orca orchestration reply --id <message id>`. The reply id is the id of the worker's `question` message as `check` shows it. Tell the person in one line. When that id is not known, send nothing and relay the ask to the person.
+- On `escalate`, give the person Decide's pick and rationale as a draft, using `templates/escalation.md`.
+- Never answer a screen question, a Ruling, a grant row, a plan approval or a permission prompt.
+- Never run Decide twice for one ask id; `build` refuses it.
+- A question of fact may instead be answered with `superclaude asks decide reply-text --kind fact` and a cited source. An owner answer that overrules a sent Decide answer is sent with `--kind owner`.
+- Neither a fact reply nor an owner reply needs the owner's live words; only a Decide answer waits for them.
+- Whenever you show the outstanding decisions, print `superclaude asks decide sent --since <the time of your previous owner report, kept in your run notes>` right after them.
+- The rule itself is the section "Routing a Decide result" of `docs/reference/decision-ledger.md`.
diff --git a/tests/skills/test_coordinator_protocol.py b/tests/skills/test_coordinator_protocol.py
index 48caf1635..f265fa84f 100644
--- a/tests/skills/test_coordinator_protocol.py
+++ b/tests/skills/test_coordinator_protocol.py
@@ -24,8 +24,8 @@ WRITING_WAVES = {
 }
 WAVE_COUNT = 10
 MAX_REF_LINES = 25
-# Waves whose body is built (issue 785 built wave 0, issue 784 built the wave 9 result block); every other ref is a short scaffold.
-BUILT_WAVES = {0, 9}
+# Waves whose body is built (issue 785 built wave 0, issue 784 built the wave 9 result block, issue 1623 built the wave 5 Decide step); every other ref is a short scaffold.
+BUILT_WAVES = {0, 5, 9}
 MAX_BUILT_REF_LINES = 60
 MAX_SKILL_LINES = 200
 
@@ -689,10 +689,12 @@ def test_a_missing_allowed_table_fails_the_command_check(copy: Path) -> None:
 
 
 def test_twelve_allowed_rows_pass_and_a_thirteenth_fails(copy: Path) -> None:
-    # The real table has 2 rows: ten more distinct rows reach the cap of 12.
-    _add_rows(copy, WORKER_START_ROW, range(10))
+    # Count the rows of the real table: as many more distinct rows as it takes reach the cap of 12.
+    need = MAX_ALLOWED_ROWS - len(_allowed_commands(copy))
+    assert need >= 1
+    _add_rows(copy, WORKER_START_ROW, range(need))
     check_orca_commands(copy)
-    _add_rows(copy, _extra_row(9), range(10, 11))
+    _add_rows(copy, _extra_row(need - 1), range(need, need + 1))
     with pytest.raises(AssertionError, match="13 rows"):
         check_orca_commands(copy)
 

=== new untracked file tests/skills/test_coordinator_decide_step.py (full contents, line numbers added) ===
    1: """The built Wave 5 body of the coordinator skill: the Decide step (issue 1623, Task 9).
    2: 
    3: Static text checks. Each pinned sentence of ``refs/watch.md`` is one rule of the step, and the test
    4: fails when any one is removed.
    5: """
    6: 
    7: from __future__ import annotations
    8: 
    9: from pathlib import Path
   10: 
   11: import pytest
   12: 
   13: from tests.skills.test_coordinator_protocol import (
   14:     MAX_BUILT_REF_LINES,
   15:     SKILL_DIR,
   16:     _allowed_commands,
   17:     _skill_md,
   18:     _waves,
   19:     check_orca_commands,
   20:     check_refs,
   21: )
   22: 
   23: WATCH = SKILL_DIR / "refs" / "watch.md"
   24: 
   25: # name -> the exact words that carry the rule in refs/watch.md
   26: PINNED = {
   27:     "relay shown first": "Show the relay to the person first",
   28:     "trigger is a newly relayed ask": "the trigger is a newly relayed ask",
   29:     "never the backlog": "never the outstanding list or the old backlog",
   30:     "live only after the owner's words": "Add `--live` only when the owner's own chat words",
   31:     "draft before that": "Until then every result is a draft",
   32:     "only a Decide answer waits": "only a Decide answer waits for them",
   33:     "a fact or owner reply does not": "Neither a fact reply nor an owner reply needs the owner's live words",
   34:     "never answered": (
   35:         "Never answer a screen question, a Ruling, a grant row, a plan approval or a "
   36:         "permission prompt"
   37:     ),
   38:     "never twice": "Never run Decide twice for one ask id",
   39:     "sent after outstanding": "superclaude asks decide sent --since",
   40:     "right after the outstanding decisions": "right after them",
   41:     "reply id is the question message id": (
   42:         "The reply id is the id of the worker's `question` message as `check` shows it"
   43:     ),
   44:     "nothing sent when the id is unknown": "When that id is not known, send nothing",
   45: }
   46: 
   47: 
   48: def check_watch(text: str) -> None:
   49:     for name, words in PINNED.items():
   50:         assert words in text, f"refs/watch.md lacks: {name}"
   51: 
   52: 
   53: def test_the_built_wave_body_keeps_every_pinned_rule_and_the_shared_checks_pass():
   54:     text = WATCH.read_text(encoding="utf-8")
   55:     check_watch(text)
   56:     check_refs(
   57:         SKILL_DIR
   58:     )  # the 60-line cap, heading, owner, forbidden text, write verbs
   59:     check_orca_commands(SKILL_DIR)  # the one orca command of the body is in the table
   60:     lines = text.splitlines()
   61:     assert lines[0] == "# Wave 5: Watch the worker"
   62:     assert "Template: templates/escalation.md" in text
   63:     assert len(lines) <= MAX_BUILT_REF_LINES
   64:     assert "issue 716" in text and "issue 1623" in text
   65:     assert "Scaffolding" not in text
   66: 
   67: 
   68: @pytest.mark.parametrize("name", sorted(PINNED))
   69: def test_removing_one_pinned_sentence_fails_the_check(name: str):
   70:     text = WATCH.read_text(encoding="utf-8")
   71:     assert PINNED[name] in text
   72:     with pytest.raises(AssertionError, match="refs/watch.md lacks"):
   73:         check_watch(text.replace(PINNED[name], "", 1))
   74: 
   75: 
   76: def test_the_wave_row_names_the_real_commands_and_not_the_ones_that_do_not_exist():
   77:     row = next(r for r in _waves(SKILL_DIR) if r["wave"] == "5")
   78:     for word in (
   79:         "superclaude asks decide build",
   80:         "route",
   81:         "reply-text",
   82:         "sent",
   83:         "orca orchestration reply",
   84:     ):
   85:         assert word in row["commands"], word
   86:     assert "answer-check" not in row["commands"]
   87:     assert "coordinator escalate" not in row["commands"]
   88:     text = _skill_md(SKILL_DIR)
   89:     assert "superclaude coordinator answer-check" not in text
   90: 
   91: 
   92: def test_the_allowed_table_has_the_reply_row_with_its_condition():
   93:     rows = _allowed_commands(SKILL_DIR)
   94:     row = rows[("orchestration", "reply")]
   95:     assert row["run_by"] == "coordinator"
   96:     assert "refs/watch.md" in row["where"]
   97:     assert "--live" in row["condition"] and "fact or owner reply" in row["condition"]
   98:     assert len(rows) == 3  # worker-start, the loader's skills get, and reply
   99: 
  100: 
  101: def test_the_skill_says_wave_5_is_built_not_only_waves_0_and_9():
  102:     text = _skill_md(SKILL_DIR)
  103:     assert "Waves 0, 5 and 9 are built" in text
  104:     assert "Waves 0 and 9 are built" not in text
  105:     description = text.split("\n", 3)[2]
  106:     assert "Decide step of Wave 5" in description
  107: 
  108: 
  109: def test_the_body_never_names_a_command_that_publishes_or_answers_a_permission_prompt():
  110:     body = Path(WATCH).read_text(encoding="utf-8").lower()
  111:     assert "publish" not in body and "always allow" not in body
  112:     assert "approve a permission" not in body


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- Verification already run by the implementer: tests/skills/test_coordinator_protocol.py (with its two allowed in-place edits), test_coordinator_guide_load.py, test_coordinator_return_contract.py, test_coordinator_startup_contract.py and the new test pass (100 passed); `make sync-dev` then `make verify-sync` printed "All components in sync"; `git status --short` lists no path under the project `.claude/` folder (it is gitignored).
- The two edits of tests/skills/test_coordinator_protocol.py are the ones the plan's Constraints name (BUILT_WAVES and its comment; test_twelve_allowed_rows_pass_and_a_thirteenth_fails reads its start count from the real table).
- Dependents: tests/skills/test_coordinator_protocol.py's checkers (check_refs, check_orca_commands, check_text_rules, check_codes) read refs/watch.md and SKILL.md; the file table still has 14 paths (no file was added).
- Task 8's commands (`superclaude asks decide build|route|reply-text|sent`) exist and are the ones the wave body names; `docs/reference/decision-ledger.md` (the section "Routing a Decide result") is written by Task 11, which is later in this plan.


Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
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
