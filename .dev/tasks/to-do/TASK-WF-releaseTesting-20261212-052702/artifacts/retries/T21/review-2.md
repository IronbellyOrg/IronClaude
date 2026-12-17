# T21 re-review 2: G08 `cmd: coordinator` and `skill: sc-coordinator-protocol`

File: docs/testing/release/G08-coordination.md (worktree release-testing-skill, branch clayphi/issue-1267-steps). Read-only review.

Verdict: FAIL (one blocking finding, a false sentence in a repaired line, one-word fix). B1 itself is resolved.

## B1: resolved

- The `cmd: coordinator` Do block now holds only three read-only shell lines on ~/.claude/commands/sc/coordinator.md. I ran them: `file exit=0`, `1`, `1`. This matches the Expected text (`file exit=0`, then `1`, then `1`).
- The `skill: sc-coordinator-protocol` Do block is one `test -f` on ~/.claude/skills/sc-coordinator-protocol/SKILL.md. I ran it: `exit=0`. Its Expected text is satisfied.
- Neither entry types `/sc:coordinator` or any argument, and neither calls Orca or starts a worker.
- All five cited test files exist: tests/commands/test_coordinator_command.py, tests/skills/test_coordinator_protocol.py, tests/skills/test_coordinator_startup_contract.py, tests/skills/test_coordinator_guide_load.py, tests/skills/test_coordinator_return_contract.py. Line 7 of G08 lists them under C1. The installed coordinator.md is byte-identical to the source copy in this worktree.
- I read the whole G08 file. Step 1, `cmd: pm`, `cmd: agent`, `skill: sc-crash-recovery` and `agent: pm-agent` never type `/sc:coordinator`, call Orca or start a worker. The `cmd: sweep` entry types `/sc:sweep --window 99999h`, which is refused before Orca is read (line 30 and the sweep tests). That is outside this review.

## Blocking

### R1. "the command ends with the blocking activation line" is false (line 127)

The Expected result of `cmd: coordinator` says the first `1` means "the command ends with the blocking activation line for `sc:coordinator-protocol`".

The command file does not end there. After `## Activation` (holding `> Skill sc:coordinator-protocol`) come `## STOP rules` and `## Related Commands`. The last lines of the file are the Related Commands table rows (`/sc:issue`, `/sc:closeout`, `/sc:sweep`). The grep only proves the line exists once.

Fix: say "the command carries the blocking activation line for `sc:coordinator-protocol`" (drop "ends with"). The `1` still holds.

## Medium

### R2. Intro paragraph (line 5) still implies the coordinator command is typed with an argument

Line 5 says "the coordinator and sweep commands are only given an argument that makes them stop". After the repair the coordinator command is not given anything. Only sweep is. This is a leftover of the old design. A runner reading line 5 first could still think a coordinator argument is expected. It is not an action instruction and the entry itself is clear, so it is not blocking.

Fix: "the sweep command is only given an argument that makes it stop, and the coordinator command is only checked as a file".

## Notes

- N1. The Do paragraph (line 125) says the command "has no usage-only form". The command file's STOP rules (after Activation) say to print the usage block and stop for any argument. Because the skill is loaded first (Activation) and Wave 0 then runs, the claim is defensible, but it sits close to a contradiction. A short "(the skill is loaded before the usage stop)" would remove the doubt. Not blocking.
- N2. "Covered by C1 (tests/commands/test_coordinator_command.py and the tests/skills/test_coordinator_*.py files)": I read the tests. The command tests check the command file's text (frontmatter, activation, usage stop, `test_the_command_takes_no_flags`). The guide-load tests run the real loader against a fake `orca` command in a temp dir (nonzero exit, timeout, empty output refused). The return-contract tests check the stop block and its fixtures. These cover the file text and the Wave 0 loader behaviour, not a live session. The claim "its behaviour is covered" is fair for what the entry replaced, but slightly generous for waves 1 to 9, which are not built yet ("arrive with later items" in the command). Not blocking.

## Checked and clean

- Format: each of the two entries has the three blocks **Do:**, **Expected result:**, **Result:**. Heading kinds are `cmd` and `skill`.
- Heading count: the `covers` cell of G08 in catalogue.md names 13 items (4 cmd, 4 skill, 1 agent, 4 cli). The file has exactly 13 headings of kinds cmd, skill, agent and cli, one per name, no extra and no duplicate.
- "takes no arguments" claim: true (`argument-hint: ""`, the grep returns 1, the Usage block has no `--`, and a test asserts it).
- Hard rules: no non-ASCII character and no em or en dash anywhere in the file (grep -P over the whole file), no branch name typed, no src/superclaude path, no headless or `claude -p` command (the only ` -p ` hits are `mkdir -p`).
- I did not re-report M1 to M8 of the first review.
