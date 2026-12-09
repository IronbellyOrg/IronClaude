# Result: untagged post-release run for IronClaude master 51f0c9a1

Brief: `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/post-release-master-51f0c9a1.md`
Branch: `clayphi/post-release-master-51f0c9a1` (off `origin/integration`). Pull request: pending (the link is added after `/sc:pr-submit` opens it)

## What was done, per workstream

- **Run mode: additive, not ground-up.** The brief expected no prior manifest. The repository has two (`docs/testing/v5.0.0/` and `docs/testing/v6.0.0/`), so the protocol picks additive with `v6.0.0` as the baseline. Version label `master-51f0c9a1`, untagged, anchored to `51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998`; code metadata says 6.1.0 (release-integrity note).
- **A, user docs:** 28 files updated, 1 created (`docs/user-guide/ccsession.md`), 13 CHANGELOG entries added. Counts, retire list, saved copies, hooks, sweep, new CLI groups (`asks`, `contract`, `estimate`), new commands (`/sc:coordinator`, `/sc:spec-panel-stoprule`, `/sc:closeout`, `/sc:worktrees`).
- **B, technical docs:** 12 files updated, 2 created (`paid-tests.md`, `orchestration-cli-internals.md`). `CLAUDE.md` untouched. Text pinned by a hash test was left alone and listed as a gap.
- **C, install:** real install run in four throwaway homes (new user, upgrade from genuine 6.1.0, upgrade from genuine 5.0.0, `./update.sh` from a clone). Script `docs/testing/master-51f0c9a1/c-e2e-run.sh`, transcript `c-e2e-transcript.txt`.
- **D, user guides:** 13 (D01 to D13). **E, operator guides:** 12 (E01 to E12).
- **Verification:** four independent reviewers (A, B, D passed; E failed once on a safety finding in E05 Cleanup, fixed). Full test suite: only failures that also occur on a clean copy of `integration` (missing `.claude/` mirror, `ruff`, verify-sync, one Orca test), plus one this run caused and fixed.

## Install-test outcome

**RED, honestly.** Every install step of all four scenarios ended as designed (counts: master lays down 38 commands, 45 agents, 30 skills, 21 hook files, 15 core files). The script's last check, "the real home did not change", failed in all three full runs: `~/.claude/skills/ccsession-tag/MODEL-TIERS.md` was rewritten during runs 1 and 3 (run 3: to the exact bytes of the v6.0.0 and v6.1.0 file) and `~/.codegraph/telemetry-queue.jsonl` in run 2 (other sessions' codegraph servers; no longer checked). The session `model-tiers-v5-...` says it did not write the 23:22:36Z change. No installer step that ignores `HOME` was found at v5.0.0, v6.1.0 or the anchor, but a leak from the script cannot be excluded: the write falls in the same second as scenario 2's throwaway `superclaude update`, though run 2 did the same steps without a change. No further full install was run after run 3, and nothing in the real home was touched or restored. Details: report gap row 29.

## Gaps (33 in the report; the main ones)

Product text this run may not edit: `/sc:help` says six process levels (routing guide has three); two stale routing-guide rows; `orca-ide worktree create` is not blocked by the Orca worktree hook; `reflect --isolate-reviewers` misses a lone unstaged edit. Missing: no release note for the 1005 commits after v6.1.0; `PROJECT_INDEX` is a 4.3.5-era snapshot; no hand guide for `estimate`, `review` and 18 slash commands. Every guide step that needs a Claude session, GitHub, Orca or a paid model is marked UNVERIFIED. Full list: `docs/testing/master-51f0c9a1/post-release-report.md`.

## Left undone / left on the host

- Not run: any `/sc:` command, any GitHub or Orca write, any paid model call; the `pipx` route to the v6.1.0 tag; the full saved-copy clean-up.
- Not fixed on purpose: three pinned stale lines in `technical-architecture.md`; the RV-D and RV-E medium findings other than those listed as fixed in the report.
- Scratch left under `/tmp` by scanners, writers and reviewers (listed in their ledgers), and `/var/tmp/e03` (guide E03's working folder, outside `/tmp`, so not removed). The read-only anchor checkout `/tmp/pr-anchor-51f0c9a1`, its venv `/tmp/pr-anchor-venv`, `/tmp/pr-clean-baseline` and the run folders `/tmp/ic61-e2e.*` are removed or listed at the end of the run (see the pull request).
- Never done: merge, push to `integration` or `master`, tag, any change to workspace, Coder or settings files.
