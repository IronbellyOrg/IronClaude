5e715191cc7c1b03931eb51e04755154c0adc637
Review one task for spec compliance.

Task brief: 
## Task 3: Propose one pass rule with the gap per token kind

Depends on: Task 2

Add to `./artifacts/exploration.md` a section `## Proposed rule`: one rule, stated so that a scorer could apply it without judgement, saying what is compared, for which token kinds, what counts as pass, and how a total of 0 is treated; the observed gap per token kind for the three sessions beside it; which named causes the rule relies on and what it leaves unexplained; and the two questions of the source (the check per token kind, and what is frozen when), each with a recommendation. When a cause shows a counting fault in the recorder, say so and put the fix ahead of the freeze as a separate piece of work.

Acceptance criteria:
- The section holds exactly one proposed rule and a table of observed gap per token kind.
- Every tolerance above 0 in the rule is tied to a named cause in the same file.
- The section says that nothing is frozen and no pass rule is in effect.
- The proposed rule and the gap per token kind are sent to the coordinator before any freeze (F1).
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/` or `.claude/`.
- Saved session files are read where they are. Keep no message text and no command text; write only field names, record type names, model names, ids, numbers and timestamps. Copy no session file into the repository.
- The counting rules of `expcost/sessions.py` and `expcost/record.py` are not changed. A counting fault found here is reported as a cause, with the change it would need, and is not made.
- No eligibility walk over packages, no choice of the 12, no freeze and no verdict. No pass rule takes effect in this plan.
- The proposed rule follows from named causes. A gap with no named cause is reported as unexplained with its size, and no tolerance is widened to cover it.
- No paid model call, except the one resume call of Task 2 and only when the coordinator has said so in a message.
Start sha: 5e715191cc7c1b03931eb51e04755154c0adc637
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py b/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
deleted file mode 100644
index fa51284f76..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
+++ /dev/null
@@ -1,108 +0,0 @@
-"""Compare a session's reply sums with the client's running total, per model and token kind.
-
-`python -m expcost.explore <session file> [<session file> ...]` prints one JSON object per session. It holds ids,
-model names, counts and sums only, never message or command text. Standard library and `expcost` only.
-"""
-
-import json
-import sys
-from pathlib import Path
-
-from expcost import sessions
-from expcost.record import _by_requested
-
-KINDS = sessions.TOKEN_NAMES
-
-
-def _scan(path):
-    """One file: its synthetic lines, the line of each reply's last line, and the line of its last running total."""
-    synthetic, last_line, last_total = 0, {}, None
-    for number, record in sessions.records(path):
-        if record["type"] == "cost-state":
-            last_total = number
-        elif record["type"] == "assistant":
-            message = record.get("message") or {}
-            if message.get("model") == sessions.SYNTHETIC:
-                synthetic += 1
-            else:
-                last_line[message.get("id")] = number
-    return synthetic, last_line, last_total
-
-
-def _counted(reply_list):
-    return {"count": len(reply_list), "by_model": _by_requested(reply_list)}
-
-
-def _falls(totals):
-    """How many times a running total is lower than the one before in any model and token kind."""
-    return sum(
-        any(
-            after["by_model"].get(model, {}).get(kind, 0) < counts[kind]
-            for model, counts in before["by_model"].items()
-            for kind in KINDS
-        )
-        for before, after in zip(totals, totals[1:])
-    )
-
-
-def compare(session_path):
-    session_path = Path(session_path)
-    totals = sessions.running_totals(session_path)
-    if not totals:
-        return {"session": session_path.stem, "running_totals": 0}
-    helpers = sessions.helper_files(session_path)
-    main = sessions.replies(session_path)
-    of_helpers = [sessions.replies(path) for path in helpers.values()]
-    merged = sessions.merge_replies([main, *of_helpers])
-    synthetic, last_line, last_total = _scan(session_path)
-    synthetic += sum(_scan(path)[0] for path in helpers.values())
-
-    files_of = {}
-    for reply_list in [main, *of_helpers]:
-        for reply in reply_list:
-            files_of[reply["call_id"]] = files_of.get(reply["call_id"], 0) + 1
-    main_ids = {reply["call_id"] for reply in main}
-
-    total = totals[-1]["by_model"]
-    sums = {"main": _by_requested(main), "main_plus_helpers": _by_requested(merged)}
-    zero = dict.fromkeys(KINDS, 0)
-    models = {}
-    for model in sorted({*total, *sums["main_plus_helpers"]}):
-        client = total.get(model, zero)
-        own, every = (sums[name].get(model, zero) for name in ("main", "main_plus_helpers"))
-        models[model] = {
-            "total": client,
-            "main": own,
-            "main_plus_helpers": every,
-            "main_diff": {kind: own[kind] - client[kind] for kind in KINDS},
-            "with_helpers_diff": {kind: every[kind] - client[kind] for kind in KINDS},
-        }
-    return {
-        "session": session_path.stem,
-        "running_totals": len(totals),
-        "last_total_line": last_total,
-        "models": models,
-        "facts": {
-            "replies_after_total": _counted([r for r in main if last_line[r["call_id"]] > last_total]),
-            # Replies that only helper files hold.
-            "helper_files": {
-                "count": len(helpers),
-                "by_model": _by_requested([r for r in merged if r["call_id"] not in main_ids]),
-            },
-            "ids_in_several_files": _counted([r for r in merged if files_of[r["call_id"]] > 1]),
-            "synthetic_lines": synthetic,
-            "only_in_total": sorted(set(total) - set(sums["main_plus_helpers"])),
-            "only_in_replies": sorted(set(sums["main_plus_helpers"]) - set(total)),
-            "total_falls": _falls(totals),
-        },
-    }
-
-
-def main(argv):
-    for path in argv:
-        print(json.dumps(compare(path), sort_keys=True), flush=True)
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))
diff --git a/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md b/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
index 141e1abf2d..68e29c7d7b 100644
--- a/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
+++ b/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
@@ -88,3 +88,33 @@ Both skips (written in the last hour; running process in a related folder) were
 The new running total is at least the old one in every model and token kind. The difference stayed 0 for both models. The resume added to the same session file (a third running total at line 2395); no other session file in the folder was written in the ten minutes before the check. The sha256 of session A in the table above is from before the call.
 
 What this does not show: the call ran on another model than the session, so the conversation was written to the cache anew (621,885). It does not show what a resume on the same model costs.
+
+## Proposed rule
+
+Nothing is frozen and no pass rule is in effect. This is a proposal.
+
+**The rule.** Each session is checked on its own, per model and per token kind (new input, cached read, cache write, output). "Per model" means per **requested** model name, the name the running total is keyed by, for all three figures; the served model name is not used. Three figures:
+
+- F: the sum, over every reply id in the main file and its helper files, each id once, of the counts on that reply's last line.
+- R: the `main_plus_helpers` figure of the recorder's `totals_check` row for that session (`expcost/record.py`); its task, round and other rows are grouped by served model and are not used here.
+- T: the `total` figure of the same row, which is the client's last running total in the main file.
+
+The session passes when R equals F and R is not above T, for every model and token kind. Otherwise it fails. Both comparisons are exact: no tolerance. T minus R is written beside the result for every model and kind, and neither passes nor fails anything. Where T is 0 (or the model is missing from the running total), R must be 0. A session with no running total is not checked: it counts as neither pass nor fail.
+
+**Observed gap per token kind** (T minus R: how far the recorder is short):
+
+| Session | New input | Cached read | Cache write | Output |
+|---|---|---|---|---|
+| A (490ea005) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
+| B (33970e3d) | 991 (0.38%) | 258,048 (1.43%) | 0 (0%) | 45 (0.08%) |
+| C (34b1a79e) | 62 (1.83%) | 4,086,560 (2.04%) | 13,518 (0.07%) | 11,519 (0.37%) |
+
+**What the rule relies on and leaves open.** It relies on one named cause of a large shortfall: helper files that are not summed (the comparison of R with F catches that). Every gap in the table is unexplained. A compaction call is not saved in the file; whether the running total counts it is not shown (this narrows the line about compaction under "What the counts support"). The rule was not run here as a separate computation of F: in this exploration R and F are the same reader's sums. R was not above T in any of the three.
+
+**What the rule gives up.** It puts no limit on how far the recorder may be short of the client's total. A limit above 0 would need a named cause with a size, and none was found. A saving measured by the recorder is a saving in recorded calls only.
+
+**Recorder fault.** No counting fault was found, so no fix is proposed ahead of the freeze.
+
+**Question 1 of the source.** "The issue says the sum per task must be within 1% of the session total. May the check be made per kind of token (new input, cached read, cache write, output), which is stricter, and if exploration shows 1% cannot be met, what should the rule be?" Recommendation: yes, per model and token kind; 1% was not met here (new input 1.83%, cached read 1.43% and 2.04%), so use the rule above in its place and report the shortfall.
+
+**Question 2 of the source.** The plan and all pass rules are frozen now, and each saving's own cases and scorer are frozen before that saving's first scored call: confirm? Recommendation: confirm, with the freeze made only after question 1 is answered, so the rule that is frozen is the answered one.

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Context from the implementer (facts to check, not conclusions):
- The task's deliverable is the section "## Proposed rule" of exploration.md (the rest of the file was reviewed under Task 2).
- The rule and the gap per token kind were sent to the coordinator with orchestration message msg_4f5c4f1cee8d (the send reported "Queued": delivery waits until the coordinator's session is at its prompt). The text sent is in /tmp/send-p2.sh. The plan asks for no record of the send in the file.
- The two questions of the source are in the package's source.md.
- The recorder code is under .dev/eval-workspaces/exp-cost-recording/expcost/.
- The session files under ~/.claude are private: quote no message text or command text from them.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py b/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
deleted file mode 100644
index fa51284f76..0000000000
--- a/.dev/eval-workspaces/exp-cost-recording/expcost/explore.py
+++ /dev/null
@@ -1,108 +0,0 @@
-"""Compare a session's reply sums with the client's running total, per model and token kind.
-
-`python -m expcost.explore <session file> [<session file> ...]` prints one JSON object per session. It holds ids,
-model names, counts and sums only, never message or command text. Standard library and `expcost` only.
-"""
-
-import json
-import sys
-from pathlib import Path
-
-from expcost import sessions
-from expcost.record import _by_requested
-
-KINDS = sessions.TOKEN_NAMES
-
-
-def _scan(path):
-    """One file: its synthetic lines, the line of each reply's last line, and the line of its last running total."""
-    synthetic, last_line, last_total = 0, {}, None
-    for number, record in sessions.records(path):
-        if record["type"] == "cost-state":
-            last_total = number
-        elif record["type"] == "assistant":
-            message = record.get("message") or {}
-            if message.get("model") == sessions.SYNTHETIC:
-                synthetic += 1
-            else:
-                last_line[message.get("id")] = number
-    return synthetic, last_line, last_total
-
-
-def _counted(reply_list):
-    return {"count": len(reply_list), "by_model": _by_requested(reply_list)}
-
-
-def _falls(totals):
-    """How many times a running total is lower than the one before in any model and token kind."""
-    return sum(
-        any(
-            after["by_model"].get(model, {}).get(kind, 0) < counts[kind]
-            for model, counts in before["by_model"].items()
-            for kind in KINDS
-        )
-        for before, after in zip(totals, totals[1:])
-    )
-
-
-def compare(session_path):
-    session_path = Path(session_path)
-    totals = sessions.running_totals(session_path)
-    if not totals:
-        return {"session": session_path.stem, "running_totals": 0}
-    helpers = sessions.helper_files(session_path)
-    main = sessions.replies(session_path)
-    of_helpers = [sessions.replies(path) for path in helpers.values()]
-    merged = sessions.merge_replies([main, *of_helpers])
-    synthetic, last_line, last_total = _scan(session_path)
-    synthetic += sum(_scan(path)[0] for path in helpers.values())
-
-    files_of = {}
-    for reply_list in [main, *of_helpers]:
-        for reply in reply_list:
-            files_of[reply["call_id"]] = files_of.get(reply["call_id"], 0) + 1
-    main_ids = {reply["call_id"] for reply in main}
-
-    total = totals[-1]["by_model"]
-    sums = {"main": _by_requested(main), "main_plus_helpers": _by_requested(merged)}
-    zero = dict.fromkeys(KINDS, 0)
-    models = {}
-    for model in sorted({*total, *sums["main_plus_helpers"]}):
-        client = total.get(model, zero)
-        own, every = (sums[name].get(model, zero) for name in ("main", "main_plus_helpers"))
-        models[model] = {
-            "total": client,
-            "main": own,
-            "main_plus_helpers": every,
-            "main_diff": {kind: own[kind] - client[kind] for kind in KINDS},
-            "with_helpers_diff": {kind: every[kind] - client[kind] for kind in KINDS},
-        }
-    return {
-        "session": session_path.stem,
-        "running_totals": len(totals),
-        "last_total_line": last_total,
-        "models": models,
-        "facts": {
-            "replies_after_total": _counted([r for r in main if last_line[r["call_id"]] > last_total]),
-            # Replies that only helper files hold.
-            "helper_files": {
-                "count": len(helpers),
-                "by_model": _by_requested([r for r in merged if r["call_id"] not in main_ids]),
-            },
-            "ids_in_several_files": _counted([r for r in merged if files_of[r["call_id"]] > 1]),
-            "synthetic_lines": synthetic,
-            "only_in_total": sorted(set(total) - set(sums["main_plus_helpers"])),
-            "only_in_replies": sorted(set(sums["main_plus_helpers"]) - set(total)),
-            "total_falls": _falls(totals),
-        },
-    }
-
-
-def main(argv):
-    for path in argv:
-        print(json.dumps(compare(path), sort_keys=True), flush=True)
-    return 0
-
-
-if __name__ == "__main__":
-    sys.exit(main(sys.argv[1:]))
diff --git a/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md b/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
index 9bed77ed43..68e29c7d7b 100644
--- a/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
+++ b/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
@@ -93,11 +93,11 @@ What this does not show: the call ran on another model than the session, so the
 
 Nothing is frozen and no pass rule is in effect. This is a proposal.
 
-**The rule.** Each session is checked on its own, per model and per token kind (new input, cached read, cache write, output). Three figures:
+**The rule.** Each session is checked on its own, per model and per token kind (new input, cached read, cache write, output). "Per model" means per **requested** model name, the name the running total is keyed by, for all three figures; the served model name is not used. Three figures:
 
 - F: the sum, over every reply id in the main file and its helper files, each id once, of the counts on that reply's last line.
-- R: the recorder's sum.
-- T: the client's last running total in the main file.
+- R: the `main_plus_helpers` figure of the recorder's `totals_check` row for that session (`expcost/record.py`); its task, round and other rows are grouped by served model and are not used here.
+- T: the `total` figure of the same row, which is the client's last running total in the main file.
 
 The session passes when R equals F and R is not above T, for every model and token kind. Otherwise it fails. Both comparisons are exact: no tolerance. T minus R is written beside the result for every model and kind, and neither passes nor fails anything. Where T is 0 (or the model is missing from the running total), R must be 0. A session with no running total is not checked: it counts as neither pass nor fail.
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:96 anchor="stated so that a scorer could apply it without judgement, saying what is compared" chk=n,n,n,y family=rule-model-key-undefined fix=State that "per model" is the requested model name for F, R and T, and which recorder output R is read from. covers="stated so that a scorer could apply it without judgement" first=A1 origin=new: The rule does not say which model name or which recorder output to use; the recorder groups some rows by served model and the running total by requested model.
Saved-probe re-check hit locations (may be empty): 
after: rule-model-key-undefined hit lines 88 96 99 102 104 118 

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
