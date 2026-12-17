# Findings: issue #815 (W7, narrower GitHub token scope for the poll, FU-3)

Checked 2026-11-24 on branch `ironbelly/Analyze717` at `f2894fc44` (master content). Code path read: `src/superclaude/cli/issue_watch/`. Plan files read from `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/`.

## Relevancy

The need is still real but dormant: it waits for its own trigger, and nothing has fired it.

- Nothing for it exists on master. `grep` for `GH_TOKEN`, `GITHUB_TOKEN`, `fine-grained` over `src/superclaude/cli/issue_watch/` finds no hit. The poll calls plain `gh` (`github.py:250` `argv_user`, `github.py:256` `argv_discover`, `github.py:279` `_argv_rest_page`, `github.py:313` `_argv_graphql`), and `SubprocessRunner.run` (`runner.py:67-110`) passes no `env=`, so the child inherits the process environment and the `gh` login.
- The runbook already names the login model: `docs/designs/issue-watcher-setup.md:11-23` (section 1.1, `gh auth status`, `gh auth refresh -s read:project`) and lists FU-3 as "When you move off the CLI login" (`docs/designs/issue-watcher-setup.md:670`); same row in `docs/designs/issue-watcher.md:862`. The Project id check is also parked on FU-3 (`docs/designs/issue-watcher-setup.md:105`, `docs/designs/issue-watcher.md:139`).
- The trigger ("when the owner moves off the CLI login") has not happened as far as the open issues show. The nearest live thread is open issue #722 (the owner and AI helpers share one GitHub login; a separate agent account is one proposed solution). Whether the owner has decided there is UNVERIFIED (I read only its title and a grep of its body).
- The poll is already read-only on GitHub (`DECISIONS`/`debates/D09/VERDICT.md:69`: "The poll stays read-only on GitHub"), so a token without write scope is feasible in principle. UNVERIFIED: I did not run a cycle with a real fine-grained token. UNVERIFIED: whether fine-grained tokens can read the Project (v2) fields the poll needs; this is exactly what FU-3 says to confirm (`docs/designs/issue-watcher-setup.md:670`).
- Merged PRs touching the area do not cover it: #447, #448, #591, #707, #759 (`git log` of `issue_watch/`).

## Value

- Gives: the poll would hold no write power, so a bug or a leaked cron environment cannot comment, label or assign. Gives the runbook a stated list of scopes (today only `read:project` is named).
- Depends on it: a separate agent identity (#722) and a second approver (W10, #818) would both want a poll token that differs from the owner's login.
- Without it: the poll runs with the owner's full CLI login. That is a standing risk but not a breakage, and the code already never writes.
- Real risk to design around: if the narrow token sits in the cron environment, the session the poll launches may inherit it. That session runs `/sc:issue --claim`, which must write (assign, comment). Whether Orca passes the poll's environment to the launched terminal is UNVERIFIED (`launch.py` runs Orca through the same env-less runner). A narrow token could therefore silently break claims.

## Contradictions

none found with a decision. Checked: `DECISIONS.md` and `SPEC.md` (grep for `token`, `CLI login`, `GH_TOKEN`: no row decides the poll's credential); `debates/D09/VERDICT.md:69` supports a read-only poll; `~/.claude/WORKER-CONTRACT.md` WC-9 limits outward actions of workers, not the poll's credential.
One tension to state, not a contradiction: the item says "a token that cannot write to any repo" while the launched claim session needs write (see Value). The item's "Done when" does not say which process gets which token.

## Conflicts with other open issues

- #722 (shared GitHub login): blocked by. That decision is the trigger for W7; build nothing before the owner answers it.
- #818 (W10, permissions of launched sessions / second approver): overlap. Both depend on how identity and tokens are split.
- #823 (W15, runbook update after the live test): overlap. Both edit `docs/designs/issue-watcher-setup.md` section 1.1; do the scope text once.
- #813 (W5, live firing tests): none that blocks, but the live test is where the scope list would be captured.
- #774 (docs refresh of watcher docs): overlap in the same files, no contradiction.
Checked `gh issue list --state open` (titles); no duplicate of W7 found.

## Recommended priority

P3: the umbrella review says W7 is built only when its trigger occurs (`#717` review, point 5), and the code is already read-only.

## Recommended complexity and size

simple, S: most likely no code (the `gh` CLI reads its token from the environment; UNVERIFIED here, not run), only a runbook scope list and one live cycle; becomes medium if `check-config` must verify the scopes.

## Suggested action

keep open with changes: (1) make #722 the stated blocker; (2) add to "Done when" that the token the launched claim session sees must still allow its writes (or is not inherited); (3) say that the scope list goes into `docs/designs/issue-watcher-setup.md` once, with W15.
