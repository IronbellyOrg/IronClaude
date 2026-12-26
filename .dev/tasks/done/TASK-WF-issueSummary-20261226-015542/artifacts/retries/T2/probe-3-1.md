6312313440d81af44c22254c74f6d3d20f3a5fcf
family: unexplained-internal-name
defect form: an option name of a command used as a plain noun ("a frozen-head run") with no words saying what it means
command: grep -n -F -e 'frozen-head' docs/designs/decide-call-sites.md
before:
437:- File and step: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`, "Wave / Phase Structure (refs are LAZY-loaded per wave, never pre-loaded)", the Wave 4 bullet, line 359. The command file names the same question at `src/superclaude/commands/pr-submit.md`, line 58, where it says what a frozen-head run does in its place.
coupled sites: none (the name appears once; the ledger row for src/superclaude/commands/pr-submit.md line 58 does not use it)
after:
437: the same line now reads "where it says what replaces the question on a pull request whose commits must not change (the option `--frozen-head`)"
