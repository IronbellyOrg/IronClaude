8f6e5411d2cf922a5803f3579e8fcd9c7ef58f40
Review one task for spec compliance.

Task brief: 
## Task 1: Add the `[coordinator` prefix to the sweep's injected-text list

Edit the tuple `MACHINE_PREFIXES` in `src/superclaude/cli/sweep/asks.py` (lines 38 to 46; `_INJECTED_PREFIXES` at line 50 is an alias of it and `tests/sweep/test_asks.py` line 2493 pins `MACHINE_PREFIXES is _INJECTED_PREFIXES`, so add the member to the tuple and never rebind either name) so that a user record whose text starts with `[coordinator` is not a person's reply and cannot close a screen question. `_is_human_reply` (same file, line 83) reads the tuple. `src/superclaude/cli/asks/decision_match.py` builds its own tuple (line 29) from the sweep tuple plus `[ASK-RELAY]`, `[SWEEP-CHANGE]` and `[COORD-TYPED]`, so the new member reaches it with no code change; update the comment above it (lines 27 and 28, "the detector's six injected prefixes") to say seven. The separate tuple `_MACHINE_PREFIXES` in `src/superclaude/cli/review/decide/eval/harvest.py` reads historic transcripts and is left alone. Add `tests/sweep/test_coordinator_prefix.py`.

Covers: REQ-1623003

Acceptance criteria:
- T1.AC1: A new test builds a transcript with a marker ask followed by a user record that starts with `[coordinator]` and shows the ask is still reported as pending by `detect_asks`; the same test with a plain person's reply shows the ask closed.
- T1.AC2: `tests/sweep/test_asks.py` (including the alias-identity test near line 2493), `tests/asks/test_decision_matching.py` (lines 208 to 213, which require the detector tuple to be a subset of the matcher tuple) and `tests/asks/test_decision_authority.py` keep passing, so every parametrized prefix test now also covers the new member.
- T1.AC3: The comment in `decision_match.py` no longer says six.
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
diff --git a/src/superclaude/cli/asks/decision_match.py b/src/superclaude/cli/asks/decision_match.py
index 5513fc25b..90e59990d 100644
--- a/src/superclaude/cli/asks/decision_match.py
+++ b/src/superclaude/cli/asks/decision_match.py
@@ -24,7 +24,7 @@ from typing import Any
 from superclaude.cli.sweep.asks import MACHINE_PREFIXES as _DETECTOR_PREFIXES
 from superclaude.cli.sweep.asks import NUDGES
 
-# One constant of machine markers: the detector's six injected prefixes plus the three texts this
+# One constant of machine markers: the detector's seven injected prefixes plus the three texts this
 # system sends itself. A record whose stripped text starts with a member is automated.
 MACHINE_PREFIXES: tuple[str, ...] = (
     *_DETECTOR_PREFIXES,
diff --git a/src/superclaude/cli/sweep/asks.py b/src/superclaude/cli/sweep/asks.py
index 2eaff5f96..faf080e93 100644
--- a/src/superclaude/cli/sweep/asks.py
+++ b/src/superclaude/cli/sweep/asks.py
@@ -43,6 +43,7 @@ MACHINE_PREFIXES = (
     "Stop hook feedback",
     "[Request interrupted",
     "Caveat:",
+    "[coordinator",
 )
 # A bare nudge does not answer a question.
 NUDGES = frozenset({"continue", "go on", "keep going", "status", "?"})

=== new untracked file tests/sweep/test_coordinator_prefix.py (full contents, line numbers added) ===
    1: """A user record that starts with ``[coordinator`` is injected text, not a person's reply (issue 1623)."""
    2: 
    3: from __future__ import annotations
    4: 
    5: import json
    6: from pathlib import Path
    7: 
    8: import pytest
    9: 
   10: from superclaude.cli.sweep import asks as asks_module
   11: from superclaude.cli.sweep.probes import read_transcript_tail
   12: 
   13: SID = "99999999-2222-3333-4444-555555555555"
   14: _n = 0
   15: 
   16: 
   17: def _text(kind: str, text: str, ts: str = "2026-12-02T10:00:00.000Z") -> dict:
   18:     global _n
   19:     _n += 1
   20:     return {
   21:         "type": kind,
   22:         "uuid": f"uuid-coord-{_n:04d}",
   23:         "sessionId": SID,
   24:         "timestamp": ts,
   25:         "message": {"role": kind, "content": [{"type": "text", "text": text}]},
   26:     }
   27: 
   28: 
   29: def _tail(tmp_path: Path, records: list[dict]):
   30:     path = tmp_path / f"{SID}.jsonl"
   31:     path.write_text("\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8")
   32:     return read_transcript_tail(path)
   33: 
   34: 
   35: def test_the_coordinator_prefix_is_a_machine_prefix_and_the_alias_is_the_same_tuple():
   36:     assert "[coordinator" in asks_module.MACHINE_PREFIXES
   37:     assert asks_module.MACHINE_PREFIXES is asks_module._INJECTED_PREFIXES
   38: 
   39: 
   40: @pytest.mark.parametrize(
   41:     "injected",
   42:     ["[coordinator] hello", "[coordinator note] the sweep ran", "[coordinator:relay] text"],
   43: )
   44: def test_a_coordinator_record_does_not_close_a_marker_ask(tmp_path, injected):
   45:     ask = _text("assistant", "DECISION NEEDED: ship it?")
   46:     tail = _tail(tmp_path, [ask, _text("user", injected)])
   47:     assert [a.kind for a in tail.asks] == ["marker"]
   48: 
   49: 
   50: def test_a_persons_reply_closes_the_same_ask(tmp_path):
   51:     ask = _text("assistant", "DECISION NEEDED: ship it?")
   52:     assert _tail(tmp_path, [ask, _text("user", "yes, ship it")]).asks == ()
   53: 
   54: 
   55: def test_the_decision_matcher_tuple_still_contains_every_detector_prefix():
   56:     from superclaude.cli.asks import decision_match
   57: 
   58:     assert set(asks_module.MACHINE_PREFIXES) <= set(decision_match.MACHINE_PREFIXES)
   59:     assert "[coordinator" in decision_match.MACHINE_PREFIXES


```

Codegraph context
index_state: fresh
checked_at: 2026-12-22T18:10:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1623
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1623
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents not in the diff:
- src/superclaude/cli/asks/decision_match.py:29 builds its own tuple from the sweep tuple plus [ASK-RELAY], [SWEEP-CHANGE] and [COORD-TYPED]; the new member reaches it with no code change (its comment was updated in this task).
- src/superclaude/cli/sweep/asks.py:90 (_is_human_reply) reads the tuple through the alias _INJECTED_PREFIXES.
- tests: tests/sweep/test_asks.py (alias identity pin near line 2493), tests/asks/test_decision_matching.py lines 208 to 213 and tests/asks/test_decision_authority.py read the tuples.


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
