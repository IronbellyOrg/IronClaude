argv: uv run pytest tests/core/test_project_claude_md_absolute_rules.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=19 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261226-040902/t1-red-20261226T041843Z-9eb84bba.log sha256=9eb84bba74f57ce589a03e43fe3b9df58b89e40bc5d1ce85dffda1ab050513da bytes=1745 lines=19 redactions=0
@@ raw 2-10 sha256=03bbb5738cd148ba1b22e3a0b64b0c3bfdd867fefadb3bf3527b7a9571b63251
=================================== FAILURES ===================================
_ test_rule_section_is_unchanged[## ABSOLUTE RULE: Never Hardcode `src/superclaude/` Paths in Installed Primitives] _
tests/core/test_project_claude_md_absolute_rules.py:72: in test_rule_section_is_unchanged
    assert _sha256(_section(heading)) == _SECTION_SHA256[heading], (
E   AssertionError: CLAUDE.md section changed: ## ABSOLUTE RULE: Never Hardcode `src/superclaude/` Paths in Installed Primitives; the change needs the issue 769 owner's yes before the pin is refreshed
E   assert 'dae93112a6da...a232a384ecc45' == 'ae94efc703eb...c5094a7cc7caa'
E     
E     - ae94efc703eb9c6f707824bb03a757b07bbbe12b1d7a3bb2360c5094a7cc7caa
E     + dae93112a6dac65138ee46d29bc8a656c7a92eaf3c56a5b3901a232a384ecc45
@@ raw 17-19 sha256=9a993327b1422e29f6393a6aa34d3a70e90528efe58d20b58fe005fe8dd35a00
=========================== short test summary info ============================
FAILED tests/core/test_project_claude_md_absolute_rules.py::test_rule_section_is_unchanged[## ABSOLUTE RULE: Never Hardcode `src/superclaude/` Paths in Installed Primitives]
1 failed, 42 passed, 1 warning in 0.82s
