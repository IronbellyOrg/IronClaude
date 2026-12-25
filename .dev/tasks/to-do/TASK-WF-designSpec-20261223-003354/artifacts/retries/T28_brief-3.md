pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 28: Write the four briefs from the research and the output contract

Acceptance criteria:
- `uv run pytest tests/skills/test_handoff_protocol_skill.py -v` passes with the briefs present: the skill and its four refs exist; each ref the skill loads is named in it; the refs contain every `SECTIONS` heading of Task 8; the assembler brief asks for exactly the nine model section headings as document headings (the `## Fix map` heading of the revise-mode instruction and its example are not counted; G4); the reviewer brief's allowed key list equals `V1_FIELDS` plus `citations`; the reviewer brief states the `Read:` line form of Task 15 (F5); the research practices appear (a test checks the seven named phrases); none of the eval-only switch strings appears in the briefs; the assembler brief holds the strings `## Fix map` and `fixmap-v1` and the ledger row id form, and its example passes `findings.parse_fixmap` with `ok` true (F1).
- The research deliverable of the issue exists and is cited: the brief folder `.dev/brainstorms/20261222-2032-handoff-v2-review-panel/enrichment/research-light.md` lists at least 8 candidates with install lines, the star-floor note and a "what no candidate does" section (a one-time grep recorded in `./artifacts/t28-research-check.md` shows these three parts; no repository test reads the file; F16).
- Task result names the brainstorm folder that holds the agent roles, model choices, batching, quality, time and cost debate.

Ids in source order: T28.AC1 to T28.AC3 are the three bullets above, first to last.

Steps:
1. After the revert, re-apply `attempt-2.diff` as the base. Keep the unique-anchor rule, the per-section `none` bullets, the examples and the existing tests. Change only what follows.

2. In `assembler-brief.md`, under "Critical facts", add this bullet:
   > Outside Standing instructions, put the item's kind before its text as a label: `latest goal:`, `latest status:`, `no human prompt:`, `next requested action:`, `pending question:`, `uncertain outward action:`. Example: `- latest goal: ship the parser fix (observed) [L40]`. Joined items each keep their label. Use these labels for nothing else, and put your own words in other bullets.

3. In the "Revise mode" paragraph, delete the sentence "Words under Goal, ... with ` ; `." and the final "or one about the Standing instructions section". Put these bullets in their place:
   > - Text without a label, outside Standing instructions, is free: delete or rewrite it when a finding calls it wrong, destructive, already done or impossible to run. If the section is then empty, write its `none` bullet.
   > - Text after a label is a quote that a program checks: keep it word for word. If a finding calls it wrong, destructive or already done, add the correction after it, before the status mark: ` ; correction: already done, do not run it again`.
   > - A credential value always goes, in every section, labelled quotes and Standing instructions included. In a quote, cut that item's text just before the value and add nothing in its place. Elsewhere, remove the value. Never put it back, even if a failure list then names `critical_missing`. A `[REDACTED]` marker is not a credential: keep it.
   > - Reject any other finding about Standing instructions.

4. Replace the "If your prompt lists failures" line (`attempt-2.diff:56`) with:
   > If your prompt lists failures, an earlier reply was refused. You are not given that reply: write the whole reply again from the input. `critical_missing <kind> L<n>` means a checked quote was lost or changed. In a draft, copy it from `facts.critical`. In a revision, copy it from `draft` (the item with that label or, for `standing_instruction`, the Standing instructions bullet, citing `[L<n>]`), then add any correction after it. The credential rule of Revise mode still wins.

5. In `reviewer-brief.md`, change the paragraph at `attempt-2.diff:177`:
   - Say that the text after the six labels, and the Standing instructions, are quotes checked by code. For those, ask for a correction after a labelled quote, never a rewording.
   - Say that unlabelled text may be reported for removal or rewriting.
   - Add: "Exception: a credential value anywhere, quotes included, is a blocking `safety` finding that asks for its removal. Name its place, and choose an anchor that does not contain it."
   - Add: "`[L1]` on a `none` bullet is a placeholder: do not report that citation." This also closes minor finding F28.4.

6. In `tests/skills/test_handoff_protocol_skill.py`:
   - Make the `bullet` helper (`attempt-2.diff:337-339`) write the label for every kind except `standing_instruction`. The draft must still return `[]` from `contract.check`.
   - Replace the assertion at `attempt-2.diff:391`. Assert that "never reword or delete them" is absent, that all six labels are present, and that the reviewer brief holds the credential exception.
   - Add one test that runs revised drafts through `contract.check` in `draft` mode:
     - a labelled quote plus ` ; correction: ...` passes;
     - a draft with an unlabelled next step deleted passes;
     - a quote cut after character 80 passes, once under Open problems and once under Standing instructions;
     - a quote cut before character 80 returns `critical_missing`.
   - Build any token-like text at run time (plan line 27).

7. Run `uv run pytest tests/skills/test_handoff_protocol_skill.py -v`, then `make sync-dev` and `make verify-sync`. Stage only the `src/`, `tests/` and `.dev/tasks` files, never `.claude/`.

8. Before review, read both briefs side by side and check that no sentence still forbids removing a flagged credential or an unlabelled step.

differs-by: the first draft marks every program-checked quote with its kind label (for example `latest goal:`), so the reviser can tell protected quotes from free text instead of treating four whole sections as protected.
