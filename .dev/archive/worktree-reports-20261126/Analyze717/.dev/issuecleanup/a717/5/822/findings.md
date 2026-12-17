# Findings: issue 822 (W14, check-config refuses a state folder that is not on a local disk, FU-12)

Checked 2026-11-24 against master f2894fc44 in `/home/coder/workspaces/worktrees/IronClaude/Analyze717`. Command run: `/sc:analyze src/superclaude/cli/issue_watch --focus architecture --depth quick` (report: `.dev/issuecleanup/a717/5/analyze/analyze-report.md`).

## Relevancy

The item is half built already, and its text is stale on that point.
- Network half exists. `src/superclaude/cli/issue_watch/cycle.py:49-52` defines `NETWORK_FS_TYPES` (`nfs`, `nfs4`, `cifs`, `smb3`, `sshfs`, `fuse.sshfs`, `9p`); `cycle.py:149-183` (`fs_type_of`) finds the filesystem type from `/proc/self/mountinfo`; `cycle.py:293-295` raises `config invalid: state_dir is on a network filesystem` when it matches; an unreadable mountinfo skips the check (`cycle.py:207-208`).
- `check-config` reaches it: `src/superclaude/cli/issue_watch/cli.py:204` calls `_load_config` (`cli.py:91`), which calls `cycle.load_config` (`cli.py:96`; `cycle.py:202`, where the check at `cycle.py:293-295` sits). The first-run check calls the same `cycle.load_config` (`first_run.py:233`), so one change there reaches `check-config`, the first-run check and `run-all`; tests at `tests/issue_watch/test_cycle.py:396-422` and `tests/issue_watch/test_cli.py:483` ("network filesystem" in the output). The code came in with PR #447 (commit 4c93b6c73).
- Missing half: "non-persistent" mounts (for example tmpfs, or an overlay that is wiped on restart). Nothing in `cycle.py` names such a type. The runbook handles this by hand, not in code: `docs/designs/issue-watcher-setup.md:283` tells the owner to run `check-config` and confirm the printed `state_dir` survives a restart (section 8.3). The automatic path does not close this: the first-run "restart" step (`first_run.py:292-308`) only reloads the store in the same process and runs a second dry run; it never restarts the workspace and cannot see that a folder is wiped by a restart. A `state_dir` on tmpfs therefore passes every automatic first-run step today.
- The design item FU-12 asks to replace the deny-list with an allow-list "when per-host facts are gathered" (`issue-watcher-setup.md:679`); no such facts exist in the plan folder (grep for FU-12 finds only techref rows `...TECHNICAL-REFERENCE.md:944, 1966, 1990`).

## Value

- What it gives: an early, readable refusal when the folder that holds the at-most-once memory (`dispatch.json`, lock, audit log) would be lost on restart or shared over a network.
- What depends on it: #717's own review orders W14 before W5 (restart test) so the restart test is meaningful. The order stays valid: W5's real workspace restart is not done by the automatic first-run step (`first_run.py:292-308`, in-process only), and the #717 backlog review keeps "W14 before real restart acceptance".
- Without it: a state folder on tmpfs passes `check-config` and the automatic first-run check, and is caught only by a real restart test (W5, manual) or by a lost store (which voids every approval, `issue-watcher-setup.md:543`). Network folders are already caught. An allow-list would also wrongly refuse unusual but valid local types (for example `overlay`, `btrfs`, `zfs`), which is why FU-12 waits on host facts.

## Contradictions

- Two pinned tests and the design text oppose the change as worded. `tests/issue_watch/test_cycle.py:498-501` (`test_network_fs_deny_set_is_the_design_list__df23`) pins `NETWORK_FS_TYPES` to exactly the seven network types, and `tests/issue_watch/test_cycle.py:518-525` (`test_load_config_allows_other_filesystems__df23_df53`) lists `tmpfs` among the types that must load. `docs/designs/issue-watcher.md:75` and `:143` record the design as a "Network-FS deny-list" and `:80` defers the rest to FU-12 (reviewer-read, not re-read by me). So adding tmpfs is a reversal of a recorded design finding (DF-23, DF-53), to be done on purpose: a second set, or the owner changing the pin, and flipping the tmpfs test case.
- No decision in the plan folder about FU-12. A grep of `DECISIONS.md`, `SPEC.md`, `FOLLOW-UPS.md` and the VERDICT files in `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/` finds no decision about FU-12. WORKER-CONTRACT.md does not mention it.
- One text conflict: the issue says "make `check-config` refuse or warn when `state_dir` is not on a local, persistent file system" and "flags a `state_dir` on a network or non-persistent mount", but the network case is already refused. Read literally, half of its "Done when" is already true on master.
- Design direction: SPEC.md:200 (FR-10) and the zero-setup design move the daily path to `run-all` and the first-run check; `check-config` is now the hand-written-config fallback (`issue-watcher-setup.md:713`). No conflict: both paths call `cycle.load_config` (`cli.py:96`, `first_run.py:233`), so a check placed beside `NETWORK_FS_TYPES` covers both.

## Conflicts with other open issues

- #717 (umbrella) holds it. W5 (#813) is "related": its restart half (S11-F13) is not done by the automatic first-run step (in-process reload only, `first_run.py:292-308`); W14 should land first so a restart test on a wiped folder is not the first signal.
- #813 (W5, live firing tests): overlap and ordering. W14 "before W5" in the #717 review.
- #823 (W15, runbook): the FU-11 and FU-12 rows of `issue-watcher-setup.md:678-679` are runbook text W15 rewrites; when W14 lands, those rows change. (#774 is not an overlap here: it leaves `issue-watcher-setup.md` to W15.)
- No duplicate open issue found for a local-filesystem check.

## Recommended priority

P3: network folders are already refused, the missing half (tmpfs-like) has a manual runbook check (section 8.3), and the issue itself says it waits on facts that do not exist. It is a small guard, not a blocker for the live watcher.

## Recommended complexity and size

simple, S: a few lines beside `NETWORK_FS_TYPES` plus tests (non-persistent types such as `tmpfs` and `ramfs`); size S, not XS, because `tests/issue_watch/test_cli_e2e.py:63-72` runs the real CLI on `tmp_path` with the real mountinfo and would fail on a host whose TMPDIR is tmpfs, so that test setup needs care. The allow-list form would be medium because the type list needs host facts (this host's root is `overlay`, which a naive list must not refuse).

## Suggested action

keep open with changes: narrow it to the half that is missing (non-persistent types such as tmpfs and ramfs, as an extension of the existing deny-list, not an allow-list), choose the placement on purpose. A refusal in `cycle.load_config` (`cycle.py:293-295`) is `config_invalid`, exit 2, for every caller: `check-config`, `once`, `status`, `reset`, `init-state` (`cli.py:127, 184, 204, 231, 340`), `run-all` (`dispatch.py:232, 272, 456`), the first-run check and the config generator (`first_run.py:111, 168, 233`, `generate.py:272`), so a live host whose `state_dir` is on tmpfs would stop every cycle. The issue says "refuse or warn" for `check-config`, so the safer form is a warning in `check-config` and the first-run check only, with a refusal left to the owner. Either way, a second set beside `NETWORK_FS_TYPES` (not a change to it) avoids breaking the pinned-set test, and the tmpfs test case must be flipped on purpose. State in the text that the network half is done. Instead of dropping the wait for "per-host facts" outright, note that the #717 review (item 3 of its comment) asks to gather W14's persistence facts before W5's restart test; a tmpfs/ramfs deny-set needs no host facts, an allow-list does. The owner decides.
