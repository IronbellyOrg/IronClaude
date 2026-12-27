c3d4fb89f54db5db8d6cf554f75d6f3f1ae90440
Review one task for spec compliance.

Task brief: 
## Task 2: Compare three sessions outside the 12 and name the cause of each gap

Depends on: Task 1

Choose three sessions by a fixed rule, newest first from `survey.session_paths`: the session has at least one running total; no call in it or its helper files writes any `progress.md`, finished package or not (`sessions.tool_calls` gives no `record_path`) (F2), so it can never be part of one of the 12; it is not the running session. Helper files that `survey.session_paths` returns are filtered out (F6). Skip any session in whose file any recorded `cwd` equals, contains or lies under the `/proc/<pid>/cwd` of a process named `claude` (R1:F7), and any session file written in the last hour (F6). At least one of the three has helper files. Run the command of Task 1 on the three and write `./artifacts/exploration.md`: the three session ids with the sha256 of each main file at the time of reading, the rule that chose them, one table per session of differences per token kind, and for every difference that is not 0 either a named cause or the word unexplained with its size. A cause is named only when a count the command printed, or a further read-only count made from the same files, accounts for the difference; state how much of the difference it accounts for.

Resume check: when the coordinator has said to make the call, check both skips again right before the resume, resume once one of the three that still passes them, with tools off, by `claude -p --resume <session id> --tools "" --strict-mcp-config --disable-slash-commands "Reply with the single word ok and do nothing else."` run in the first `cwd` recorded in that session's file (F6, R1:F7), run the command again on it, and record whether the new running total is at least the old one in every model and token kind, and how the difference changed. Without that word, record the check as not run.

Acceptance criteria:
- `./artifacts/exploration.md` names three sessions that each meet the rule, and at least one with helper files. None is a helper file, and none was skipped by the running-process or last-hour check (F6).
- Every non-zero difference has a named cause with the number it accounts for, or is marked unexplained with its size; the parts add up to the difference.
- The resume check is recorded as run, with the totals before and after, or as not run with the reason. A run check states that both skips passed again right before it and that the stated command, with tools off, made it (F6).
- The file holds no message text and no command text, and is under 1000 lines.
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/` or `.claude/`.
- Saved session files are read where they are. Keep no message text and no command text; write only field names, record type names, model names, ids, numbers and timestamps. Copy no session file into the repository.
- The counting rules of `expcost/sessions.py` and `expcost/record.py` are not changed. A counting fault found here is reported as a cause, with the change it would need, and is not made.
- No eligibility walk over packages, no choice of the 12, no freeze and no verdict. No pass rule takes effect in this plan.
- The proposed rule follows from named causes. A gap with no named cause is reported as unexplained with its size, and no tolerance is widened to cover it.
- No paid model call, except the one resume call of Task 2 and only when the coordinator has said so in a message.
Start sha: c3d4fb89f54db5db8d6cf554f75d6f3f1ae90440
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

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
# Issue 1666 part 02: exploration of recorder sums against the client's running total

## In plain words

Background: the recorder adds up token counts from the replies saved in a session file. The client also writes its own running total. This compares the two on three sessions.
What each answer does: No answer needed here; the proposed rule follows in this file.
Risks: all three sessions come from one folder and one kind of work, so another kind of session may differ.

## How the three sessions were chosen

Rule: newest first from `survey.session_paths`, helper files filtered out. Skipped: a session written in the last hour; one with a recorded folder equal to, inside or around the folder of a running `claude` process; one with no running total; one where any call writes a `progress.md`. The two newest that passed, then the newest that passed and has helper files.
Skip counts before the list was full: 28 write a `progress.md`, 38 were written in the last hour. 27 running client folders. These counts and the order of the list come from output the worker read at the time; it was not saved as evidence, and a new run would give other counts. The script is `./counts/pick-p2.py`.

All under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable/`, read 2026-12-27.

| | Session id | sha256 of the main file | Model in the running total | Helper files |
|---|---|---|---|---|
| A | 490ea005-9034-453d-84fb-c6c4b633cade | a54821959f698caf8f84ca2990d4fc8c231a5121692acab2dc26133aa02b89d9 | glm-5.4 | 0 |
| B | 33970e3d-5db9-4f0d-8c8f-839fea6f16d9 | 11815f7469faf64d5fd8d7aede7841af856728da0a777a1c8ce5f3794a504420 | glm-5.4 | 0 |
| C | 34b1a79e-ad16-48d6-8cf3-6a1ea441fdb4 | 28aae009be5a3c093e6478989926e65e8875398e72c468dcba231ca7f7866245 | claude-fable-5-2 | 117 |

## Differences per token kind

Difference = recorder sum (main file plus helper files) minus running total. A minus sign means the recorder is short.

### Session A

| Token kind | Running total | Recorder sum | Difference |
|---|---|---|---|
| new input | 438,756 | 438,756 | 0 |
| cached read | 47,851,200 | 47,851,200 | 0 |
| cache write | 0 | 0 | 0 |
| output | 103,986 | 103,986 | 0 |

151 replies, 158 request records. The 7 records no reply points at are the last lines before an HTTP 429 (rate limit) error notice; they added nothing to the running total.

### Session B

| Token kind | Running total | Recorder sum | Difference | Share |
|---|---|---|---|---|
| new input | 260,998 | 260,007 | -991 | 0.38% |
| cached read | 18,071,680 | 17,813,632 | -258,048 | 1.43% |
| cache write | 0 | 0 | 0 | 0% |
| output | 58,166 | 58,121 | -45 | 0.08% |

86 replies and 86 request records, all matched. **Unexplained: -991 new input, -258,048 cached read, -45 output.** The size fits one call that read the whole conversation once (the last reply's input plus cached read is 258,061; the gap's is 259,039) and answered briefly, but no line in the file records such a call. Fits, not proven.

### Session C

| Token kind | Running total | Main file only | With helper files | Difference | Share |
|---|---|---|---|---|---|
| new input | 3,380 | 760 | 3,318 | -62 | 1.83% |
| cached read | 200,157,949 | 66,651,390 | 196,071,389 | -4,086,560 | 2.04% |
| cache write | 18,543,135 | 604,241 | 18,529,617 | -13,518 | 0.07% |
| output | 3,126,918 | 144,159 | 3,115,399 | -11,519 | 0.37% |

Helper files hold about two thirds of the cached reads and nearly all the cache writes and output: without them the recorder is 67% to 97% short. Main file: 274 replies, 274 request records. Helper files: 1,275 replies, 1,275 request records. No reply id appears in two files; no reply follows the last running total.

One known unrecorded call: the file has one compaction (line 2818: the client replaced the conversation with a summary of 23,876 characters). No reply or request record holds the call that wrote it.

**Unexplained: -62 new input, -4,086,560 cached read, -13,518 cache write, -11,519 output.** The compaction call may be part of this, but no count in the files gives its size, so no amount is put down to it.

There is also one reply cut off mid-stream in the main file and two error notices in helper files. No count shows what they cost.

## What the counts support

- Helper files must be summed; leaving them out is by far the largest error.
- The recorder never came out above the running total (3 of 3).
- In these three sessions the shortfall stays within 2.1% for every token kind. It is not within 1% for new input (C) or cached read (B and C).
- The client counts calls that the session file does not record. One kind is seen directly (compaction); the rest is not identified.
- No counting fault of the recorder was found: every recorded request in B and C has its reply in the sum.

## Resume check

Run once, on session A, on 2026-12-27.

Change from the plan: the coordinator ordered one added flag, `--model claude-sonnet-5-6` (orchestration message msg_3489d09b3852), so that the call uses neither GLM 5.4 nor Fable. Everything else is the command stated in Task 2 of the plan: resume by session id, print mode, tools off, no outside tool servers, no slash commands, the one-word prompt of the plan. It was started from a script, in `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable` (the first folder recorded in the session).

Both skips (written in the last hour; running process in a related folder) were checked again and passed at 07:27:22Z, right before the call. Exit code 0. The skip check, the flags and the exit code rest on the script `./counts/resume-p2.py` and on output the worker read at the time, which was not saved as evidence; the session file itself shows the new totals.

| Running total | New input | Cached read | Cache write | Output |
|---|---|---|---|---|
| glm-5.4 before | 438,756 | 47,851,200 | 0 | 103,986 |
| glm-5.4 after | 438,756 | 47,851,200 | 0 | 103,986 |
| claude-sonnet-5-6 before | 0 | 0 | 0 | 0 |
| claude-sonnet-5-6 after | 2 | 0 | 621,885 | 4 |

The new running total is at least the old one in every model and token kind. The difference stayed 0 for both models. The resume added to the same session file (a third running total at line 2395); no other session file in the folder was written in the ten minutes before the check. The sha256 of session A in the table above is from before the call.

What this does not show: the call ran on another model than the session, so the conversation was written to the cache anew (621,885). It does not show what a resume on the same model costs.

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Context from the implementer (facts to check, not conclusions):
- The deliverable is exploration.md above. Evidence: artifacts/t2-compare.md (the Task 1 command on the three sessions, run after the resume call) and artifacts/t2-counts.md (read-only counts; scripts in artifacts/counts/). The raw logs they name are under .dev/evidence/TASK-WF-exploreRecorderG-20261227-070122/.
- The selection script is artifacts/counts/pick-p2.py. Its run before the resume listed, newest first, A, then B, then more eligible sessions without helper files, then C as the first with helper files.
- The coordinator ordered the added flag --model claude-sonnet-5-6 on the resume call (orchestration message msg_3489d09b3852). That order stands over the command written in the task.
- The session files under ~/.claude are private: read them only if you must, and quote no message text or command text from them.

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
index 149788e265..141e1abf2d 100644
--- a/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
+++ b/.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md
@@ -9,7 +9,7 @@ Risks: all three sessions come from one folder and one kind of work, so another
 ## How the three sessions were chosen
 
 Rule: newest first from `survey.session_paths`, helper files filtered out. Skipped: a session written in the last hour; one with a recorded folder equal to, inside or around the folder of a running `claude` process; one with no running total; one where any call writes a `progress.md`. The two newest that passed, then the newest that passed and has helper files.
-Skip counts before the list was full: 28 write a `progress.md`, 38 were written in the last hour. 27 running client folders.
+Skip counts before the list was full: 28 write a `progress.md`, 38 were written in the last hour. 27 running client folders. These counts and the order of the list come from output the worker read at the time; it was not saved as evidence, and a new run would give other counts. The script is `./counts/pick-p2.py`.
 
 All under `~/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-cleanupaudit-fable/`, read 2026-12-27.
 
@@ -58,10 +58,7 @@ Helper files hold about two thirds of the cached reads and nearly all the cache
 
 One known unrecorded call: the file has one compaction (line 2818: the client replaced the conversation with a summary of 23,876 characters). No reply or request record holds the call that wrote it.
 
-| Part of the difference | new input | cached read | cache write | output |
-|---|---|---|---|---|
-| Compaction call (**estimate**, the files hold no counts for it) | unknown | -368,461 at most (the whole context of the reply just before it) | unknown | -5,969 (23,876 characters divided by 4) |
-| **Unexplained** (the rest) | -62 | -3,718,099 | -13,518 | -5,550 |
+**Unexplained: -62 new input, -4,086,560 cached read, -13,518 cache write, -11,519 output.** The compaction call may be part of this, but no count in the files gives its size, so no amount is put down to it.
 
 There is also one reply cut off mid-stream in the main file and two error notices in helper files. No count shows what they cost.
 
@@ -79,7 +76,7 @@ Run once, on session A, on 2026-12-27.
 
 Change from the plan: the coordinator ordered one added flag, `--model claude-sonnet-5-6` (orchestration message msg_3489d09b3852), so that the call uses neither GLM 5.4 nor Fable. Everything else is the command stated in Task 2 of the plan: resume by session id, print mode, tools off, no outside tool servers, no slash commands, the one-word prompt of the plan. It was started from a script, in `/home/coder/workspaces/worktrees/IronClaude/cleanupaudit-fable` (the first folder recorded in the session).
 
-Both skips (written in the last hour; running process in a related folder) were checked again and passed at 07:27:22Z, right before the call. Exit code 0.
+Both skips (written in the last hour; running process in a related folder) were checked again and passed at 07:27:22Z, right before the call. Exit code 0. The skip check, the flags and the exit code rest on the script `./counts/resume-p2.py` and on output the worker read at the time, which was not saved as evidence; the session file itself shows the new totals.
 
 | Running total | New input | Cached read | Cache write | Output |
 |---|---|---|---|---|

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=T2.AC2 at=.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:63 anchor="A cause is named only when a count the command printed, or a further read-only count made from the same files, accounts for the difference" chk=n,n,n,y family=estimate-as-cause fix=Report the whole session C gap as unexplained; mention compaction as a known unrecorded call whose size no count gives. first=A1 origin=new: An estimate is subtracted from the unexplained amount although no count accounts for it.
F1.2 sev=blocking trigger=B2 ac=T2.AC2 at=.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:63 anchor=.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/t2-counts.md:30 chk=n,y,n,n family=compaction-bound fix=Drop the upper-limit wording and figure. first=A1 origin=new: 368,461 includes the previous reply's output and is not the context before it, nor shown to be a maximum.
F1.3 sev=blocking trigger=B1 ac=T2.AC3 at=.dev/tasks/to-do/TASK-WF-exploreRecorderG-20261227-070122/artifacts/exploration.md:82 anchor="A run check states that both skips passed again right before it and that the stated command, with tools off, made it" chk=y,n,n,n family=no-run-log fix=Say that these statements rest on the scripts in artifacts/counts/ with no saved output; no second resume call. first=A1 origin=new: The skip check, exit code, selection order and skip counts have no saved output.
Saved-probe re-check hit locations (may be empty): 
after: estimate-as-cause, compaction-bound hit lines 59 61 70 
after: no-run-log hit lines 11 12 79 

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
