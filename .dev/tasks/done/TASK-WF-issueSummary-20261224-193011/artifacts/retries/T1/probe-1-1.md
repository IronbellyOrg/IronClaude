a6c2842ae6b94d4cc47caf71d542b0f83618fb07

## Family fence-detection

Defect form: a line is read as opening a code fence although Markdown does not treat it as one, so the header signs after it are skipped.

Search: grep -n -E -e '_FENCE|fence' -- src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py tests/vcs/test_evidence_policy.py tests/evidence/test_check.py

before:
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:27:_FENCE = re.compile(r" {0,3}(`{3,}|~{3,})")
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:109:    fence = ""
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:111:        mark = _FENCE.match(line)
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:112:        if fence:  # a quoted header is not a header
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:113:            if mark and mark[1].startswith(fence) and not line[mark.end() :].strip():
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:114:                fence = ""
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:116:            fence = mark[1]
plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:27, 109-116: the same seven lines.

Coupled sites: the pattern at line 27 is the only fence definition; the H1 rows of TABLE in tests/vcs/test_evidence_policy.py state the fence behaviour.

after:
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:28:_FENCE = re.compile(r" {0,3}(`{3,}(?![^`]*`)|~{3,})")
src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:110-117: the fence loop, unchanged.
plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py:28, 110-117: the same.
tests/vcs/test_evidence_policy.py:81: refused row for inline code; the next row allows a tilde fence whose info string holds backticks.
