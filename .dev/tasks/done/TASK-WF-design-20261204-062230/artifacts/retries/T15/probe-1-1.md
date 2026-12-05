60a9974339ddaf34e9ba247e637cd4eac61970a4
family category-literal (from review r1-1, finding F1.1)
defect form: a re-keyed registry row of the three lines keeps a category other than the never-worker the task body names
command: grep -n -F -e sc-issue-protocol/SKILL.md -e sc-issue-protocol/refs/create.md tests/skills/test_worker_contract.py
before:
  4008:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4104:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4112:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4128:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4136:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4144:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4152:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4168:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4176:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4208:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
coupled sites: the category and reason lines directly under the key of SKILL.md line 91 (read-only before the fix)
after:
  4008:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4104:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4112:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4128:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4136:        "src/superclaude/skills/sc-issue-protocol/SKILL.md",
  4144:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4152:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4168:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4176:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
  4208:        "src/superclaude/skills/sc-issue-protocol/refs/create.md",
