# Ledger WE2 (sysop guides E05..E11, v6.4.0)

Status: done. Scratch and run outputs: /tmp/pr-640/work/WE2/ (e05.sh, e06.sh, e07.sh, e08.sh, e09.sh, e10.sh and their .out files). All runs used a throwaway HOME or no HOME-writing command; the checkout's `.venv/bin/superclaude` (v6.4.0) was linked into /tmp/pr-640/work/WE2/sc because the `superclaude` on PATH is still 6.1.0. The real ~/.claude was never read or written.

## Files changed (all new, under /home/coder/workspaces/worktrees/IronClaude/post-release-6-4-0/docs/testing/v6.4.0/sysop/)
- E05-sc-issue-claim-create-criteria.md: copy of master-51f0c9a1 guide; header/version lines to v6.4.0; step 9 gains the five new helper options (--assignee, --no-assign, --complexity, --priority, --iteration) with real error lines; step 11 notes the new "Ruling halt" line; step 16 file list adds issue.json, criteria.md, estimate/<run-id>/result.json and the estimate pointer file; cites refreshed.
- E06-launch-level-guard.md: stamps 6 and 4; `staging` added as protected (step 4 table, step 12 table and script lines); cites +1; step 1 reworded (real ~/.claude not read).
- E07-orca-worker-hooks.md: worker-stop-guard v3 rewritten: block object in enforce, 2-block cap, reserve_failed, rotation, would_block/blocks columns, new helpers `show`/`stopk`; negative table fixed; all "never blocks" claims rewritten.
- E08-observe.md: version strings only (producer version 6.4.0); steps 1-7, 9 re-run; step 8 (pty) marked not re-run.
- E09-sweep-asks-contract.md: step 7 needs `--run` (real behaviour re-derived), `ask_coverage.excluded_rows`, new sweep-output overlap refusal (new check in step 3), step 5 report header text, all cites, "Not covered" list.
- E10-coordinator-worker-contract-closeout.md: two items plus terminal step, `--entry-key` gone, `--handback-clear` new, 15-name never-as-worker list, 41 commands / 33 skills, 25 unattended sections, contract heading 496, `settle.sh check` reads ISSUE+TASK, new `settle.sh terminal` usage/gates checks (real run).
- E11-worktree-cleanup.md: short pointer (carried forward unchanged from master-51f0c9a1; scripts/command files confirmed with `git diff --stat 51f0c9a1..v6.4.0` empty).

## Scan rows applied (S5 section b)
- E05: refs/prepare cites (78, 70, 63); validate/parse_args/main cites (371-398, 350, 1257-1299); Step 16 file list; new offline usage errors in Step 9 (all five run and recorded).
- E06: stamp 6 / pre-push 4; staging protected (guard :873, pre-push :8,19); orca_worktree.py cites +1 (publish_pending :1706, cmd_pending :1745-1768); staging coverage gap closed (step 4 `git push origin staging`, step 12 staging rows, both run).
- E07: worker-stop-guard v3 (all items; helper `stop` still wipes `$E/home`, as the scan said); cites shifted (:42, :45-113, :114, :130-132, :174, WSG_OPEN_STATUSES :22); coverage gap of the enforce path closed: block JSON, 2-block cap, cap_reached, reserve_failed, 1 MiB rotation run for real. Not run: deadline, tool_missing, jq_missing, row_not_open, orca_timeout reasons.
- E08: version strings (lines 3, 18, 78, 262, 265 of the guide).
- E09: step 7 `--run`; step 5/6 `excluded_rows`; step 7 last_scan_at rule; cites shifted (all functions re-located); gaps: overlap refusal now covered (run); engine, COORD-<repo> discovery, `--check` budget, 7-day cutoff, quiet tick listed as "not covered" with UNVERIFIED.
- E10: all listed items (blanket version/counts, step 3 report-entry remark removed, step 4 list/numbers, step 6 check reads ISSUE+TASK and usage text, cites, terminal coverage gap, --handback-clear).
- E11: OK verdict; pointer.

## Rows declined / corrected (with evidence)
- No scan row declined. Confirmed by real run rather than inferred: E09 step 7 (`--check` prints the Orca-unavailable line on stderr, exit 0; `--send` prints the failed JSON, exit 1; asks.json never created) and `last_scan_at` rule (null before the `--check --run` call, recorded after); E10 `ENTRY escalated why=made_up_reason` gives `CHECK ok`; E06 staging push text stays "a push to master, main or integration.".
- E05: the scan said commands/issue.md exposes none of the new helper options: true; they are only in refs/prepare.md:16-22 (helper call). Stated in the guide.
- Coordinator instruction applied: every `rm` and `rm -rf` variable in my guides is guarded with `${VAR:?}` (E05 cleanup text, E06 steps 10/14 and cleanup loop, E07 `stop`/`led` helpers and cleanup, E08 cleanup, E09 cleanup and the new overlap snippet, E10 cleanup); my scripts do the same.

## New gaps found (workstream E)
1. E06/E07: the installed ~/.claude settings.json and hook copies were not read (out of bounds); the `jq` lines of E06 step 1 and E07 step 1 stay UNVERIFIED for an installed v6.4.0. Remedy: a person with a v6.4.0 install runs them (install transcript: docs/testing/v6.4.0/c-e2e-transcript.txt).
2. E07: the real Claude Code reaction to the enforce block object is not testable on a plain host: UNVERIFIED (needs Claude Code and an Orca worker). Remedy: live check by the owner at rollout (worker-stop-guard.sh:9).
3. E09: `asks relay` discovery of `COORD-<repo>` (relay.py:244), the `--check` time budget, `engine tick` quiet publish after 1800 s (module.py:152) and the 7-day Run cutoff are listed UNVERIFIED (need Orca or a hand-built old ledger).
4. E10: the `terminal` gates 8 to 13 (fresh gh reads, Orca Run, worker row, release call and read-back, settle.sh:1481-1527) are UNVERIFIED (need GitHub and Orca).
5. E08 step 8 (interactive pty) not re-run at v6.4.0 (needs a real terminal); `src/superclaude/cli/observe/` has no diff to 51f0c9a1.
6. Product text, not edited (src/superclaude is out of bounds): launch-level-guard.sh:60 block text "a push to master, main or integration." does not name `staging` though staging is protected; worker-stop-guard.sh:9 points to `.dev/issues/1305/rollout.md`, a file outside the product install.
7. Guide artefact: E07 step 3 rotation case prints a `jq` parse error when `show` tails the 1 MiB filler file; the guide silences it with `2>/dev/null` on that call.

## Tests run
- None pin these files: grep of tests/ for `docs/testing/(v6.4.0|master-51f0c9a1)` and `sysop/E0` finds no file, so no pytest was run.
- Real command runs (outputs recorded in the guides): E05 Tier A steps 1-12 (e05.out), E06 steps 1-14 (e06.out), E07 steps 2-6 plus enforce/cap/rotation cases (e07.out), E08 steps 1-7 and 9 (e08.out), E09 Part A steps 1-8 plus overlap refusal and the no-`--run` relay cases (e09.out), E10 Part A steps 1-6 plus terminal usage gates (e10.out). Dash check: no em or en dashes in the seven files.
