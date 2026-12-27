6a3ad5879b362c2b9449b316c478f51447341f3f
Review one task for spec compliance.

Task brief: 
## Task 4: Freeze the rule and record the freeze order

Depends on: Task 3

Only when Task 1 and Task 2 are complete and a fresh run of the tests passes, write `./artifacts/freeze.md`: the time, the sha256 of `./artifacts/pass-rule.md`, `savedsum.py`, `recorderrule.py`, `record.py`, `sessions.py`, their two new test files, and of this plan; and the freeze order as proposed and confirmed by the coordinator: the plan and all pass rules are frozen, each saving's own cases and scorer are frozen before that saving's first scored call. It says what this freeze does not cover: the other five pass rules and the 12 packages' session files, which the part freezes after the eligibility walk, (F4) and the experiment's own plan (issue text and part files) and the scorer copies (`.dev/issues/1666/parts/02-recorder-check.md:16`). (F1) Do not freeze, and report to the coordinator instead, if a session unchanged since the exploration is not `pass`, or if on any of the three F differs from R or a file is refused. (F3) If a listed file changes after the freeze and before the first scored call, write `./artifacts/freeze.md` again and report the new hashes.

Acceptance criteria:
- `./artifacts/freeze.md` lists each named file with a sha256 that matches the file on disk.
- `./artifacts/t4-tests.md` shows the tests passing on those files, captured before the freeze file was written.
- The freeze order is stated, with what is not yet frozen.
- (N2) The report to the coordinator, and `freeze.md` when written, give the stop condition's result for each of the three sessions; if none of the three can be read, nothing is frozen.
Global constraints: 
## Constraints

- Work only in `.dev/eval-workspaces/exp-cost-recording/` and in this package. Change nothing under `src/`, `plugins/`, `.claude/` or `.dev/issues/`.
- `expcost/sessions.py`, `expcost/record.py`, `expcost/survey.py` and `expcost/explore.py` are not changed.
- Saved session files are read where they are. Keep no message text and no command text; copy no session file into the repository.
- No eligibility walk, no choice of the 12, no verdict on the recorder and no paid model call.
- Nothing is frozen until Task 1 and Task 2 are complete and their tests pass.
Start sha: 6a3ad5879b362c2b9449b316c478f51447341f3f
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

--- new file (not in the start snapshot): .dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/freeze.md
# Freeze of the recorder pass rule (issue 1666, part 02)

## In plain words

Background: this fixes the recorder pass rule and its code by file hash before any scored row.
What each answer does: No answer needed.
Risks: it covers this one rule only; the other rules and the 12 packages are not frozen yet.

Frozen at: 2026-12-27T08:33:22Z. The tests passed on these files first (`./t4-tests.md`).

## Frozen files

| File | sha256 |
|---|---|
| `.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/artifacts/pass-rule.md` | 236597a60266e7c02c9065165a8d52c623de72464734980ef0dad9b8a0fcfb03 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/savedsum.py` | 6171fd588402d51aecc221acbb4c133715ea9ca260f8dc61d4c59dff903e8732 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/recorderrule.py` | e222822325fa6a0b1adbed341d3a2fdfeb501df999c6eb04daf1fb3730a322b9 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/record.py` | f2974130c47c83aa5aa1b0784041d3d103bf69d78348d74c6a4f509b5a8a1948 |
| `.dev/eval-workspaces/exp-cost-recording/expcost/sessions.py` | d3a33eea5feb19dd4168850cd91492df5c8aeb322b7cfda946ec13ab92dbc956 |
| `.dev/eval-workspaces/exp-cost-recording/tests/test_savedsum.py` | b1f2c5b9ab12177220c88b3424f088ac52f4e98aea7d2e9a68680f84e2a4bb6b |
| `.dev/eval-workspaces/exp-cost-recording/tests/test_recorderrule.py` | 185115d8759eb92afc80f30928d17885aa06e27573b8aea2c9b77c31dfd51859 |
| `.dev/tasks/to-do/TASK-WF-ruleCheck-20261227-080425/TASK-WF-ruleCheck-20261227-080425.md` | b5f77537aaf9f42da18a3ee42565d818a72b7ccc77b7244e08650d4348fd4f5f |

Paths are from the checkout root; the package folder moves to `.dev/tasks/done/` when it is archived.

## Stop condition, checked right before the freeze (`./t4-run.md`)

| Session | Changed since the exploration | Result | F differs from R | File refused |
|---|---|---|---|---|
| A 490ea005 | yes (the resume call) | pass | no | no |
| B 33970e3d | no | pass | no | no |
| C 34b1a79e | no | pass | no | no |

## Freeze order

As proposed to the coordinator, whose order was to confirm it as proposed: the plan and all pass rules are frozen, and each saving's own cases and scorer are frozen before that saving's first scored call. No second freeze after the first scored row. No scored row exists.

## Not covered by this freeze

The other five pass rules; the 12 packages' session files, which the part freezes after the eligibility walk; the experiment's own plan (issue text and part files); the reader and scorer copies the part takes with the 12 packages.

If a listed file changes after this freeze and before the first scored call, this record is written again and the new hashes are reported; after the first scored row there is no second freeze.

Codegraph context
index_state: fresh
checked_at: 2026-12-27T02:44:02Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1666
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1666
call codegraph only when index_state: fresh, never to widen scope

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
