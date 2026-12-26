fee0b4f3f155ab2823ac8fcf32e3583dae5374aa
Implementer claims (not facts), attempts 1 and 2 of T1:
- Built one private helper `_older_registration_text` in src/superclaude/cli/install_mcp.py and used it for `old_display`; it shows a part of the older registration only when a plan rule keeps it, else `***`.
- Added seven tests (16 cases) to tests/cli/test_mcp_honest_results.py; the two made-up 40-character values are built from two parts each, so the full text is in no source file.
- Attempt 1 saved the failing run with full assertion text, which repeated the values in artifacts/t1-failing.md and in its raw copy (finding F1.1); it also left the program word and flag words out of the known-package set (F1.2).
- Attempt 2 (one fix pass): saved the failing run again with no assertion text, removed the two raw copies that held the values, and built the package set from every word of the new registration. Believed AC6 met.
- What attempt 2 missed: the prompt of the second review carries the change since the first review, and that change lists the removed lines of the old record, so the saved raw copy of that prompt (an ignored file) holds the values again.
