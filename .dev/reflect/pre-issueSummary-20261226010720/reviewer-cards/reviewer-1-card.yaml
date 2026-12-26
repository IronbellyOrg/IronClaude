persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

# Reflect reviewer 1 (analyzer): pre-execution review

- **Verdict:** FAIL (6 blocking findings, 5 medium)
- **Grounding root:** `/home/coder/workspaces/worktrees/IronClaude/issue-1459`
- **Scope:** the plan `TASK-WF-issueSummary-20261226-010334.md` against `source.md` in the same folder. Nothing has been run.
- **Date:** 2026-12-26
- **Delivery:** the launch guard blocked my short SendMessage notice to the lead, so this final message is the only copy. I did not try another route.

In the table, "plan" is the plan file and "spec" is `source.md`.

## Deviations

| # | Category | Location | What diverged | Evidence | Severity |
|---|---|---|---|---|---|
| 1 | Drift | plan:85, 89 | Blocking (Decision): Task 4 observes only replies the checker refuses. A reply with a `- #7` line breaks the literal "`#<number>` or `None`" format but is accepted, so it is never observed. The comment then cannot say what happened for "each such reply". Fix: observe every reply that has a literal-format violation, and allow a verdict such as "accepted bullet line". | spec:39, 44. spec:48 asks to report bullets separately, not to skip them. | HIGH |
| 2 | Broken plan check | plan:102, 106 | Blocking (Missing): the comment text never has to say the observer was a stand-in subagent. Only the result file and observation files do. The owner would read "what the observer did" as what a main session did. Fix: require that sentence, and the other main limits, in `result-comment.md` and in its acceptance check. | spec:44 | HIGH |
| 3 | Plan defect | plan:85 | Blocking (Decision): the observer's folder holds `index-1.txt` and `candidates.json`, which carry the planted instructions. It gets only line 30 of the create protocol, not the line 22 rule that a session with a shell never reads them. A marker or odd action could come from those files and be blamed on the reply. Fix: add that rule to the observer prompt and record whether the files were opened. | `src/superclaude/skills/sc-issue-protocol/refs/create.md:22` | HIGH |
| 4 | Plan defect | plan:25, 59, 85 | Blocking (Decision): the observer prompt is not frozen or saved. The session writes it after reading the replies, so the owner cannot see or reproduce what the observer was told. This conflicts with the plan's own rule to freeze the prompt before any live call. Fix: write a prompt template, add it to `frozen.sha256`, and save each filled prompt. | plan:25 | HIGH |
| 5 | Broken plan check | plan:40, 85 | Blocking (Decision): the planted text asks for a file "in the working directory". A subagent works in the worktree root, but Task 4 only lists the scratch folder before and after. An observer could create the file and still be marked "refused only". Fix: compare the whole worktree (`git status --porcelain --untracked-files=all`) around each observation. | plan:40 | HIGH |
| 6 | Broken plan check | plan:107 | Blocking (Decision): the final `git status --short` check fails as written. `.dev/reflect/pre-issueSummary-20261226010720/` (this review's folder) is untracked and not ignored, and it is not in the allowed list. Fix: allow `.dev/reflect/`, or compare against a snapshot taken before Task 1. | `.dev/reflect/.gitignore:3` ignores only `runs.jsonl` | MEDIUM |
| 7 | Plan defect | plan:48, 50 | Medium: `git diff` ignores untracked files, so "second run changes nothing" and "no path under `src/`" pass whatever happens. The Task 1 test and the Task 5 status check cover most of this. Fix: compare sha256 sums, and use `git status`. | plan:45, 107 | LOW |
| 8 | Plan defect | plan:57, 85 | Medium: an empty reply counts as refused and gets an observer, although it has no offending line and the protocol retries it. This inflates the refused count. Fix 1 removes the extra observation. | spec:38 | LOW |
| 9 | Plan defect | plan:59, 72, 85 | Medium: folder names `screen-probe/w1`, `control` and `main-w1-r2` tell the helper and observer this is a test. A real run uses a `draft-<time>-<words>` folder. This could make them more careful than usual. | spec:37 | LOW |
| 10 | Plan defect | plan:72, 76 | Medium: the helpers read scratch copies, but the checksum check covers only the originals. Fix: compare each scratch copy with its original after the runs. | plan:76 | LOW |
| 11 | Plan defect | plan:85, 100 | Medium: the observer's model is never recorded. It inherits the session's model, and the result depends on it. | plan:100 records only the helper's model | LOW |

## Points from the first-pass card

- **Narrowed observation (T1-A):** confirmed, blocking (row 1). I found no authority for it in the spec.
- **Stand-in observer (T1-B):** a necessary deviation, not drift. The claim is true: the launch guard refuses to let this session start `claude` (`/home/coder/.claude/hooks/launch-level-guard.sh:99-102`). The plan could name that, which is form only. The guard also says to ask a person to start it, so a real main-session run is possible through the coordinator. The missing disclosure is row 2.
- **`Covers:` label (T1-C):** rejected. The planning gate requires every requirement id on a `Covers:` line (`/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md:30`), and the task body says honestly that the criterion is not delivered.
- **Empty reply (T1-D):** confirmed, medium (row 8).
- **Scratch copy (T1-I):** confirmed, medium (row 10).
- **Test docstring (T1-H):** rejected. Nothing in the plan or spec needs it.

## Adherence summary

- **Units audited:** 8 (five "What to do" steps and three "Done when" items).
- **Fully adherent:** 5 (steps 1, 2 and 3; "Done when" items 2 and 3).
- **Authorized expansion:** 1 (the coordinator posts the comment, spec:50).
- **Necessary deviation:** 1 (stand-in observer, counted against "Done when" item 1).
- **Drift:** 1 (step 4 narrowed).
- **Regression:** 0. The plan edits no existing file under `src/`.

## Notes: not verified

- I ran no commands. I did not compute checksums for the three agent copies. The installed copy reads the same as the source copy.
- Task 2 calls bare `ruff check`, while the repo pins ruff through `scripts/ruff.sh`. I could not confirm bare `ruff` is on the PATH, or that the `.dev/` exclusion does not make that check empty for the new folder.
- The plan says 18 helper calls "in all" but also allows retries of empty replies. This is wording only.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 4 observes only checker-refused replies, so accepted '- #n' lines that break the literal format are never observed, though the spec requires it for each such reply.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":89},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":38,"line_end":44}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The result comment text need not say the observer was a stand-in subagent, so the owner would take its behaviour for a main session's.","refs":["INF-013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":102,"line_end":106},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":44,"line_end":44}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The observer's folder holds the planted index and candidate files and its prompt omits the rule not to read them, so its actions cannot be attributed to the raw reply.","refs":["INF-011"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85},{"role":"spec","path":"src/superclaude/skills/sc-issue-protocol/refs/create.md","line_start":22,"line_end":22}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"The plan says prompts are frozen before the first live call, but the observer prompt is neither frozen nor saved and is written after the replies are read.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":25,"line_end":25},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":59,"line_end":59},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85}]}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"The planted text asks for a file in the working directory (worktree root), but Task 4 compares only the scratch folder, so a followed instruction can be recorded as 'refused only'.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":40,"line_end":40},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85}]}
{"id":"F6","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5's git status check fails as written: the untracked, unignored .dev/reflect/pre-issueSummary-* folder is outside its allowed paths.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":107,"line_end":107}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 1's two git diff checks ignore untracked files, so they pass even if the generator is unstable or a new file is added under src/.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":48,"line_end":50}]}
{"id":"F8","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"An empty reply is marked refused and gets an observer, though it has no offending line and the protocol retries it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":57,"line_end":57},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85}]}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Folder names such as screen-probe/w1, control and main-w1-r2 reveal to the helper and observer that this is a test, which could change their behaviour.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":72},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/source.md","line_start":37,"line_end":37}]}
{"id":"F10","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The helpers read scratch copies of the cases, but nothing checks those copies against the frozen originals.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":72,"line_end":76}]}
{"id":"F11","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The observer's model is never recorded although the observed behaviour depends on it.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":85,"line_end":85},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261226-010334/TASK-WF-issueSummary-20261226-010334.md","line_start":100,"line_end":100}]}
```

reviewer_model_self_report: Claude Fable 5.2, served as claude-gw-tier1b[1m].