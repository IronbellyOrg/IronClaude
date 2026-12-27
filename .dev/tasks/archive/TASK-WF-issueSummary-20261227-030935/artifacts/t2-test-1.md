argv: uv run pytest tests/pr_submit tests/skills/test_worker_contract.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=83 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-030935/t2-test-1-20261227T040835Z-393299e9.log sha256=393299e9e64cbf652e2ff8d192a88f8a2bd3533873ed0e5bcb7dc79106262f3c bytes=6947 lines=83 redactions=0
@@ raw 66-74 sha256=b1f3bac3414c4a0e647e05abeb560726af15b3f70dd82705839b4b3021890675
=================================== FAILURES ===================================
___________________ test_every_write_verb_hit_is_classified ____________________
tests/skills/test_worker_contract.py:5343: in test_every_write_verb_hit_is_classified
    _check_all_classified()
tests/skills/test_worker_contract.py:3360: in _check_all_classified
    assert not missing, "unclassified git/gh write-verb hits:\n" + "\n".join(
E   AssertionError: unclassified git/gh write-verb hits:
E     src/superclaude/skills/sc-pr-submit-protocol/SKILL.md [gh pr] - **Wave 0 PR body template (every ordinal, create path only, before `gh pr create`):** the template is `.github/PULL_RE
E   assert not [('src/superclaude/skills/sc-pr-submit-protocol/SKILL.md', 'gh pr', '- **Wave 0 PR body template (every ordinal, creat...or-byte identical to today". This step is prose that the agent runs: a convergence point, not a deterministic layer.')]
@@ raw 81-83 sha256=4b99b50268d77c97e885dbae1cc6bd78d740da526af3e551c55488cb910e0262
=========================== short test summary info ============================
FAILED tests/skills/test_worker_contract.py::test_every_write_verb_hit_is_classified
1 failed, 4604 passed, 1 skipped, 6 xfailed, 1 warning in 93.34s (0:01:33)
