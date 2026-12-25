## Findings of three audits that this issue already covers

Added from the consolidated report of the three code base audits (follow-up of issue 1703, the cleanup audit): [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/afa6867bba2162f6bbb2ba831c189f52cf96f4e3/.dev/audits/fable-consolidated/CONSOLIDATED.md). The report found that issue 313 already covers the fault below, so no new issue was created for it. Statements: 6 (audit 1: 0, the code review: 0, the three-pass cleanup audit: 6); full text in [areas/93-existing-313.md](https://github.com/IronbellyOrg/IronClaude/blob/afa6867bba2162f6bbb2ba831c189f52cf96f4e3/.dev/audits/fable-consolidated/areas/93-existing-313.md). Nothing here changes the scope of this issue: use the statements as extra evidence, and close them with it.

Tags: VERIFIED = re-read in the real file for the report on 2026-12-25. NOT RE-READ = taken from the audit as written.

- `tests/skills/test_issue_jev_forms.py` (strongest grade: low)
  - C-1570 · audit 3 · low · FLAG: MISPLACED: a test in the shipped suite that covers one-time research code in `.dev/`. A developer should decide: if the research of issues 1104 and 1731 is finished, move this test beside the research code (outside `tests/`) or remove it; if the code is going to ship, move the code into `src/` first. The open or closed state of issues 1104 and 1731 would settle it. (full profile: ... [NOT RE-READ]
- `tests/skills/test_issue_jev_forms_equal_terms.py` (strongest grade: low)
  - C-1571 · audit 3 · low · FLAG: MISPLACED: same decision as `test_issue_jev_forms.py`; treat the four issue 1731 test files as one unit. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
- `tests/skills/test_issue_jev_forms_run.py` (strongest grade: low)
  - C-1572 · audit 3 · low · FLAG: MISPLACED: same decision as `test_issue_jev_forms.py`. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
- `tests/skills/test_issue_jev_forms_score.py` (strongest grade: low)
  - C-1573 · audit 3 · low · FLAG: MISPLACED: same decision as `test_issue_jev_forms.py`; it must move or go together with the two files that load it. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
- `tests/skills/test_issue_research_jev.py` (strongest grade: low)
  - C-1574 · audit 3 · low · FLAG: MISPLACED: same decision as the issue 1731 files, for issue 1104; treat it and `test_issue_research_runner.py` as one unit. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
- `tests/skills/test_issue_research_runner.py` (strongest grade: low)
  - C-1575 · audit 3 · low · FLAG: MISPLACED: a test in the shipped suite that covers one-time research code in `.dev/`; same decision as above. If it moves out of `tests/`, also remove its entries from `tests/ci_support/timings.json`. (full profile: `.claude-audit/pass2/batch-18.md`) [NOT RE-READ]
