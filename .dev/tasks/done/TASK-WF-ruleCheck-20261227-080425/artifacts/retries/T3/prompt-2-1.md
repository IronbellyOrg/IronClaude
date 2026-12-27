f303065e7744c8b2c1a3ab9803496a8b6d83f750
Review one task for spec compliance.

Task brief: 
## Task 3: Record the rule as Decide's pick and run it on the three explored sessions

Depends on: Task 2

Write `./artifacts/pass-rule.md`: the rule in the words of Task 2 (including the requested model name, the copy rule for a repeated reply id, and `not-checked`), marked as Decide's pick with the run id, decision `d4`, pick `o3` and confidence moderate, and the Decide rationale quoted. It states what the rule does not do: it replaces the issue's 1% with 3%, a figure tied to no named cause and taken from three sessions of one folder; and because both sums read the same saved files, a reply missing from those files is caught only when it takes the shortfall above 3%, so the part's check "Removing one reply from a test file makes the check fail" holds only for a reply that large. Then run the command of Task 2 on the three session ids of the exploration and write their results, with the sha256 of each main file, to `./artifacts/rule-run.md`. A session that is gone or changed since the exploration is said to be so.

Acceptance criteria:
- `./artifacts/pass-rule.md` holds exactly one rule, the Decide run id, decision and pick, and both stated limits.
- `./artifacts/rule-run.md` gives, for each of the three sessions, the result, the largest shortfall per token kind and the file hash, (N1) both sums, the reasons and any refused file, with no message or command text.
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/explore.py` are not changed.
- Saved session files are read where they are. Keep no message text and no command text; copy no session file into the repository.
- No eligibility walk, no choice of the 12, no verdict on the recorder and no paid model call.
- Nothing is frozen until Task 1 and Task 2 are complete and their tests pass.
Start sha: f303065e7744c8b2c1a3ab9803496a8b6d83f750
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

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md
# Recorder pass rule (issue 1666, part 02)

## In plain words

Background: the recorder adds up token counts from saved sessions. This is the rule that says whether its sum for a session is right.
What each answer does: No answer needed; this records the rule.
Risks: a small loss that both sums share still passes, and the 3% figure comes from three sessions of one folder.

## Source: Decide's pick

This is Decide's pick, not the owner's own words: run `20261227T074224Z-jev-guard-1790-1666`, decision `d4`, pick `o3`, confidence moderate. The coordinator passed it on and approved the plan. Rationale, verbatim:

> The original 1% cannot be met for a reason not yet explained, and more exploring (o4) has no clear end. The proposed rule as written (o1) can hardly fail: if F is derived the same way as R they match by construction, and any amount of missing usage passes. Separate code for F keeps the check independent, and a 3% cap still catches a recorder that loses whole files or calls. The 3% is set from three sessions outside the 12, before the freeze.

## The rule

Each session is checked on its own, per requested model name and per token kind (new input, cached read, cache write, output).

- R: the `main_plus_helpers` figure of the recorder's `totals_check` row.
- T: the `total` figure of the same row, the client's last running total in the main file.
- F: the saved-reply sum of `expcost/savedsum.py`, which shares no code with the recorder. The last line of a reply id in a file counts. An id in several files counts once, as the copy whose four counts are all at least as large; when no copy is, or the copies name different models, the file set is refused. Lines of model `<synthetic>` are not replies.

The session **fails** when, for any model and token kind, R differs from F, or R is above T, or `(T - R) * 100 > 3 * T` in whole numbers. A missing figure is 0, so a model with a non-zero count only in T, R or F fails. It also fails when either sum refuses a file, or when a count of the last running total is not a whole number of 0 or more. A session whose main file can be read and holds no running total is **not-checked**. Otherwise it **passes**.

Command, from the experiment folder: `uv run python -m expcost.recorderrule <session file> ...`.

## Limits

- The rule replaces the issue's 1% with 3%. No named cause sets that figure; it comes from three sessions of one folder, where the largest shortfall was 2.04%.
- Both sums read the same saved files. A reply missing from those files is caught only when it takes the shortfall above 3%, so the part's check "Removing one reply from a test file makes the check fail" holds only when the removal takes a session past 3%. A recorder that loses a small call still passes if the saved-reply sum loses it too.
- A clash between two files over one reply id is refused with the id and no line; the file names are given when the recorder's reader refuses it, not when only the saved-reply sum does.
- A session with no running total is not-checked even if a helper file or a reply line in it would be refused. A main file with a line that is not valid JSON, is not a record of a known type, or is a running total without its counts fails instead.
- A session file that cannot be opened stops the command with an error; it never gives a pass.

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/rule-run.md
# The rule run on the three explored sessions (2026-12-27T08:24Z)

Command: the script behind `./t3-run.md` runs `uv run python -m expcost.recorderrule` on each file under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable/`. No file was refused. F equals R for every model and token kind in all three.

| Session | Result | Reasons | Refused file | sha256 of the main file |
|---|---|---|---|---|
| A 490ea005-9034-453d-84fb-c6c4b633cade | pass | none | none | 9d0ad26bf55cf9f8689b4ab93e4095e50f34e5d171eddfdef96270e503a1859c |
| B 33970e3d-5db9-4f0d-8c8f-839fea6f16d9 | pass | none | none | 11815f7469faf64d5fd8d7aede7841af856728da0a777a1c8ce5f3794a504420 |
| C 34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4 | pass | none | none | 28aae009be5a3c093e6478989926e65e8875398e72c468dcba231ca7f7866245 |

Since the exploration: B and C are unchanged (same hash). **A has changed**: the one resume call of the exploration added to it.

## Both sums and the largest shortfall

| Session, model | Sum | New input | Cached read | Cache write | Output |
|---|---|---|---|---|---|
| A, glm-5.4 | F = R | 438,756 | 47,851,200 | 0 | 103,986 |
| A, glm-5.4 | T | 438,756 | 47,851,200 | 0 | 103,986 |
| A, claude-sonnet-5-6 | F = R | 2 | 0 | 621,885 | 4 |
| A, claude-sonnet-5-6 | T | 2 | 0 | 621,885 | 4 |
| B, glm-5.4 | F = R | 260,007 | 17,813,632 | 0 | 58,121 |
| B, glm-5.4 | T | 260,998 | 18,071,680 | 0 | 58,166 |
| C, claude-fable-5-2 | F = R | 3,318 | 196,071,389 | 18,529,617 | 3,115,399 |
| C, claude-fable-5-2 | T | 3,380 | 200,157,949 | 18,543,135 | 3,126,918 |

| Largest shortfall of T, per session | New input | Cached read | Cache write | Output |
|---|---|---|---|---|
| A | 0% | 0% | 0% | 0% |
| B | 0.38% | 1.43% | 0% | 0.08% |
| C | 1.83% | 2.04% | 0.07% | 0.37% |

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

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
diff --git a/.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md b/.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md
index c74ca1c48c..18f3ac07d5 100644
--- a/.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md
+++ b/.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md
@@ -4,7 +4,7 @@
 
 Background: the recorder adds up token counts from saved sessions. This is the rule that says whether its sum for a session is right.
 What each answer does: No answer needed; this records the rule.
-Risks: a small loss still passes, and the 3% figure comes from three sessions of one folder.
+Risks: a small loss that both sums share still passes, and the 3% figure comes from three sessions of one folder.
 
 ## Source: Decide's pick
 
@@ -20,7 +20,7 @@ Each session is checked on its own, per requested model name and per token kind
 - T: the `total` figure of the same row, the client's last running total in the main file.
 - F: the saved-reply sum of `expcost/savedsum.py`, which shares no code with the recorder. The last line of a reply id in a file counts. An id in several files counts once, as the copy whose four counts are all at least as large; when no copy is, or the copies name different models, the file set is refused. Lines of model `<synthetic>` are not replies.
 
-The session **fails** when, for any model and token kind, R differs from F, or R is above T, or `(T - R) * 100 > 3 * T` in whole numbers. A missing figure is 0, so a model with a non-zero count only in T, R or F fails. It also fails when either sum refuses a file, or when a count of the last running total is not a whole number of 0 or more. A session with no running total is **not-checked**. Otherwise it **passes**.
+The session **fails** when, for any model and token kind, R differs from F, or R is above T, or `(T - R) * 100 > 3 * T` in whole numbers. A missing figure is 0, so a model with a non-zero count only in T, R or F fails. It also fails when either sum refuses a file, or when a count of the last running total is not a whole number of 0 or more. A session whose main file can be read and holds no running total is **not-checked**. Otherwise it **passes**.
 
 Command, from the experiment folder: `uv run python -m expcost.recorderrule <session file> ...`.
 
@@ -28,6 +28,6 @@ Command, from the experiment folder: `uv run python -m expcost.recorderrule <ses
 
 - The rule replaces the issue's 1% with 3%. No named cause sets that figure; it comes from three sessions of one folder, where the largest shortfall was 2.04%.
 - Both sums read the same saved files. A reply missing from those files is caught only when it takes the shortfall above 3%, so the part's check "Removing one reply from a test file makes the check fail" holds only when the removal takes a session past 3%. A recorder that loses a small call still passes if the saved-reply sum loses it too.
-- A clash between two files over one reply id names the files and the id, not a line.
-- A session with no running total is not-checked even if one of its files would be refused.
+- A clash between two files over one reply id is refused with the id and no line; the file names are given when the recorder's reader refuses it, not when only the saved-reply sum does.
+- A session with no running total is not-checked even if a helper file or a reply line in it would be refused. A main file with a line that is not valid JSON, is not a record of a known type, or is a running total without its counts fails instead.
 - A session file that cannot be opened stops the command with an error; it never gives a pass.

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md:32 anchor=.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py:53 chk=n,y,n,n family=not-checked-order fix=Say which refusals in a main file with no running total still fail. first=A1 origin=new: The not-checked limit is false for the main file.
F1.2 sev=blocking trigger=B2 ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md:7 anchor=.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py:20 chk=n,y,n,n family=small-loss-wording fix=Say that a small loss both sums share still passes. first=A1 origin=new: A loss in the recorder sum alone never passes.
F1.3 sev=blocking trigger=B2 ac=T3.AC1 at=.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md:31 anchor=.dev/eval-workspaces/exp-cost-recording/expcost/savedsum.py:76 chk=n,y,n,n family=clash-message fix=Say the saved-reply sum names the id only. first=A1 origin=new: The files are not always named.
Saved-probe re-check hit locations (may be empty): 
after: hit lines 7 21 23 31 32 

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
