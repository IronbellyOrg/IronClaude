## Accuracy check for #949

**Verdict:** out_of_date

Checked against `origin/integration` at 8920e4c9b, and the pull requests merged since the issue was opened (0, list truncated: no).

| # | Claim in the issue (quoted) | Status today (still true / changed / gone) | Evidence (path:line, PR #number or commit) |
|---|---|---|---|
| 1 | "The watcher alerts the coordinator when an issue meets the four criteria ... A claim worker handles the claim" | changed: the watcher does not alert the coordinator and no coordinator spawns a claim worker. The watcher itself runs `orca agent launch --agent claude --worktree path:<Coordinator worktree> --surface terminal --prompt "/sc:issue --claim N --pipeline <level> --stage <stage>"`, so the claim agent runs in the Coordinator worktree. The watcher does not always pass `--pipeline none`: it maps the Project Pipeline field (None, Worktree, Full, Full Submit) to the `--pipeline` text. | `src/superclaude/cli/issue_watch/launch.py:64` (PIPELINE_ARGS), `:121`-`:142` (build_claim_prompt), `:145`-`:166` (launch_argv); `src/superclaude/cli/issue_watch/cycle.py:1295` (prompt built from the revalidated item); `cycle.py:1172`-`1176` (level_gated only when GOVERNED_LEVELS_ALLOWED is False; it is True at `launch.py:49`) |
| 2 | "at worktree and full levels its launched agent becomes a second coordinator" | still true in effect, with a different mechanism: the claim agent (in the Coordinator worktree) runs Wave 7 (create or reuse `issue-<N>` worktree, copy the issue folder) and Wave 8 (launch a new agent in that worktree) for any level except none. That launched agent runs the stage command and owns the work; the primary coordinator is not involved. The issue's word "coordinator" is loose: the code calls it "its own agent". | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:99` (none ends the claim, no Wave 7 or 8), `:103`-`:120` (Wave 7), `:122`-`:139` (Wave 8); `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1739` (cmd_launch), `:1826` (`orca agent launch --agent claude --worktree`) |
| 3 | "The current coordinator contract starts no worker for those levels." | still true | `src/superclaude/core/WORKER-CONTRACT.md:314` ("Claims at the other levels (`worktree`, `full`, `full submit`) launch their own agent ... the coordinator starts no worker for them"); also `:311` (one coordinator per project owns every watcher-claimed issue) |
| 4 | Cited `WORKER-CONTRACT.md:298`-`305` | changed: line numbers moved; the "Issue pipeline duties" section is now at 309; the `none`-level adoption and worker start are at 313 and 316 | `src/superclaude/core/WORKER-CONTRACT.md:309`-`316` |
| 5 | Cited `claim.md:99`-`126` for Waves 7 and 8 | changed: Wave 7 starts at 103 and Wave 8 at 122, running to about 139; the none-level coordinator handoff paragraph is at 101 | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:101`, `:103`, `:122`-`:139` |
| 6 | Cited `scripts/orca_worktree.py:29`-`58`: "copies claim data before launching an agent and applies launch enforcement" | still true (module docstring; the worktree create carries no agent so the copy happens first; launch runs the IR-4 preflight and refuses with W-ENFORCEMENT-ABSENT) | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:29`-`58`, `:636` (cmd_worktree), `:1739` (cmd_launch) |
| 7 | Cited `issue_pipeline/brief.py:52` as the "coordinator worker-brief construction" integration point | still true | `src/superclaude/cli/issue_pipeline/brief.py:52` (`build`); stages `research, spec, plan, debug` only, no implement and no level slot (`brief.py:19`) |
| 8 | Cited `issue_watch/predicates.py:347` as "watcher candidate ordering" | changed: line 347 is inside `implement_source_check` (337-355). Candidate ordering is `eligibility_order` at line 433. | `src/superclaude/cli/issue_watch/predicates.py:340`, `:433` |
| 9 | Fix approach: "inspect `src/superclaude/cli/issue_pipeline/` and `src/superclaude/cli/issue_watch/` for integration changes" | the one watcher change point is the launch step: the watcher launches into the Coordinator worktree itself, so the handoff to the primary coordinator needs either a new message or a new Status in the claim flow; the prompt pattern is closed by a regex | `src/superclaude/cli/issue_watch/launch.py:34`-`:38` (PROMPT_PATTERN), `:145`-`:166` |
| 10 | Test plan names `tests/skills/test_issue_orca_worktree.py` and `tests/issue_watch/` | still true: the files exist | `tests/skills/test_issue_orca_worktree.py`, `tests/issue_watch/test_launch.py`, `tests/issue_watch/test_cycle.py` |

### Merged pull requests that touch this issue

| PR | Title | Relevant files | Effect on the issue |
|---|---|---|---|
| None | None merged after the issue was created | Not known yet | None |

<!-- sc:issue:accuracy-check -->
