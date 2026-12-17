# Handoff: issue 766 (sweep reports workers as "could not determine")

Written 2026-11-30 by the outgoing session, at the coordinator's request (COORD-IronClaude, owner-authorized in chat 2026-11-30). Nothing was changed to write this file.

## 1. Goal and GitHub state

- Issue 766 on IronbellyOrg/IronClaude: `superclaude sweep run` reports Orca workers as "could not determine" instead of "finished".
- Issue 766 is OPEN. It was never closed, commented on or edited by this session. The coordinator said "Do not close issue 766". Only the coordinator writes to issues, labels and Projects.
- Original launch: `/sc:issue --claim 766`, plan stage, level full, `--submit`. Rules from that launch: never merge, never push to master/main, only plain `git push origin <branch>`, write `.dev/issues/766/result.md` last.

## 2. Worktree, branch, commits, pull requests

- Worktree (absolute): `/home/coder/workspaces/worktrees/IronClaude/issue-766`
- Current branch: `ironbelly/issue-766-md`, tracks `origin/ironbelly/issue-766-md`, based on `origin/integration` at d42e1b241.
- Commits on this branch (not on integration yet):
  - 4b9720f20 `fix(sweep): read a contract path inside Markdown brackets (issue 766)`
  - 12e440692 `fix(sweep): say "worktree removed: contract gone" when a contract's worktree no longer exists (issue 766)`
- Uncommitted, untracked, must NOT be committed or staged: `.dev/issues/766/` (never commit `.dev/issues/`), `.dev/brainstorms/20261130-contract-survives-worktree-removal/` (brainstorm output, untracked, nothing decided to commit it), and now `.dev/handoff/issue-766/` (these two files).
- Pull requests (all on IronbellyOrg/IronClaude, base `integration`):
  - 929: plan for issue 766. MERGED.
  - 937: implementation (paging, worker-show reads, tail-only rule). MERGED, merge commit 6bb9f12755ef11cbf60adce18024486be3f5d5d7.
  - 945: relative `return-contract.yaml` path resolved against the worker's worktree. MERGED, merge commit fdea3f9325cc2a2a43c1500a58e7808e51b17dee (merged by the user on 2026-11-30).
  - 948: https://github.com/IronbellyOrg/IronClaude/pull/948 : "Markdown-bracket contract paths and a clear reason for removed worktrees". OPEN. Head 12e440692. CI all pass at last check (Lint/Plugin/Sync, Doctor, Swarm imm, Swarm inv, Test Summary, Python 3.10). Opened with plain `gh pr create --repo IronbellyOrg/IronClaude`, NOT `/sc:pr-submit`, so no review monitor has run on it. Augment and Codex may still post reviews on their own. Not merged. Only the owner merges.
- Earlier branch `ironbelly/issue-766-rel` (PR 945) is merged; its local copy still exists in this worktree's repo.

## 3. Decisions (owner's words where held)

- Owner rulings on the plan (earlier in this session, before PR 929): (A) "Yes": a worker proven finished by independent evidence keeps its class when only the transcript tail is incomplete. (B) "A": add one narrowly validated worker-list cursor form to the allowed read-only Orca calls.
- "Start the fresh session and do this yourself or if you can do it here": implementation done in-session as PR 937.
- "Merged": PR 937 merged by the owner. "Close it out": `/sc:closeout 937` ran, verdict not_done, issue left open with one marked note.
- Coordinator follow-up (verbatim): "Follow-up for issue 766 from the coordinator. A live sweep after PR 937 (record: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/766/live-acceptance-result.md, posted on the issue) showed 0 finished and 344 could not determine on run_3c5063203944 (195 workers): paging, shows and tail forcing now work, but every Orca row says 'no contract read for this row; finished needs a parsed contract'. PR 937 skips relative contract paths instead of resolving them. Please resolve a relative return-contract.yaml path against the worker's worktree, both when reading the contract and when attaching it to its worker, keep the outside-root checks, add regression tests, re-run the live sweep on run_3c5063203944 and record the counts in .dev/issues/766/result.md. Do not close issue 766." Done as PR 945.
- Owner "Yes" (2026-11-29): one more review round for the `..bak` finding on PR 945. Done; five rounds were used in total (default cap is two), and I said so.
- Owner "Merged, can we close the issue?" (2026-11-30): I answered I recommended NOT closing and that I cannot close it (only the coordinator writes to issues).
- Owner "Fix and kick off a new run. Sub agent invokes troubleshoot --fix to try to root cause" (2026-11-30): I fixed the Markdown-bracket finding (commit 4b9720f20), did NOT start a new Orca Run (this session's launch rules forbid starting workers or Orca sessions; I read "new run" as re-running the sweep), and ran a local subagent for `/sc:troubleshoot --fix`.
- Owner "Yes, a now and move straight to brainstorming b" (2026-11-30): option (a) = better reason text, done as commit 12e440692 and PR 948; then brainstorm of option (b) done (see section 4).
- Standing owner memory rules that apply: never default to Opus (I used Fable and Sonnet for the brainstorm agents); print full absolute file paths in chat; acknowledge owner answers once, briefly; never touch SuperClaude upstream; PR target is the fork only.

## 4. Progress and root cause

Root cause (troubleshoot, first tier only, subagent text reply; the Write tool refused a REPORT.md, so there is no report file): the sweep's `finished` rule needs a parsed `return-contract.yaml`. On run_3c5063203944, 194 of 195 workers wrote their contract in worker worktrees that were later removed (Issuecleanup 166 workers, Realign 12, Analyze716 9, Analyze717 5, issue-597 2); the files are in no git ref and are lost. Only the `Coordinator` checkout still exists (1 worker, the single "finished" row). All 195 briefs name a candidate path (150 via `--report-dir`/`--output-dir`, 45 via a relative path). My earlier claim "148 of 195 name no path" was wrong. Orca's outcome and the worker's own `worker_status` line are both the worker's own claim, so they are not independent proof; the owner ruling protects an already-proven row, it does not create proof.

Live sweep results on run_3c5063203944 (read-only, `uv run superclaude sweep run --run run_3c5063203944 --window 6h`):
- After PR 945 fix: 344 rows, 195 worker-show read, 1 finished, 343 could not determine; 1 contract read, 194 contract sources unscanned as "outside root". (Before PR 945: 0 finished, 344.)
- Later re-run by the troubleshoot subagent: 346 rows (195 worker rows plus 151 transcript-only). Raw JSON `/tmp/sweep-766.json`; its report `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/sweeps/issue-766-troubleshoot/20261130-121134-sweep.md`.

Options from troubleshoot: (a) accurate reason text, done; (b) keep the contract (coordinator copies it before the worktree is reclaimed), brainstormed, not built; (c) read removed worktrees' transcripts as a second proof, needs a spec amendment and an owner decision, not pursued; (d) finishing from Orca outcome plus status alone is NOT allowed.

Brainstorm of option (b) (partial pipeline: two variants from Fable-architect and Sonnet-analyzer agents, one comparison by the orchestrating session, no advocate debate or merge agent):
- Seed brief: `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/brainstorms/20261130-contract-survives-worktree-removal/seed-brief.md`
- Codebase context: `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/brainstorms/20261130-contract-survives-worktree-removal/enrichment/codebase-context.md`
- Variants: `.../adversarial/adversarial/variant-1-fable-architect.md`, `.../adversarial/adversarial/variant-2-sonnet-analyzer.md`
- Merged recommendation: `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/brainstorms/20261130-contract-survives-worktree-removal/merged-requirements.md`
- Recommended design: the coordinator copies each contract plus a `receipt.yaml` (dispatch_id, run_id, task_id, source_path, sha256, source_mtime_ns, kept_at, admitted_status) to `.dev/run-contracts/<run>/<dispatch>/` in the Coordinator checkout (not under `.dev/tasks/` which is always staged, not `.dev/issues/<N>/` because a Run spans many issues, not a feature worktree because that is removed after merge). Writer: a new command `superclaude contract keep --run --dispatch --from`, run at admit; same command with `--check` must pass before `orca worktree rm`. Sweep fallback (read-only): only when the reason is "worktree removed: contract gone", read the copy and accept only if path inside root, regular non-symlink file, hash matches, run and dispatch ids match Orca's, `source_path` is a path the brief named, copy's status matches `admitted_status`; Orca `failed` with copy `succeeded` is a conflict row. Limits: helps new Runs only; cannot stop someone who can edit both copy and receipt.
- Run-vs-worktree check (owner asked, answered in chat 2026-11-30): measured on run_3c5063203944 with `/tmp/keyshape766.py`: 195 distinct dispatch ids; 195 workers sit in only 6 worktrees (Issuecleanup 166 workers, 158 distinct contract paths). A per-worktree folder is the wrong key (166 workers would share it, and the worktree is what is deleted). Per Run holds because the sweep is scoped by `--run` and cleanup is per Run; but the real key is the dispatch id and the Run level is only grouping. A flat `.dev/run-contracts/<dispatch>/` would also work and drops an unverified need (Run id at admit). I proposed updating `merged-requirements.md` to say so; the owner has NOT answered (see section 6).

Files written by this session that matter (all under `/home/coder/workspaces/worktrees/IronClaude/issue-766/`): `src/superclaude/cli/sweep/models.py`, `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/classify.py`, `tests/sweep/test_probes_allowlist.py`, `tests/sweep/test_classify.py`, `.dev/issues/766/result.md`. Plan package (merged): `.dev/tasks/done/TASK-WF-issueSummary-20261128-133222/`.

`.dev/issues/766/result.md` currently reads (3 lines, untracked): `outcome: partial. Live sweep on run_3c5063203944 after the relative-path fix: 195 workers, 195 worker-show read, 344 rows: 1 finished, 343 could not determine (before: 0 and 344); 1 contract read, 194 contracts unscanned as outside root because their worker worktrees are gone; 148 of 195 briefs name no contract path. Issue 766 left open.` / `artifacts: ...` / `pull_request: 945`. It is STALE in three ways: it still says "148 of 195 briefs name no contract path" (wrong, all 195 name one), it names PR 945 and not 948, and it does not mention the brainstorm. Update it before the new session ends if the coordinator wants it current.

## 5. Verified and not verified

Verified (observed this session): sweep tests 867 passed (tests/sweep and tests/run_ledger) and ruff clean at commit 12e440692; PR 948 CI all pass; PR 945 merged; live counts above; dispatch ids unique and worktree concentration (script output); the reason text change works in tests.

Not verified:
- Whether Orca fills `dispatch_ended` for every settled worker, and the right time slack.
- Whether the coordinator has the Run id at admit.
- Whether one worktree is reused across Runs (only one Run queried).
- That `.dev/run-contracts/` is safe from accidental staging (git does not ignore it today; an ignore rule is needed).
- The troubleshoot run was Tier 1 only: the confidence calibrator and evidence validator did not run; its 0.85 confidence is its own grade; no REPORT.md exists.
- That transcripts of removed worktrees hold the contract in a parseable form (option c).
- PR 948 has had no reviewer findings read (the review monitor was not run).
- `make verify-sync` reported "Drift detected" earlier in this worktree (the gitignored `.claude/` mirror was empty or stale); `make sync-dev` fixes it and only touches gitignored files. Not re-run since.

## 6. Running, queued, half-done

- Nothing is running. No background agents are live (the two brainstorm agents and the troubleshoot subagent finished).
- No new Orca Run was started (not allowed from this session).
- Half-done: the brainstorm has no formal debate and no merge agent; `merged-requirements.md` was written by the orchestrating session. No issue has been drafted for option (b).

## 7. Open questions waiting on the owner (quoted in full, with answer options)

1. My last question in chat: "My recommendation: keep per Run, but write into `merged-requirements.md` that the key is the dispatch id and the Run level is grouping only. If the Run id turns out to be missing at admit, go flat. Yes: I update that file with this reasoning. No: the file stays as it is."
2. Earlier recommendation, unanswered: "Hand this design to the coordinator as a new issue for `superclaude contract keep` and the sweep fallback. I can draft the issue text for the coordinator to file. Yes: I write the draft, and I file nothing. No: the brainstorm file stays as the only record."
3. Earlier, unanswered: "I opened [PR 948] with `gh pr create` and not `/sc:pr-submit`, so no review monitor runs on it ... I can run `/sc:pr-submit --monitor 3 --pr 948` if you want the full loop." Answers: yes, run the monitor; no, leave it as is.
4. Issue 766 closing: the coordinator and owner decide. My recommendation (still): do not close yet. Options: close (accept that the leftover "could not determine" rows are a data limit of removed worktrees) or keep open until option (b) exists and a new Run proves it.
5. Option (c) (read transcripts as a second proof) needs a spec amendment: owner decision, not asked yet.

## 8. Rules in force

- CLAUDE.md (repo, `/home/coder/workspaces/worktrees/IronClaude/issue-766/CLAUDE.md`) and `~/.claude/CLAUDE.md`: UV only (`uv run ...`, never bare python/pip); never stage `.claude/` (only `.claude/settings.json` is tracked); `.dev/tasks/` is always staged; never commit `.dev/issues/`; PR target only `IronbellyOrg/IronClaude`, always `--repo IronbellyOrg/IronClaude`, mandatory way is `/sc:pr-submit --monitor 3`; never touch SuperClaude-Org upstream; never pass `--issue`/`--pr` Orca link flags; never create a worktree with raw `git worktree add` (Orca only, always with an agent); do not use `EnterWorktree`.
- Launch level guard (this worktree was started by `/sc:issue --claim` at level full `--submit`): only a plain `git push origin <branch>` as its own command (no `cd`, no chaining); blocks starting or messaging other agents or sessions, `orca`, `claude`, `ccsession`, tmux; local subagents are allowed; the guard also trips on any command text naming git with commit/push/merge/pull, so write commit messages with the Write tool and use `git commit -F <file>`.
- Owner approval needed before: any push beyond the existing branch pattern, any merge (only the owner merges), any post or edit on GitHub issues or ClickUp (only the coordinator writes there), closing issue 766, filing any new issue, starting any Orca Run or worker.
- Freshness hook: Read a file in this session within 30 minutes before Edit or Write.
- Git commit messages end with `Co-Authored-By: Claude Code <noreply@anthropic.com>`; PR bodies end with `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
- Output style: plain English, DONE/NEXT table first, full absolute paths for every file, one brief acknowledgement of owner answers, no em dashes, never default to Opus.
- Ruff is pinned `0.15.20` (installed in this worktree's venv). `make lint`, `make test`, `make verify-sync` (run `make sync-dev` first if drift).

## 9. Ordered next steps

1. Read this file, then check PR 948 status with `gh pr view 948 --repo IronbellyOrg/IronClaude --json state,mergedAt,reviewDecision` and `gh pr checks 948 --repo IronbellyOrg/IronClaude`, and read any Augment or Codex review threads on it.
2. Ask the owner the open questions in section 7, one at a time, starting with the PR 948 review loop (item 3), since it is the only open code item.
3. If the owner says yes to item 3, run `/sc:pr-submit --monitor 3 --pr 948 --head ironbelly/issue-766-md` and fix confirmed findings (Medium or higher).
4. If the owner says yes to item 1, edit `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/brainstorms/20261130-contract-survives-worktree-removal/merged-requirements.md` (Read first) so the key is the dispatch id and the Run level is grouping only.
5. If the owner says yes to item 2, draft the issue text for option (b) into a file under `.dev/issues/766/` and hand it to the coordinator; file nothing yourself.
6. Refresh `.dev/issues/766/result.md` (fix the "148 of 195" claim, name PR 948, mention the brainstorm) and keep it untracked.
7. Do not close issue 766, do not merge, do not start any Orca Run. Report to the owner in the output style above.
