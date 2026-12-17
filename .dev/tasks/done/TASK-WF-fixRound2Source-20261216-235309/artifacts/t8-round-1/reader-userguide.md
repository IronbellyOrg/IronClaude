# Reader report: docs/user-guide/commands.md (section `/sc:iteration-plan`, lines 463-509)
Status: complete
## Findings
- R1 | Medium | "It is on `master` after the `v6.1.0` tag, so a machine installed from the `v6.1.0` tag does not have it." | docs/user-guide/commands.md:465 | git: `git ls-tree -r --name-only master` and `origin/master` and `origin/integration` each list 0 paths containing `iteration-plan`; `git branch -a --contains 22ae7e9dd` lists only `clayphi/iteration-plan-build-i2` and its origin copy; `git merge-base --is-ancestor origin/clayphi/iteration-plan-build-i2 origin/master` says not merged; CHANGELOG.md:5-15 files both increments under `## [Unreleased]`; `git describe` of master gives `v6.4.1` | The command, skill and driver are not on `master`. They exist only on the feature branch `clayphi/iteration-plan-build-i2` and are listed as Unreleased in the changelog. The part about the `v6.1.0` tag is true (that tag holds no iteration-plan file), but so would a machine installed from `master` or `v6.4.1` also lack it.
## Checked
Read in full: the section of docs/user-guide/commands.md (lines 455-524), `src/superclaude/commands/iteration-plan.md`, `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`, `refs/intake.md`, `refs/return-contract.md`, `refs/apply.md`, `refs/approve.md`, `refs/cards.md` (first 25 lines), `agents/iterplan-worker.md` (front matter).

Code compared, with what held:
- `scripts/lib/brief.py` 368-520 (`approval_line`, `your_answer`, `APPROVAL`, `parse_line`): the line `approved ap-<run id>-plan-<plan code>` then optionally `without <kind>[,<kind>]`, `no-publish`, `accept-findings <target>:<ledger id>[,...]` in that order matches.
- `scripts/lib/config.py:20` `DEFAULT_CONFIG_PATH = "~/.config/superclaude/iteration-plan.json"` matches the stated default; `config.py:47-48,228-229` refuses placeholder values, which is why `templates/team.example.json` is refused as it stands.
- `scripts/iterplan.py` 535-640 (`intake` with `--config`, `--iteration`, `--amend`; `config-changed` refusal), 668-675 (`pull --refresh` is "not built"), 825-848 and 394-399 (`worker --take-over` moves the lock, abandons started workers, refuses a stopped run), `scripts/lib/state.py` 195-201 (`take_over` refuses a run with no lock, i.e. a closed run), 687-705 (`check_install`: an edited team file or installed file during a worker wave stops the run for good), 716-723, `scripts/lib/workers.py` `abandon_started` 599-616 (stub put back from the backup).
- `scripts/lib/intake.py` 204-224 (`pick_iteration`: the target is the earliest start after today) matches the `--iteration` default.
- `scripts/lib/closeout.py` and `refs/return-contract.md`: nine keys, printed last, no block after a usage stop, a start as a worker or a wait; `status` without `--final` needs no run lock and writes a report.
- `refs/apply.md`, `scripts/lib/readycheck.py` 1-40: `apply --approved` writes in plan order and reads back; `ready-check` reads only and asks whether the watcher would start each approved story.
- `refs/snapshot.md:6` and `data/tsv-schemas.json:111`: closeout's `not_done` note is read as carry-over, matching the Related line.
- `scripts/lib/snapshot.py:441-445`: cards are one per open issue of an in-scope repository.
- The three anchors in the Related line (`#scissue---...`, `#sccloseout---...`, `#sccoordinator---...`) match the headings at commands.md lines 316, 392 and 439.
- The flag table, usage block, the usage-stop rules and the examples match the command file's Usage, Options, Examples and STOP rules.

No other sentence disagrees: the rest of the section is either restated from the command file and skill and agrees with them, or is a plain description that the driver bears out.
## Counts
blocking=0 medium=1 note=0
