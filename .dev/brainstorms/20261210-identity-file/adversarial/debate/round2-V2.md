# Round 2 (rebuttal), V2 goes first

I read round1-V1.md and round1-V3.md. No new repo reads; I rely on lines I re-read in Round 1 (`pr-submit.md:51`, `protect-integration.json:8,13-18`, `test_git_protocol.py:306-318`).

## P-A: scan scope of the typed-names test
I concede. V1 and V3 both say no `tests/` and no `plugins/`. The tests that assert this repo's real names fail on a rename by themselves, and `plugins/` is held equal to `src/` by byte tests (`test_git_protocol.py:306-318`, `test_install_hooks.py:1142-1160`). My "scan tests/ through the baseline" bought a safety I cannot name. Count: 92 corrected rows, minus 44 test rows, minus 4 mirrors, minus the 9 exempt `docs/designs` and `docs/memory` files = about 35 baseline rows (8 code, 8 text, 14 live docs, 5 GitHub-read).
FINAL POSITION: scan `src/`, `scripts/`, `.github/`, live `docs/` and root `*.md`; no `tests/`, no `plugins/`; per-file counts plus stale-row check; about 35 rows.

## P-B: `branches:` lists and ruleset files
My claim is real, but only under a strict reading. Under equals the list must equal the role values, so the rename PR lists the new name only. A `pull_request` run is filtered by the PR's base branch, which is still the old name until the remote branch is renamed, so that PR runs no CI. (GitHub behaviour from memory, not tested here.) Equals cannot list "both" for that run, because equals means exactly the role values. Rulesets differ: they never trigger CI, the old file is deleted and the new one added in the same commit, and the live apply is by hand.
FINAL POSITION: workflows use covers (every role value must be in each list; an extra old name may stay until a cleanup PR); ruleset files use equals (one `protect-<value>.json` per role value, byte equal to `render_branch(value)`, no other branch ruleset outside `other-repos/`).

## P-C: reference page
V1 moved to a table; I stay. A table puts the names in a second place and needs its own test, and the brief's smallest answer is role words. The file's header comment already names each role. `branch-protection.md` gets prose with no values: "the roles are defined in `.github/branch-roles.conf`", plus the rename steps from V3's rollout.
FINAL POSITION: the conf file is the reference page; no table, no generator.

## P-D: order of the three slice-1 PRs
Both orders are safe because the `staging` branch is not created until all three PRs merge. So the order does not change protection, and two of three variants prefer GitHub first (smaller and mechanical, so it gets reviewed fast). One cost to record: the hooks reach `~/.claude/hooks` only after `superclaude install`, so that step must happen before `staging` is created.
FINAL POSITION: 1a file, reader, ratchet and tests; 1b GitHub files plus `apply_org_rulesets.py` and `complexity_facts.py`; 1c safety floors, version bump, sha re-pin and mirrors.

## P-E: pr-submit default base
Yes. When `.github/branch-roles.conf` exists, `--base` defaults to `roles.daily`; when it does not, it stays the repo default branch (`pr-submit.md:51`), so nothing breaks in other repos and no name is typed. This removes the `--base integration` workaround in CLAUDE.md, which is a typed name. It reverses my Round 1 line that pr-submit "reads nothing": it reads the file only to pick a default base and never fails on a missing file. Whether this needs code beyond the command text: UNVERIFIED.
FINAL POSITION: yes, owned by slice 3 (skills and text), together with the CLAUDE.md `--base` line.

## P-F: the no-file rule (exact sentence)
"A step that needs a role name reads it with `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root and, if the file or that key is missing, stops and says what to add, never guessing a name; the only exceptions are pr-submit's `--base`, which falls back to the repo default branch when there is no file, and post-release, which reads nothing."
The new release-testing and release skills open with that one read for the role they need (`staging` or `release`) and stop if it fails. The Coder repo needs a 3-line file (`daily = main`, `release = main`, `remote = origin`, no `staging`), added by a separate small PR in that repo.
FINAL POSITION: loud stop for role-needing steps, the two named exceptions, and a 3-line Coder file.
