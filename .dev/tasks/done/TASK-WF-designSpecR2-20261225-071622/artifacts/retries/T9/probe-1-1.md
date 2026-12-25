a36685396ac79e1a1cbb6568f1c3d5d96b5e2136
family: verify-pointer
defect form: a pointer in VERIFY names a part of SKILL (a section, a step or a bullet) that does not hold everything the VERIFY sentence says it holds.
command: grep -n -e 'of that step' -e 'Wave 3: Validate' -e 'Wave 2: Review' -e 'Purpose' src/superclaude/skills/sc-pr-submit-protocol/refs/finding-verify.md
before:
17:(`sc-auggie-review-protocol/SKILL.md`, the **Hallucination contract** line of `## Purpose`), reused verbatim:
27:(non-negotiable)"** (`sc-auggie-review-protocol/SKILL.md`, step 3 of `### Wave 3: Validate & Synthesize`), reused by reference:
30:   (where possible) confirm the cited snippet actually appears on that line (the first bullet of that step).
31:2. For PR/diff mode, additionally confirm the line is within the diff hunks (the PR/diff bullet of that step).
33:   promote on success, **drop and log** on failure (the `needs-grounding` bullet of that step).
42:(`sc-auggie-review-protocol/SKILL.md`, `### Wave 2: Review Pass` and `### Wave 3: Validate & Synthesize`): the verification fans out across findings **in
coupled sites: line 30 is the flagged site. Lines 17, 27, 31, 33 and 42 are the same form and were read against SKILL: the contract sentence is in the `## Purpose` section (SKILL:22), the validation pass is step 3 of Wave 3 (SKILL:279), the PR/diff bullet is SKILL:284, the `needs-grounding` bullet is SKILL:285, and the independent pass and the cross-check are in Wave 2 and Wave 3. None needs a change.
after:
17:(`sc-auggie-review-protocol/SKILL.md`, the **Hallucination contract** line of `## Purpose`), reused verbatim:
27:(non-negotiable)"** (`sc-auggie-review-protocol/SKILL.md`, step 3 of `### Wave 3: Validate & Synthesize`), reused by reference:
30:   (where possible) confirm the cited snippet actually appears on that line (the first two bullets of that step).
31:2. For PR/diff mode, additionally confirm the line is within the diff hunks (the PR/diff bullet of that step).
33:   promote on success, **drop and log** on failure (the `needs-grounding` bullet of that step).
42:(`sc-auggie-review-protocol/SKILL.md`, `### Wave 2: Review Pass` and `### Wave 3: Validate & Synthesize`): the verification fans out across findings **in
