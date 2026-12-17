8657d9943b5e3703ed2aec1d66ebb58f3411334c
family failed-reads-stop-field: rows of the Failed reads table that name a stop code
command: grep -n "stop `" src/superclaude/skills/sc-release-protocol/SKILL.md
before: (rows of the CI poll and of the notes title)
family failed-reads-claim: a row's claim about a token must match release.sh
command: grep -n "tag_compare_failed" src/superclaude/skills/sc-release-protocol/SKILL.md src/superclaude/skills/sc-release-protocol/scripts/release.sh
before: row says the local tag does not name the merge
family wave5-declined-tag: the merge-back read is named
command: grep -n "state of the merge-back pull request" src/superclaude/skills/sc-release-protocol/SKILL.md
before: wave 5 line, no command
after:
43:   Merge only an approved pull request; otherwise stop `REVIEW` for it. Then `release.sh state X.Y.Z` must 
108:A `fail` line of `release.sh` (`CHECK <name> fail why=<token>`) or a failed typed `gh` or `git` line is no
118:| `tag_create_failed`, `tag_compare_failed` | the local tag was not made, or its commit could not be read;
