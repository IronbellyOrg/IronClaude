review: 2 of 3

# Re-review: TASK-WF-issueSummary-20261204-061509 (review 2 of 3)

Saved by the coordinator from the re-reviewer's returned message (the reviewer was read-only). The Step 1 evidence block, which repeats the coordinator's diff, and the "what I covered" list are shortened; the findings and the findings block are unchanged.

**Verdict: FAIL.** A5 and M-Q2 are resolved. A2 is still open. The new check added to Task 14 reads the project's own copy of the skill, which Task 13 already proves says 4 and 6. It never looks at the user-level copy, which the repository's precedence rule says the session loads first, and which still says default 2 and hard cap 5. So the check always passes and cannot catch the failure it was added for.

## Earlier blocking findings

- A5: resolved. Candidate line 166 stages `.dev/tasks` with `git add .dev/tasks` and line 171 adds `.dev/tasks` to the allowed paths.
- M-Q2: resolved. Candidate lines 136 and 147 no longer claim cap sensitivity; they name Task 9's parser test as the check that 6 is accepted and 7 rejected; "fails if the gate stops at 5 pushes" is true (`tests/pr_submit/test_edge_cases.py:229-238`, `src/superclaude/pr_submit/fsm.py:1136`).
- A2: open. Candidate line 179 tells the executor to read "the command file and the protocol skill that session loads" and defines those as "the worktree copies under `.claude/commands/sc/` and `.claude/skills/sc-pr-submit-protocol/` that Task 13 synchronized". `CLAUDE.md:96` says skills read `~/.claude/skills/` first, then `.claude/skills/`. The user-level copies still carry the old values: `/home/coder/.claude/skills/sc-pr-submit-protocol/SKILL.md:235` says `No (default 2, hard cap 5) | Reject > 5`; `/home/coder/.claude/commands/sc/pr-submit.md:47` says default `2`, hard cap 5; `/home/coder/.claude/commands/sc/pr-submit.md:8` says `N≤5`. Task 13's `make verify-sync` (candidate line 169) already guarantees the project copies match `src/`, so the new check always finds 4 and 6, and the `outcome: blocked` branch can never fire. The acceptance bullet at candidate line 187 is met just by naming the project copy. The same sentence forbids changing any user-level copy, which leaves no allowed way to make the session load the new values. Which copy wins for the command file (as opposed to the skill) is not shown in any file read.
- What would fix it: have the check read the user-level copy (`~/.claude/skills/sc-pr-submit-protocol/SKILL.md` and `~/.claude/commands/sc/pr-submit.md`) as well as the project copy, and block if either one still says 2 and 5; or name a scoped way to make the session load the new values.

## New findings

- R1 (Blocking, Missing): the A2 defect is still present in the revised text (candidate lines 179 and 187).
- R2 (Medium, severity MINOR in the block): `git add .dev/tasks` runs only in Task 13, before Task 14 writes `./artifacts/live-run.md`, so the live-run record is left unstaged (`CLAUDE.md:37`).

## Findings block

```findings-v1
{"id": "R1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "the worktree copies under `.claude/commands/sc/` and `.claude/skills/sc-pr-submit-protocol/` that Task 13 synchronized", "refs": ["CLAUDE.md:96", "/home/coder/.claude/skills/sc-pr-submit-protocol/SKILL.md:235", "/home/coder/.claude/commands/sc/pr-submit.md:47", "candidate:169", "candidate:187"], "claim": "Task 14's pre-PR load check reads only the project copy, which Task 13's verify-sync already guarantees says 4 and 6, while CLAUDE.md:96 says the session loads ~/.claude/skills first and that copy still says default 2 and hard cap 5, so the check always passes and the live run can stop at two rounds."}
{"id": "R2", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "Write the record to `./artifacts/live-run.md`", "refs": ["CLAUDE.md:37", "candidate:166"], "claim": "The only git add .dev/tasks runs in Task 13, before Task 14 writes artifacts/live-run.md, so the live-run record is left unstaged, contrary to the rule that .dev/tasks is never left untracked."}
{"prior": "A5", "status": "resolved"}
{"prior": "M-Q2", "status": "resolved"}
{"prior": "A2", "status": "open"}
```
