ce357d716bf5c697fb126e47878bbac2af417325
family: resume
command: grep -n -F -e '--commit' -e 'tip of' -e 'X is' src/superclaude/skills/sc-release-testing-protocol/SKILL.md src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
before:
SKILL.md:9 SKILL.md:39 SKILL.md:40 refs/promote.md:14 refs/promote.md:20 
family: wording
command: grep -n -F -e 'writes nothing' -e 'reads and writes' -e 'before any other' src/superclaude/skills/sc-release-testing-protocol/SKILL.md
before:
38:1. **Wave 0, intake.** For each role in turn (`development`, `staging`, `release`) run `git config -f .github/branch-roles.conf --get roles.<role>` from the repo root. A missing file or key is STOP `E-NO-ROLE` with what to add; never guess a branch name. This is the only read of the identity file in the skill 42:5. **Wave 4, record.** `scripts/record.sh build ROLES` reads and writes nothing (exit 0 `PASS`, 10 `FAIL`, 11 `ESCALATE`). Show it in plain words, every Blocking, waived and Medium item first, ask once whether to file one follow-up issue for the Medium findings, then ask the owner for go or no-go in chat. Only then `scripts/record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES` (GO is refused with `not_pass` unless the verdict is `PASS`; NO-GO is always allowed). Then run `scripts/record.sh check --staging <staging> --repo <R> --head <40-hex>` once and print its line in the result block. 53:| `gh auth status` fails | STOP `E-GH-AUTH`, before any other call | 
family: tokens
command: grep -n -F -e git_old -e gh_failed -e no_origin src/superclaude/skills/sc-release-testing-protocol/SKILL.md src/superclaude/skills/sc-release-testing-protocol/refs/promote.md
before:
SKILL.md:56 refs/promote.md:7 
coupled sites: the files table, Wave 1 and Wave 2 text, the error table, the refusal table, the structure tests of the token list
after: resume: SKILL.md:9 SKILL.md:39 SKILL.md:40 refs/promote.md:14 refs/promote.md:20 
after: wording: SKILL.md:38 SKILL.md:39 SKILL.md:42 SKILL.md:53 
after: tokens: SKILL.md:56 SKILL.md:57 refs/promote.md:7 
