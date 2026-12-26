argv: uv run pytest -p no:cacheprovider -q tests/swarm/test_bare_review_parity.py -k exit_3 -rA
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=8 of=15 truncated=no
raw: .dev/evidence/TASK-WF-issue1765Part05S-20261226-042249/t5-fail-20261226T052127Z-24a1d70d.log sha256=24a1d70d04330e116f302498b0a0b8bf6dc5593ebb5e897cc1f93131848cdcfb bytes=1546 lines=15 redactions=0
@@ raw 2-6 sha256=25f86511c6b18974ebd5cb466da674b9fbc1a5f519142e1d509d1b18c4288bf0
=================================== FAILURES ===================================
_________ test_skill_and_wizard_texts_name_exit_3_for_a_partial_result _________
tests/swarm/test_bare_review_parity.py:525: in test_skill_and_wizard_texts_name_exit_3_for_a_partial_result
    assert "**Exit 3 (partial) is not a stop.**" in skill
E   AssertionError: assert '**Exit 3 (partial) is not a stop.**' in '---\nname: sc-bare-review\ndescription: Infrastructure skill that dispatches 2-4 bare (unscaffolded) reviews of a tar...`. Source of truth `src/superclaude/`; run `make sync-dev` after edits — never edit the `.claude/` mirror directly.*\n'
@@ raw 13-15 sha256=cfcc3cd2e03fb397d48570dfb6773ba729b008bac79a3ea355e5cd668a7adbf4
=========================== short test summary info ============================
FAILED tests/swarm/test_bare_review_parity.py::test_skill_and_wizard_texts_name_exit_3_for_a_partial_result
1 failed, 16 deselected, 1 warning in 247.62s (0:04:07)
