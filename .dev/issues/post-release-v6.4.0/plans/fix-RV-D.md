# fix-RV-D: fixes for RV-D findings F1 to F8 (docs/testing/v6.4.0/user/ only)

Source review: /tmp/pr-640/review/RV-D.md
Scope: guides in /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/user/ only. No git add/commit/checkout. `git status --short | wc -l` is 42 before and after.

## Per-finding result

### F1 (BLOCKING): APPLIED (D15-spec-panel-stoprule.md)
- Re-read stoprule.py: `:470` nonce from `random.SystemRandom().getrandbits(64)`; `:652-654` seed = sha256(nonce|review|seal); `:977-991` `rng.shuffle(cands)` and `rng.shuffle(windows)`. The review is right.
- Step 4 expected result: the two fixed H-lines are now `spec lines <range> (unclaimed): ...` and a sentence after the block says H1 and H2 are one item for `spec lines 1-5` and one for `spec lines 6-7`, order random, judge on the two ranges in either order (cites `stoprule.py:654-674,977-991`).
- The prose after the block ("the two H-items are the unclaimed line ranges") now says "the two unclaimed line ranges (1-5 and 6-7), in random order".
- Later steps checked: Step 5 hand-writes `H1` and `H2` both `real:false` (order-independent); Step 8 collects ids with `grep -o '^[AH][0-9]*$'` (order-independent); the Step 8 prose only says "two unclaimed ranges". Nothing else assumed the order.

### F2 (MEDIUM): APPLIED
- Each named step now opens its Expected result with `UNVERIFIED (not run: needs ...)` as the first sentence:
  - D06 Step 9: `needs GitHub`; Steps 10 to 17: `needs GitHub and a Claude Code session`.
  - D05 Steps 9, 10, 11; D08 Steps 15, 16, 17; D15 Steps 9 to 13 (one replace-all, 5 hits); D16 Steps 9 to 17 (one replace-all, 9 hits): `needs a Claude Code session`.
- Other guides with a bare `UNVERIFIED` result (D09, D10, D11, D13, D02) were not named by the review and were not touched.

### F3 (MEDIUM): APPLIED
- D06 Step 9: the `test -e marker || echo STOP` line plus the two unconditional `git push` lines became `if test -e /tmp/d06/repo-created-by-this-guide; then git push -q origin main && git push -q -u origin "$B"; else echo "STOP: ... (the pushes below were skipped)"; fi`. The pushes cannot run unless the marker exists (the marker is only written in the same `&&` chain as `gh repo create`).
- D06 Step 8 and D03, D04, D05 (the `|| { echo ...; false; }` form): added to the `**Do:**` line "Run the first line of the block on its own first; if it prints STOP (or `remove ... first` in D03/D04/D05), stop and do not run the rest". D06 Step 8's message also now says `STOP`.
- D08:136, D09:228, D10:177, D12:199, D13:163, D15:97, D16:85: the same sentence was added to the `**Do:**` line above the block ("run the first line of the block on its own first; if it prints `STOP`, stop and do not run the rest").
- Not done: D07:186 uses the same `|| { echo ...; false; }` form but the review did not name it. Left as is.

### F4 (MEDIUM): APPLIED, in a different form than "`|| return`"
- `cd X || return` does nothing in a pasted interactive block (bash prints an error for `return` outside a function and the next line still runs). The named blocks now read `cd X && { <rest of block> }`, which skips the whole group if the `cd` fails; a one-line sentence under each block says so. For the two deletes an absolute path is used too: `rm -- /tmp/d16/repo/.git/index.lock` and `rm -- /tmp/d13/repo/.claude-audit/SCOPE.md`.
- Sites: D16 the four-branch loop (Step with `integration|staging|main|master`), D09 Step 13 (`app.txt` add, reset, checkout), D13 (`.claude-audit/SCOPE.md`).

### F5 (MEDIUM): APPLIED
- D09, D10, D13 closing prose: `rm -rf "$TH"` is now `case "$TH" in /tmp/*) rm -rf -- "$TH";; esac` (still says it removes only a `/tmp/` path).
- D01 Step 22: `rm -- "${H:?}/home/.claude/agents/rf-team-lead.md"`. D01 Step 26: `rm -f -- "${T:?}/shims/pipx"`.

### F6 (NOTE): APPLIED (D16-git-modular-ops.md), after re-reading SKILL.md
- `src/superclaude/skills/sc-git-protocol/SKILL.md`: `:56` is the "Every verb prints one JSON object ... Exit codes" paragraph; `:61` is step 2 "Preflight" with the refuse list; `:62` is step 3 "Plan" (`stage-plan`, `add_argv`, `commit_argv`); `:58` is the heading "Per-invocation flow for a write"; `:52` is "The helper is ...".
- D16 changes: exit codes `:52` to `:56`; the two protected-branch cites (Step prose and edge-case row) `:56` to `:61`; the plan-step cite `:58` to `:62`. Same numbers as the review. Other D16 SKILL.md cites (`:50`, `:66`) were not flagged and not changed.

### F7 (NOTE): APPLIED, with two numbers that differ from the review
- D07 lines 5 and 9: `orca_tab_file` starts at `ccsession:736`, `orca_tab_prune` at `:744`, `orca_tab_session` at `:775`; the last of the three ends with `}` at `:811` (`:810` is its `return`). The cites now say 736 to 811 (review said 736-810).
- D14 line 7 and line 67: the loop `for _name in (` is at `__init__.py:19` (review said 20) and ends at `:38`. Both cites now read `:19-38`; line 7 now says the loop covers eleven module names (`lint_cmd` and `estimate_cmd` among them), skips absent modules, and nine are present (`ls src/superclaude/cli/review/*_cmd.py | wc -l` = 9).

### F8 (NOTE): APPLIED as a note, not as a command change
- D01 Step 12(c) runs in the tester's own shell through the guide's `sc` function against `retention.py`; replacing `python3` by `uv run python` would change which interpreter the helper is tested with. The comment line of block (c) now says: "Run this block in your own shell, not through a Claude Code Bash call (the project's UV-only hook refuses a bare `python3` there; D08 Step 3)."
- D07 lines 16, 17, 25 list `python3` only as a requirement; no D07 step runs bare `python3` (grep of D01 and D07: the only commands are D01 :322, :324, :326). No D07 change.

## Verification

- `uv run pytest tests/docs -q`: 145 passed, 1 skipped (same as the reviewer's baseline).
- `grep -c 'search_depth\|max_results' D02-mcp-servers.md` = 0.
- D15 Step 4 re-run three times (Step 3 `begin`, the Step 4 commands, then Step 5, in fresh `mktemp` folders against this tree's `stoprule.py`; folders removed after): runs 1 and 2 printed `H1 = lines 6-7`, `H2 = lines 1-5`; run 3 printed the reverse. All other Step 4 lines (dry-run line, seal lines, `exit=0`, `grade-prep: nothing to grade`, `verdict: FAIL reason=incomplete`) matched the guide in all three runs; the new wording holds in both orders. Step 5 (`apply-audit`, `finalize`, `check: ok, verdict: PASS`) also passed in all three.
- Only files in docs/testing/v6.4.0/user/ were edited; no `git add/commit/checkout`; the real `~/.claude` was not touched.
