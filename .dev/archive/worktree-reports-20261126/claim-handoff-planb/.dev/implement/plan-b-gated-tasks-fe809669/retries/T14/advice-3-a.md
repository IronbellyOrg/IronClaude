model: claude-opus-5-5 family: claude rung: top (tier unknown)
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T14.AC1 | Not missed. Review 1 found it met (review-1.md:2), and review 2 found no fault with it (review-2.md:3-5). The chain test is attempt-2.diff:342-350. | Keep `test_bound_send_ask_implement_blocked_release_implement_allowed` and the `_bind_worker` marker plus pending binding (attempt-2.diff:230-234) unchanged. |
| T14.AC2 | Not missed (review-1.md:3). The allowed sends and asks are attempt-2.diff:249-264. The publishing blocks are attempt-2.diff:328-339, and the other orca verbs are attempt-2.diff:311-325. | Keep these tests. All 8 allowed commands in attempt-2.diff:252-259 must still pass under the new check. |
| T14.AC3 | Both attempts check the address on `ws`, the guard's normalised words (attempt-2.diff:165-171). Those words are not the shell's argument list (review-1.md:7; review-2.md:4-5). The LL_RE_SIMPLE patch (attempt-2.diff:162-164) only gates the raw form. It accepts any text inside quotes, but the normalised view still turns a quoted `; & | ( )` or newline into a segment break. So `--question '(x)' --to dispatch:other` passes the regex, and the `--to` lands in a segment with no `orca` word, which the loop at attempt-2.diff:165 never scans. The tested allowed case `'may I proceed? (yes or no)'` (attempt-2.diff:258) shows the regex accepts such quoted text. | Once the raw-form regex passes, split the raw `cmd` into its real arguments: each match of LL_RE_TOK, separated by one or more spaces, with the outer quotes stripped. Run the address rule on that list only, never on `ws`. |
| T14.AC4 | Not missed (review-1.md:5). The release is attempt-2.diff:117-145; the forged release blocked as LL-TAMPER is attempt-2.diff:353-361. | Keep release.py, the cli.py `release-worker` verb and both tests unchanged. |
| T14.AC5 | Review 1 found it met (review-1.md:6). However, the attempt edited an existing case, `"orca orchestration send x"` → `--to dispatch:x` (attempt-2.diff:183-184). | With the new check, a bare word after the verb that no option takes is ESCAPE. That keeps `orca orchestration send x` blocked, so restore the original line at tests/hooks/test_launch_level_guard.py:3108. Keep the plugin copy byte-identical. |

differs-by: the coordinator-only address rule reads the real argument list taken from the raw command (once LL_RE_SIMPLE passes) and no longer reads the guard's normalised segment words `ws`.

steps:
1. In `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/src/superclaude/hooks/scripts/launch-level-guard.sh`, keep the `'orchestration send' | 'orchestration ask')` branch, LL_RE_TOK and LL_RE_SIMPLE. If `cmd` fails LL_RE_SIMPLE, add ESCAPE and skip the rest of the branch.
2. Otherwise split `cmd` into a list: `rest=$cmd`; strip leading spaces; then repeatedly match `^(TOK)` with `[[ $rest =~ ^\(${LL_RE_TOK}\)( +|$) ]]`, where TOK means LL_RE_TOK. Requiring spaces or the end after each token rejects quotes glued to a word. Take BASH_REMATCH[1]; if it starts with `"` or `'`, drop the first and last character; append it and cut the matched length from `rest`. If anything is left unmatched, add ESCAPE.
3. Check that list: element 0's basename must be exactly `orca` (so no `NAME=value` prefixes), and the first two words that do not start with `-` must be `orchestration` then `send` or `ask`. Any other shape is ESCAPE.
4. Read the words after the verb in order. `--to` must be followed by a value matching `^run:[A-Za-z0-9_-]+$`; `--to=V` needs the same V. Any other word starting with `--to`, plus `--run` and `--run=*`, is ESCAPE. Any other `--opt` takes the next word as its value unless that word starts with `--`; `--opt=v` stands alone. A word that is neither an option nor an option's value is ESCAPE. Delete the old `ws` loop.
5. Copy the source guard byte-for-byte to `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/plugins/superclaude/hooks/scripts/launch-level-guard.sh`.
6. In `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard.py`, restore `"orca orchestration send x",` (undo attempt-2.diff:183-184).
7. Add these cases to the blocked list in `/home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb/tests/hooks/test_launch_level_guard_worker.py`, each expecting LL-ESCAPE:
   - `ASK + " --question '(x)' --to dispatch:ctx_o"`
   - `HEARTBEAT + ' --body ";" --to "@all"'`
   - `HEARTBEAT + " --body 'a\nb' --to dispatch:ctx_o"`
   - `HEARTBEAT + ' --phase "a|b" --to=@all'`
   - `HEARTBEAT + " '--to' 'dispatch:ctx_o'"`
   - `"X=1 " + HEARTBEAT`
   - `"orca orchestration send x"`

   Keep every existing case.
8. Run `uv run pytest tests/hooks/ -k launch_level -v` and `uv run pytest tests/issue_pipeline/test_release.py -v`. Then run `make sync-dev`; do not stage `.claude/`.

I did not check whether orca accepts short or shortened forms of `--to` (for example `--t`); the new check does not cover them. Rejecting any word that is not attached to an option could block a real argument the worker brief in Task 15 might use.
