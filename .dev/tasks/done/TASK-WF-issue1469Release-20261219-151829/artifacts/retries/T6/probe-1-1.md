56ca07d3f645f19432a55d446424e7a619447cdf
family waits-section: command: grep -n -e 'by hand' src/superclaude/skills/sc-release-protocol/SKILL.md
  before: only in Will Not ; after: also in Waits
family verb-by-verb: command: grep -n -e 'reads it back' -e 'one pinned merge' -e 'pinned merge' src/superclaude/skills/sc-release-protocol/SKILL.md
  before: wave 6 and wave 3 list script steps ; after: only the Waits and Return contract sentences
family gh-repo-claim: command: grep -n -e 'gh auth status' -e 'names --repo' src/superclaude/skills/sc-release-protocol/SKILL.md
  before: line 11 claimed every gh call names --repo ; after: line 11 keeps the gh auth status exception
