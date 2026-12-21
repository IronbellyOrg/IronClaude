002254171132d049e830512890b8abdcdd5f6a71 tree=96b7f2a574048ed4f2a112273eb0896df873e4ae
F1.1 resolved
F1.2 resolved
F1.3 resolved
T4.AC1 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:166
T4.AC2 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:194
T4.AC3 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:64
T4.AC4 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:233
T4.AC5 met src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:1
F2.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56 anchor=src/superclaude/skills/sc-release-testing-protocol/scripts/live-session.sh:56 chk=n,y,n,n family=flag-parsing fix=stop bash from treating the optional flag names as file patterns, for example read them into an array with read -ra and loop over "${names[@]}" quoted, or run the loop under set -f first=A2 origin=fix-induced: The loop that checks required flags expands `${TAKES[$VERB]}` without quotes, so bash treats `shell?`, `source?` and `path-first?` as file-name patterns and matches them against files in the caller's current folder. Against fake coder and orca, from a folder holding a file named `shells`, a valid `open` without `--shell` stopped with "missing --shells" and exit 2. From a folder holding a file named `sources`, a valid `check` without `--source` stopped with "missing --sources" and exit 2. Both runs break the usage lines (26-28) and the comment at line 40 that says a name ending in ? may be left out. The repository root has no such file today, so a run started there is not affected.
