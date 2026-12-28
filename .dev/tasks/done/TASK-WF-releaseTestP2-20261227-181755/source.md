# Part 2 of issue 1782: the low defects of release testing

Request (coordinator, 2026-12-27): "plan and build part 2 of your approved split. Part 1 merged as PR 2033." and "File no follow-up issues; fix medium and high review findings in the same pull request and leave the rest as known notes."

Scope: the release-testing skill only (`src/superclaude/skills/sc-release-testing-protocol/`, its command file and its tests). One pull request against `integration` on `IronbellyOrg/IronClaude`.

## Audit statements

- C-0957: the `Resolve <R>` bullet of `SKILL.md` (copied into `src/superclaude/commands/release-testing.md`) says every script except `preflight.sh` and `build-template.sh` takes the three role values, which conflicts with the `<skill base>` paragraph and the script headers.
- C-0838: the header of `scripts/file-tests.sh` describes two row expansions while the code does one, and a comment in `scripts/common.sh` still names a `GnnC` row.
- C-0837: `scripts/build-template.sh` judges "a dispatch run is in flight" on a list read before the run scan, so it can be minutes old.
- C-0839: `scripts/live-session.sh` passes unchecked values (workspace, version, folder, terminal) to remote and local commands.
- C-0840: `scripts/live-session.sh` depends on a site-specific provenance file and remote port that its header does not name.
- C-0841: the save step of `scripts/live-session.sh` writes a temporary env file readable by others.

A statement that does not hold on the current code is recorded as `not a defect` with the line that shows it.
