beebfbc07211467b2ced549dc415427205235970
family=stale-cross-reference defect=a positional pointer ('the last ...', 'the previous bullet') in text this task added, made false by another addition of the same task
command: grep -nE -e 'the last Will Not Do|the previous bullet|the last bullet|the next bullet' -- src/superclaude/skills/sc-pr-submit-protocol/SKILL.md
before:
263:- **Python calls into the core:** `worktree_same_repo`, `pr_head_ok`, `lock_trust_findings` and the CI-wait prefligh
coupled sites: SKILL.md:263 (the pointer) and SKILL.md:378-379 (the Will Not Do bullets)
after:
(no hits)
