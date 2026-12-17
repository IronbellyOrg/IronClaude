# Ledger WD4
Guide: D01 install, upgrade, doctor (S6 block U01). Supersedes `docs/testing/v5.0.0/user/D01-install-upgrade-doctor.md`.

## EDITED
| file | what changed (one line) | evidence (path:line at anchor, or command + result) |
|---|---|---|
| (none) | | |

## CREATED
| file | purpose | evidence base |
|---|---|---|
| docs/testing/master-51f0c9a1/user/D01-install-upgrade-doctor.md | hand-run guide: new-user install, install --list, doctor, second install, retention, removed groups, install-skill, upgrade from v6.1.0, saved copies and clean-up, ./update.sh from a clone | run 2 of c-e2e-run.sh (/tmp/c-e2e-raw-run2.txt, cited as T:<line>), anchor code `src/superclaude/cli/{main,doctor,install_retired_files,install_keep,install_skill,install_ccsession}.py`, `skills/ccsession-tag/retention.py`, `update.sh`, `git diff v6.1.0 51f0c9a1`, and WD4's own read-only runs with a throwaway HOME (`--version`, `version`, `install --list`, `doctor`, `doctor --verbose`, `install|update|install-skill --help`) |

## GAPS (found, not fixed; why)
| item | evidence | why not fixed |
|---|---|---|
| G1 Raw run 2 prints a stale label: "the installer raises it to 365" while the value read back is 90 | /tmp/c-e2e-raw-run2.txt:868 vs :871 and :878 (`cleanupPeriodDays now: 90`, `Set cleanupPeriodDays to 90`); `c-e2e-run.sh:182` now says 90; `retention.py:63` `MIN_DAYS = 90` | orchestrator-owned script and transcript; the guide cites the values, not the label. Check that the final transcript no longer says 365 |
| G2 The script's clean-up of saved copies covers only `commands/sc`, `rules`, `output-styles` | `c-e2e-run.sh:145-146`; the documented clean-up in `docs/getting-started/upgrading.md:373-376` also covers `agents`, `templates` and `~/.claude/*.md.bak.*` | no transcript evidence that the full documented clean-up leaves `doctor` healthy; guide Step 24 figures (71 / 5 / 4) are derived arithmetic, marked UNVERIFIED. Suggest the orchestrator extend the script before the final run |
| G3 `docs/getting-started/upgrading.md` is still the 6.0.0 page: title "Upgrading to IronClaude 6.0.0", lines 100-101 "15 core files, 35 commands, 48 agents, 35 skills", `--version` expected "6.0.0" at line 181 | WT file read in this session; master counts are 15 / 38 / 45 / 30 (T:67, 88, 134, 185 of run 2) | not my file (WA1 owns it) |
| G4 `superclaude version` prints `SuperClaude version 6.1.0`, `superclaude --version` prints `SuperClaude, version 6.1.0` | `main.py:19` (click `version_option`) vs `main.py:554`; WD4 run output | product code, out of scope; cosmetic |
| G5 `make sync-dev` inside `./update.sh` reports `Hooks: 20 files` and `Templates: 52 files`, while the installer in the same run installs 21 hook scripts and 53 templates | T:3354-3355 vs T:3243 and T:3273 | not explained, not necessarily a defect; the guide quotes both numbers and says the cause was not checked |
| G6 `doctor` never reports a kept retired agent (exit 0, counted as installed: `46 agent(s) installed`, `install --list` shows `45 available, 46 installed`), while a kept retired command whose skill is gone fails it (exit 1) | T:1856-1875 and T:1753 vs T:2978-2997; `doctor.py:299-328`, `:331-367` | design observation in product code; guide Step 21 and edge case 1 describe both |
| G7 Run 2 ended RED only because `~/.codegraph/telemetry-queue.jsonl` changed in the real home (rewritten by other sessions' codegraph servers) | T:3385-3396 | orchestrator-owned; guide Step 28 warns testers about shared homes |

## UNVERIFIED (claims left out or marked, and why)
- The Step 1 shell block (shims, `sc`, `counts`, `real_state`) was not run as written by anyone. It is adapted from `c-e2e-run.sh:36-58, 65-86`, which ran. A tester's first run is its first run.
- Step 2: the local-archive fallback for `pipx` (run 2 used the git address for every `pipx` step).
- Step 4: 16 command groups at the `v6.1.0` tag (derived from `git diff v6.1.0 51f0c9a1 -- src/superclaude/cli/main.py`; nobody ran a tag `--help`).
- Step 5: the `codegraph MCP` block lines of `install --list` on an empty home with codegraph hidden (WD4 saw them with a host codegraph on `PATH`); the absence of the `~/.local/bin not on PATH` suffix in `doctor` under `sc` (derived from `doctor.py:121-129`).
- Step 12: a managed value below 90 (exit 3 plus the `ccsession installed; warning:` note) needs an administrator-written file; derived only.
- Step 13: `prd`, `cleanup-audit`, `cli-portify`, `tasklist` exit 2 (run 2 tried only `roadmap`, `sprint`, `ic`); derived from `main.py` registering none of them.
- Step 14: every `install-skill` result (the brief forbids running it); derived from `main.py:464-500`, `install_skill.py:12-55`.
- Step 15: the `pipx install ...@v6.1.0` plus plain `install` route to a 6.1.0 home (run 2 laid the tag down from a source copy with `install --force`); same installer code, counts expected equal.
- Step 19: `grep -l 'my own edit'` finds the three saved copies (derived from the saved lists at T:1218, 1269-1270, 1620 and `install_keep.backup_if_differs` being a byte copy).
- Step 23: 80 saved copies after `update` (derived: 65 at T:1942 plus the 15 deleted). Step 24: 71 / 5 / 4 and `saved copies ... 4` (derived, see G2).
- Step 26: a missing `pipx` makes `update.sh` exit 127 (bash and `set -e` semantics; `upgrading.md` says the same; not run).
- Edge cases: `install` exit 1 without network or `claude`; `--force` exit 1 when a copy cannot be saved; `Claude CLI is unavailable` after an auto-update (seen by the orchestrator in an earlier run, per the script comment at `c-e2e-run.sh:36-37`, not in run 2).
- Left out on purpose: the 5.0.0 upgrade path as steps (the brief asks for 6.1.0); it appears only as two edge-case rows taken from T:2623, 2645, 2985-3023.
- Shared temp dir from WD4's read-only runs: `/tmp/wd4-fresh.BaWPN6qU` (holds `list.txt`); not deleted, for the orchestrator to remove.
