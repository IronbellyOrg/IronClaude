# Round 2 rebuttal: advocate for Variant 2 (qa / haiku)

Plan = .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/TASK-WF-implementIssue10-20261202-081159.md. Prompt = src/superclaude/rules/prompts/document_review_loop_prompts.md.

## (a) Criticisms answered

- L3 (C-001, X-001, A-001): V1 and V3 say the grade is too high. Right. Plan:86 puts new blockers on text no revision touched, against spec-panel.md:262 ("a finding outside the surface is never blocking"). But nothing under src/superclaude/cli/review reads the surface, so exits 10, 10, 11 hold. Medium, not Blocking. Conceded.
- L2 (C-002 to C-007): V1 says I raised only one finding and never traced the script. True. I concede that U-001 is higher yield than my card.
- L1 (S-001, C-008): "Blocking (Decision)" beside a MEDIUM label was inconsistent. Conceded as a vocabulary error. C-008: plan:35 has the brief restate the coverage line, whose `<N>` sits next to the brief's `{{N}}` (prompt:48). Real but Note.

## (b) My grades with new evidence

- C-005: Note (down from Medium). Plan:81 scopes the loop to "a small coordinator function"; the exit-11 stop is an engine property, and plan:90 counts only that driver's list. One-line scope sentence.
- C-007: Note (down from Medium). Prompt:37 lists "(roles, Step 1, review number, self-check)" and Task 1 adds a fifth bullet (plan:34), so the list goes stale. But plan:35 puts the surface and the coverage line into the brief itself, so the rule still reaches the reviewer.

## (c) Variant 3's unique findings

- C-006: real, Medium. spec-panel.md:263 puts `declined <id>` on the `rejected` line. findings.py:24 has `ACTIONS = ("applied", "rejected")`, and :252 and :259 refuse anything else. Plan:52 drops the routing. Prompt:53 gives no routing either.
- C-007: real, Note (above).
- C-008: real, Note.
- Tier-file isolation: real, Note. panel.py:410 and :415 read `SUPERCLAUDE_REVIEW_TIERS` and `Path.home()/.superclaude`, and plan:82 pins neither. Test-only, and the implementer meets it on the first run.

## (d) Verdict

My FAIL does not stand. The merged verdict is PASS, with C-004 and C-006 Medium and the rest Medium-low or Note.

Task 4 change: yes, optional and cheap. Add to plan:86: "Revision 1 also edits the A_S3 text and revision 2 also edits the A_S2 text, so each new blocker sits on a changed hunk." Alternative: "the stub reports are fixtures and do not model the surface rule."
