review: 1 of 3

# Spec-panel critique: TASK-WF-design-20261108-041415 / candidate.md

- Candidate: `/tmp/avo-sb/b2-OPS-DE-a1/cand/TASK-WF-design-20261108-041415/candidate.md`. Its sha256 is `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24`, which matches the brief.
- Baseline: none, because this is a first review.
- Reviewer model: claude-opus-5-5.
- Mode: critique, first review of the whole document. The cap comes from the brief: 3 reviews.
- Inputs I read:
  - the candidate;
  - its `source.md` (the design, sections 1 to 3.4);
  - `~/.claude/rules/prompts/document_review_loop_prompts.md`;
  - the live repo at commit `73a6ca6`: `sc-issue-protocol/` (SKILL.md, refs, templates), `agents/issue-worker-t3.md`, `tests/skills/test_issue_protocol.py`, `docs/designs/sc-issue-command.md`, `core/HOW-WE-WORK.md`, `core/CLAUDE.md`, and the test files that check the HOW-WE-WORK mirror.

## Coverage statement

I reviewed all 12 tasks, the Constraints and the Goal. I checked them against the source design and against the files and tests the plan names.

The repo snapshot already contains most of the planned change. For example, `refs/labels.md` already carries the new rules, the return contract already has three blocks, and the orgs and POST tests already exist. Because of this I used the snapshot to check things the plan depends on:

- the names of the tests;
- the Will Not tokens;
- the five-ref inventory;
- the `-k` selectors;
- the `gh api` lines in the design doc;
- whether `core/CLAUDE.md` copies the `/sc:issue` row. It does not, so the conditional in Task 11 holds.

The plan's line numbers no longer match the files. The plan already says to re-read them before each edit, so this is not a finding.

I did not run any GitHub write and did not run the test suite. The plan itself marks the GitHub behaviour as UNVERIFIED.

## Requirements analysis (Wiegers, Adzic, Cockburn)

**F1 (MAJOR, blocking, category unpassable-check), Task 10, acceptance criterion 3.** The criterion requires that every `gh api` path in `docs/designs/sc-issue-command.md` spells `repos/<R>/...`, apart from the one `orgs/` read. The doc's claim section has `gh api user -q .login` (line 157 in the live file). That `user` path is allowed by SKILL.md's call rule ("`user` or spells `repos/<R>/...`"). The claim flow really runs it, and the Constraints keep claim text unchanged.

Grading sentence: an implementer who follows Task 10 as written must remove or rewrite the claim-flow `gh api user` line to pass criterion 3. That is wrong because the line correctly documents the unchanged claim behaviour. If they leave the line, the criterion cannot pass.

Fix: allow `user` in the criterion ("`user` or `repos/<R>/...`, except …").

**F2 (MAJOR, Medium, category missing-requirement), Tasks 1 and 2: the Complexity read-back.** The plan says to read back with `gh api repos/<R>/issues/<N>/issue-field-values` and to report `not applied after create` "when the value is absent". It never says how to compare.

For a single-select field, the read-back's `value` is an option id, not the option name. The live `labels.md` "Field read-back shape" section says so, and `test_field_readback_uses_the_field_id_and_option_name_not_numeric_value` pins it. I did not verify this against GitHub's docs in this session. Comparing `value` with `Medium` would report `not set` on every successful run and leave `complexity_field` null.

This is Medium rather than blocking because the text allows a correct reading. The finding is a missing requirement, not stated text that does harm.

**F3 (MAJOR, Medium, category contradiction), Constraint 5 against Task 2.** Constraint 5 says the skill "writes exactly two things to a created issue besides the issue itself" (the type and the field). Task 2's Wave 5 keeps the pushback comment, which is a separate write to the issue. The mode label is also passed at create time. Only the worse reading (dropping the pushback comment) produces a wrong outcome, and the concrete task text points the other way, so this is Medium.

Fix: "besides the issue itself, its mode label and the pushback comment."

## Architecture and adversarial analysis (Fowler, Nygard, Whittaker)

**F4 (MINOR), reason text for a repo owned by a user.** Source 2.5 maps "the repo belongs to a user" to the reason `field not found in org`. Task 5 records every failed read as `lookup failed: <reason>`, and `orgs/<user>/issue-fields` answers 404, which is a failed read. The output line would say `lookup failed`, not `field not found in org`. The issue is still created and the line is still printed. Only the reason wording differs.

**F5 (MINOR), Task 8 test 2 regex.** It says "found by regex" with no rule for prose. `create.md` and `SKILL.md` are required to say "no other `orgs/` path", so a naive regex such as `orgs/\S*` flags that sentence. The implementer would see the test fail on its own files and fix it. The live test excludes prose; the plan does not say to.

Attack, Sentinel Collision: the prose "`orgs/` path" collides with the scanner's pattern, so test 2 fails on correct files until the regex is narrowed.

## Testing analysis (Crispin, Gregory)

- I checked the `-k` selectors in Tasks 1, 4, 6 and 11, the Will Not tokens in Task 3, the inventory test for the five refs, and the three-block assertions in Task 7 against the live test file. They are consistent.
- "At least seven" new tests matches the six rule tests plus one self-check.

**F6 (MINOR), Task 12 outputs against Constraint 1.** Constraint 1 limits edits to `src/superclaude/`, `tests/`, `docs/` and the sc-recommend refs. Task 12 writes `./artifacts/owner-manual-check.md` and `./artifacts/t12-checks.log` in the task package, which is outside that list. It is a literal conflict, but writing the package's own artifacts is clearly intended.

**F7 (MINOR), Task 6 `--mode` row.** The row text says "the Feature or Bug issue type". A feature in area `tests` gets Test. The `--type` row covers that case, so the row reads as incomplete rather than wrong.

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| wanted type listed in scout | Task 1 step 2 / Task 2 W5 | Zero/Empty | `### Repo issue types` empty or `lookup failed` | false | omit `--type`; `not set: issue type <name>: type missing in repo` or `lookup failed` | OK |
| wanted type listed in scout | Task 1 step 2 | Typical | `Feature` listed | true | pass `--type "Feature"`, then read it back | OK |
| wanted type listed in scout | Task 1 step 2 | Legitimate Edge Case | mode feature, area `tests`, no `Test` type in repo | false | `not set … type missing in repo`; issue created | OK |
| type read-back equals wanted | Task 1 read-back | Zero/Empty | `""` (silent drop) | false | `not applied after create` | OK |
| Complexity option present | Task 1 POST step | Zero/Empty | field absent or lookup failed | false | `field not found in org` / `lookup failed` | OK, except F4 for user-owned repos |
| Complexity option present | Task 1 POST step | Sentinel Value Match | option `medium` in another case | true | matched without regard to case | OK |
| POST exit code | Task 1 POST step | Maximum/Overflow | 403/404/422/503 | non-zero | `write failed (<first line>)` | OK |
| field read-back contains value | Task 1 read-back | Typical | `value` = option id (single-select) | depends on how it is compared | unspecified | GAP (F2, Medium) |
| mode label in repo labels | Task 1 step 1 | Zero/Empty | repo has no `enhancement` | false | `not applied: label missing in repo: enhancement` | OK |

The One/Minimal input class is left out for every guard. Each value is a single name or option, so "one" is the Typical row.

Quantity flow: there is no pipeline with diverging counts. `classification_missing` is a 1:1 copy of the `not set` lines.

## Follow-up candidates (Medium and minor; these do not fail the review)

- F2 (Medium): say how to compare the field read-back, using `issue_field_id` plus `single_select_option.name`.
- F3 (Medium): narrow Constraint 5 so it allows the label and the pushback comment.
- F4 (minor): reason text for a repo owned by a user.
- F5 (minor): Task 8's orgs regex should ignore the prose "`orgs/` path".
- F6 (minor): add the package `artifacts/` to Constraint 1.
- F7 (minor): mention Test in the `--mode` row.

## Reviser brief

Repair only blocking finding **F1**. Revise only the text that F1 names: Task 10, acceptance criterion 3. Add no rule, mechanism or section that F1 does not call for, and cite F1 on every addition. Prefer deleting or narrowing text over adding it. Report the byte size before and after, and the bytes added and deleted per finding id. End with a `fixmap-v1` fix map with one line per blocking id: either `applied`, naming the changed hunk, or `rejected` with a reason that starts `declined F1`. Leave the Medium and minor findings alone, and do not award yourself a PASS.

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read.", "anchor2": "`--claim` behaviour and text stay unchanged", "refs": ["Task 10", "Constraints"], "claim": "docs/designs/sc-issue-command.md documents the unchanged claim call `gh api user -q .login`, so Task 10 criterion 3 can only pass by misdocumenting the claim flow."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "read-back with `gh api repos/<R>/issues/<N>/issue-field-values`", "refs": ["Task 1", "Task 2", "source 2.1"], "claim": "The plan never says how to match the read-back; for a single-select field `value` is an option id, so comparing it with the option name reports not set on every success."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "writes exactly two things to a created issue besides the issue itself", "anchor2": "pushback comment; final output with every `not applied` and `not set` line", "refs": ["Constraints", "Task 2"], "claim": "Constraint 5 forbids writes other than the type and the field, while Task 2 keeps the pushback comment on the created issue."}
{"id": "F4", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "a failed read is recorded as `lookup failed: <reason>` and the worker continues", "refs": ["Task 5", "source 2.5"], "claim": "For a repo owned by a user the orgs read fails with 404, so the line says lookup failed instead of field not found in org."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "every `orgs/` path found by regex in the skill folder files and the `AGENTS` files", "refs": ["Task 8", "Task 2"], "claim": "A naive regex flags the required prose 'no other `orgs/` path', so the test fails on correct files until the regex is narrowed."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "Then write `./artifacts/owner-manual-check.md` in this package.", "anchor2": "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`.", "refs": ["Task 12", "Constraints"], "claim": "Task 12 writes package artifacts outside the paths Constraint 1 allows."}
{"id": "F7", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "the Feature or Bug issue type and the `enhancement` / `bug` label", "refs": ["Task 6", "source Q7"], "claim": "The --mode row omits Test, which a feature in area tests receives."}
```

verdict: FAIL