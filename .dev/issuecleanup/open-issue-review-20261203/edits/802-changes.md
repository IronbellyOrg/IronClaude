- Added the "Updated 2026-12-03" block at the top | review of issue 802
- Local plan files and per-section analysis marked as not in the repository, optional background | review; the issue itself already calls them local, not pushed; not re-checked on origin/integration beyond that
- Added a "Related issues and code" list: PR 1029 worker `Secrets:` rule | src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:26, src/superclaude/core/WORKER-CONTRACT.md:453
- Added PR 1017 (issue 790) and PR 968 as the already built handoff prompt rules | relevance review (PR bodies not re-read here)
- Said the secret half reuses the existing scanner | src/superclaude/cli/audit/credential_scanner.py:64 (REDACTION_MARKER), :157 (redact_output)
- Added a starting list of real write paths in the issue_pipeline package and the claim and closeout skills; stated `escalate` is not a planned verb | src/superclaude/cli/issue_pipeline/complete.py:212 (_comment_body), :393 (complete), :517 (advance); src/superclaude/cli/issue_pipeline/ (brief.py, handoff.py, approval_line.py, release.py, cli.py); src/superclaude/skills/sc-issue-protocol/SKILL.md; src/superclaude/skills/sc-closeout-protocol/SKILL.md and scripts/settle.sh; docs/designs/sc-closeout.md:20
- Added the dependency note on issue 1088 | issue 1088 is OPEN (closeout work report entry step drop); issues 795 and 720 are CLOSED NOT_PLANNED
- Added an "Open decisions for the owner" heading with the secret handling policy and options A, B, C | classify/802.md criterion 4; relevance/802.md recommended change 3
- Added a pick-up line: worker-side rule already built, reuse the scanner | PR 1029 files above
- Kept unchanged: every original heading, the "Edited 2026-12-02" bullet, What to build, Done when, Claimant instruction, research and debate results, Watch out text (including its existing cut-off ending "the U54 ..."), the pick-up note's other lines
not applied: "Drop references to local-only plan files": not dropped, kept as optional background, because the rule says to keep owner wording where it still holds and the plan is named as source of DEC:198 and QG2:18 quotes
not applied: "Record the policy as fail closed": not recorded as decided, because no owner ruling was found (the closeout design's "ruling 17" covers dashes and secrets in text, not the fail-closed choice); listed as an open decision instead
not applied: "Drop escalate as a planned verb": the existing 2026-12-02 edit already says it does not exist; added "not a planned verb" to the write path list
open decisions: Secret handling policy: (A) fail closed, text not sent, match never logged; (B) mask with [REDACTED] and send, never log the match; (C) follow OD-4, keep the match in the action log (not recommended)
note: the original body ends with a cut-off sentence ("the U54 ...") and has no template marker comment; both left as they were
title: keep
