# Area 93: Existing issue 313: tests must not depend on files under `.dev/`

Part of the consolidated report `.dev/audits/fable-consolidated/CONSOLIDATED.md` (written 2026-12-25). This file holds 6 statements of the three audits about 6 files or subjects: audit 1 (cleanup audit of 2026-12-23) 0, audit 2 (code review of 2026-12-25) 0, audit 3 (three-pass cleanup audit of 2026-12-25) 6. Each statement appears here and nowhere else in the report.

No new issue: these statements were added to the existing open issue 313 as one comment (`.dev/audits/fable-consolidated/issues/existing-313-comment.md`).

Tags: VERIFIED = this report read the file and line again on 2026-12-25 and the claim holds. UNVERIFIED = the claim is a high finding or a delete, move or merge recommendation that this report could not confirm. NOT RE-READ = taken from the audit as written. Statements are sorted by grade inside each file.

### `tests/skills/test_issue_jev_forms.py`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1570** · audit 3 (Pass 1 and Pass 2) · low · `tests/skills/test_issue_jev_forms.py` · FLAG: MISPLACED: a test in the shipped suite that covers one-time research code in `.dev/`. A developer should decide: if the research of issues 1104 and 1731 is finished, move this test beside the research code (outside `tests/`) or remove it; if the code is going to ship, move the code into `src/` first. The open or closed state of issues 1104 and 1731 would settle it. (full profile: `.claude-audit/pass2/batch-18.md`) *[NOT RE-READ by this report]*

### `tests/skills/test_issue_jev_forms_equal_terms.py`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1571** · audit 3 (Pass 1 and Pass 2) · low · `tests/skills/test_issue_jev_forms_equal_terms.py` · FLAG: MISPLACED: same decision as `test_issue_jev_forms.py`; treat the four issue 1731 test files as one unit. (full profile: `.claude-audit/pass2/batch-18.md`) *[NOT RE-READ by this report]*

### `tests/skills/test_issue_jev_forms_run.py`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1572** · audit 3 (Pass 1 and Pass 2) · low · `tests/skills/test_issue_jev_forms_run.py` · FLAG: MISPLACED: same decision as `test_issue_jev_forms.py`. (full profile: `.claude-audit/pass2/batch-18.md`) *[NOT RE-READ by this report]*

### `tests/skills/test_issue_jev_forms_score.py`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1573** · audit 3 (Pass 1 and Pass 2) · low · `tests/skills/test_issue_jev_forms_score.py` · FLAG: MISPLACED: same decision as `test_issue_jev_forms.py`; it must move or go together with the two files that load it. (full profile: `.claude-audit/pass2/batch-18.md`) *[NOT RE-READ by this report]*

### `tests/skills/test_issue_research_jev.py`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1574** · audit 3 (Pass 1 and Pass 2) · low · `tests/skills/test_issue_research_jev.py` · FLAG: MISPLACED: same decision as the issue 1731 files, for issue 1104; treat it and `test_issue_research_runner.py` as one unit. (full profile: `.claude-audit/pass2/batch-18.md`) *[NOT RE-READ by this report]*

### `tests/skills/test_issue_research_runner.py`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1575** · audit 3 (Pass 1 and Pass 2) · low · `tests/skills/test_issue_research_runner.py` · FLAG: MISPLACED: a test in the shipped suite that covers one-time research code in `.dev/`; same decision as above. If it moves out of `tests/`, also remove its entries from `tests/ci_support/timings.json`. (full profile: `.claude-audit/pass2/batch-18.md`) *[NOT RE-READ by this report]*
