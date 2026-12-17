b9c772ef287673c204e0934153594309c626613c
family: rerun-rename
command: grep -n -F -e name-only -e 'git diff' src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
before:
688:        if git diff --name-only -z "$sha" "$HEAD_SHA" </dev/null >"${DIFF_FILE[$sha]}" 2>/dev/null; then 
family: text-sanitiser
command: grep -n -E 'clean\(|^clean|control char' src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
before:
210:                [[ "$value" != *[[ 464:# Shared jq definitions. clean 
coupled sites: every other place that lists changed files or sanitises text from GitHub: the rerun rule, read_fixes, the printed lines
after: rerun-rename: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:702 (git diff --no-renames --name-only -z; the only git call that lists changed files)
after: text-sanitiser: src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:107, src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:213, src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:468, src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:477 (clean now drops C0, C1, U+2028/2029, bidi, zero-width, U+FEFF; every printed untrusted text goes through safe, which starts with clean)
