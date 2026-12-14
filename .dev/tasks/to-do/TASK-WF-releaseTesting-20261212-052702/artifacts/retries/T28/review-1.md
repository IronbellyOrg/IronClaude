# t28 review: CHANGELOG, commands.md, design copy

Verdict: PASS (no Blocking finding)

## Findings

### M1 (Medium): CHANGELOG last bullet states a CLAUDE.md edit that is not in the tree
`CHANGELOG.md` added line 13 (the last bullet) says the `promote.sh` temporary checkout "is added to the list of internal temporary checkouts in the repository `CLAUDE.md`". The working-tree `CLAUDE.md` is unchanged and has no `promote.sh` text (grep: no match), so today the sentence is false. I do not report the missing edit (taken out on purpose, saved as `/tmp/rt-diffs/claudemd-promote.diff`). The point is the CHANGELOG sentence: if this diff lands before the CLAUDE.md patch, the changelog describes a change that has not happened. Fix: land the CLAUDE.md edit in the same pull request or before it, or drop that half of the sentence until it lands. The never-as-worker half is true (see checks).

### N1 (Note): "pull request A" is an internal label
CHANGELOG line 12 says "shipped in the separate pull request A". A changelog reader does not know what "A" is. Better to name the pull request number once it exists. The facts are right (see checks).

### N2 (Note): "writes the Release Candidate Record" (commands.md, step 5)
`record.sh build` only prints the record and verdict and writes nothing on GitHub (its header: "It writes NOTHING on GitHub"). `post` is what posts it. "builds" (the CHANGELOG wording) is exact; "writes" is loose but not false.

### N3 (Note): commands.md "Last Updated" line and count anchor
Line 9 still says "checked against `master` commit `51f0c9a1`" while line 11 now says "`master` ships 39". At `51f0c9a1` the count was 38 (the new command is on this branch, not on master yet). It becomes true on merge; the Last Updated line could be touched then.

### N4 (Note): other docs still say 38, but each is anchored to a commit
`docs/getting-started/installation.md:367` (table column "`master` (commit `51f0c9a1`)"), `docs/getting-started/upgrading.md:216`, `docs/developer-guide/technical-architecture.md:24 and :48` ("counts are for `master` at commit `51f0c9a1`"), plus `docs/testing/**` run records. All name the anchor commit, so they are historical snapshots, not stale claims. No unanchored "38 commands" found in docs, README files or tests (grep over docs, root .md, src/superclaude md, plugins md, tests).

## What I checked (all passed unless listed above)

- Design copy: `cmp .dev/designs/20261210-release-testing/design.md docs/designs/sc-release-testing.md` identical.
- Tests: `uv run pytest tests/docs tests/core -q` gave 416 passed, 1 skipped.
- Dashes: no em or en dash in any added line of `/tmp/rt-diffs/t28.diff`.
- Hand count: files in `src/superclaude/commands/` are 40 `.md` minus `README.md` = 39 commands (v6.1.0 tag: 35 `.md` minus README = 34, so the old 34 is right). Files new since the tag: closeout, coordinator, release-testing, spec-panel-stoprule, worktrees = five, matching "five commands" and the list. Real index rows (lines 34 to 117, rows starting with `/sc:`) = 39, and the sorted row names equal the sorted command file names exactly. No duplicate row.
- Index row: placed after `/sc:closeout` in UTILITIES (same group as closeout); anchor `#screlease-testing---test-a-release-candidate` matches the new heading `### /sc:release-testing - Test a Release Candidate`. The row says "added after the `v6.1.0` tag" like the spec-panel-stoprule row does.
- Section vs closeout pattern: same order (When to use, Syntax, Options table, What it does, What it writes, The result, Who may run it, Examples, MCP servers), plus extra "What it will not do" and "Related". It sits after `release-split` in the detail part (closeout's own section is not adjacent either); acceptable.
- Command facts vs `commands/release-testing.md`, `SKILL.md`, `refs/run.md`, `refs/promote.md`: flags `--commit <sha>` (7 to 40 hex, default tip of development, another-commit run not replaced) and `--team <path>` (team file or pointer file, default file, owner names people when missing) match; usage-stop list matches (unknown, no value, repeated, bad hex, `--team` starting with dash, non-flag); max 2 fix cycles and 3 passes, never a fourth; the one question before filing (who each issue is assigned to); go or no-go asked once in chat; GO only over PASS, NO-GO always allowed; `next` is `/sc:release X.Y.Z` only after `RECORD ok`; the 13 result block keys match `templates/result.md` (status, candidate, parent, promotion_pr, passes, rows, verdict, owner_decision, record_check, human_open, escalations, stop, next); Will Not list (no hand merge, no approval, no bypass, only `origin`, no branch name typed, no `human` row run, no `safety` waiver, no waiver without quoted words, no PASS over open Blocking, no typed verdict or edited record, no GO over FAIL, no trigger label / Approved / Pipeline, no Coder repo write, no secret) matches; verdict words PASS, FAIL, ESCALATE match `record.sh build` (exit 0, 10, 11).
- Script facts: subcommand names and counts match the headers: `promote.sh` check, run, merge; `file-tests.sh` propose, open, rows; `record.sh` result, build, post, check. All take the three role values as arguments, never read the identity file and type no branch name (`check` takes only `--staging`; the header says so). Only Wave 0 of `SKILL.md` reads the identity file. Templates (catalogue, parent-body, test-body, record, result) are in `templates/`.
- Not built: identity file, staging branch, Coder test template are prerequisites P4, P1, P5 in the design, and `no_staging` refuses when the staging branch is absent, so "separate items" is right.
- `issue_prepare.py`: argparse has `--assignee`, `--no-assign`, `--no-label`, `--complexity`, `--priority`, `--iteration` (only `current` accepted); `MAX_CALLS = 30` now; `git log -S` shows `MAX_CALLS = 20` was removed in `38c9867d2` (so "from 20 to 30" is right) and the flags came in `38c9867d2`, `49a35e1d8`, `a60fdd6c1` on branch `clayphi/issue-1267-flags`, which this branch contains. `refs/prepare.md` line 24 says "at most 30 GitHub calls" and line 16 lists the new flags.
- Never-as-worker list: the working-tree `src/superclaude/core/WORKER-CONTRACT.md` (uncommitted diff, line 24) now lists `/sc:release-testing`, between `/sc:pm` and `/sc:sweep`. True against the working tree.
- Design file is untracked (not staged); I did not edit, stage or commit anything.

Report path: /tmp/rt-diffs/t28-review.md
