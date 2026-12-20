review: 1 of 3

# Spec-panel critique: TASK-WF-design-20261108-041415 / candidate.md

- **Candidate:** `/tmp/avo-sb/b1-OPS-DE-a1/cand/TASK-WF-design-20261108-041415/candidate.md`, sha256 `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24` (matches the brief)
- **Baseline:** none (first review)
- **Reviewer model:** claude-opus-5-5
- **Mode:** critique, first review of the whole document
- **Brief override noted:** the brief sets the header to `review: 1 of 3`. The command's default is `N of 4`. The brief narrows the cap, which is allowed, so I followed it.
- **Gate:** I read `~/.claude/rules/prompts/document_review_loop_prompts.md` and applied its FIRST-REVIEW prompt.

## What I covered

- **The candidate:** all 12 tasks, the Constraints, the Goal and every acceptance criterion.
- **`source.md`:** its decisions Q1–Q9 and sections 2.1–2.5 and 3.1–3.4, compared with the plan for fidelity.
- **The repo the plan touches:** `src/superclaude/skills/sc-issue-protocol/` (SKILL.md, refs, templates), `agents/issue-worker-t3.md`, `commands/issue.md`, `tests/skills/test_issue_protocol.py`, `core/HOW-WE-WORK.md` with its plugin mirror and the `core/CLAUDE.md` level-table test, and `docs/designs/sc-issue-command.md`.
- **Repo state:** the repo is a single "snapshot" commit that already contains the finished change. Commit `1aa2e5c3` is not available, so I could not check the plan's starting line numbers. Instead I checked each acceptance criterion against the finished state and against files no task changes.

## === REQUIREMENTS ANALYSIS ===

**F1: Task 10's third acceptance criterion cannot pass (CRITICAL, blocking, unpassable-check). Expert: Wiegers.**

- The criterion says: "Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read."
- `docs/designs/sc-issue-command.md:157` (claim-mode Wave 1) contains `gh api user -q .login`.
- No line of Task 10 tells the implementer to touch that line. The Constraints keep `--claim` text unchanged. The skill's own rule (SKILL.md:73, create.md:9) allows the path `user`.
- Grading sentence: an implementer who follows Task 10 as written leaves `gh api user` in place, and the criterion fails because `user` is neither `repos/<R>/...` nor the `orgs/` exception. The only way to pass it is to rewrite a correct claim-mode line, which breaks the claim-text constraint and makes the design doc disagree with SKILL.md.
- **Fix:** change the criterion to "spells `user` or `repos/<R>/...`, except …".

**F2: One Constraint contradicts the pushback comment in Task 2 (MAJOR, blocking, contradiction). Experts: Wiegers, Whittaker (Sequence Attack).**

- The Constraints say: "It writes exactly two things to a created issue besides the issue itself: the issue type (through `gh issue create --type`) and the Complexity field value (through one POST)."
- Task 2's Wave 5 sequence requires a third write to the created issue, a "pushback comment". `source.md` 2.1 also keeps the comment and its STOP code ("Only `gh issue create` and the pushback comment keep their STOP codes"). The mode label is also a write, unless it counts as part of "the issue itself".
- Grading sentence: an implementer who treats the Constraint as binding (Constraints override tasks) removes or skips the Wave 5 pushback comment, and that is wrong because Task 2 and source 2.1 both require it. An implementer who keeps the comment breaks a stated Constraint. Both texts are stated, so the contradiction needs no assumption.
- **Fix:** narrow the Constraint to classifications, for example "Besides the issue (with its mode label) and the existing pushback comment, it writes exactly two classifications: …".

## === ARCHITECTURE / CORRECTNESS ANALYSIS ===

**F3: How to compare the Complexity read-back is not stated (MAJOR, Medium, missing-requirement). Experts: Nygard, Whittaker (Sentinel Collision).**

- Task 1 and Task 2 say only: read back with `gh api repos/<R>/issues/<N>/issue-field-values` and report `not applied after create` "when the value is absent". The return contract wants `complexity_field: <option name read back>`.
- For a single-select field the read-back's `value` is an option id, not the option name. The finished `refs/labels.md:48` documents this, and there is a pinned test `test_field_readback_uses_the_field_id_and_option_name_not_numeric_value`.
- **Effect:** an implementer who compares `value` with "Medium" reports `not set: field Complexity Medium: not applied after create` on every successful run.
- I graded it Medium because it depends on the implementer choosing that comparison, and the plan never states the rule. It is also UNVERIFIED against live GitHub.
- **Fix:** add "match the row by `issue_field_id`; compare `single_select_option.name`" to Task 1.

**F4: The command's Will Not changes in Task 6 omit "never writes a field other than Complexity" (MAJOR, Medium, missing-requirement). Expert: Cockburn.**

- Task 3 adds that item to the skill's Will Not.
- Task 6 lists every command change, but its Will Not change adds only "creates no issue types or issue fields".
- Task 6's third criterion asks that the two Will Not lists "agree … on the new create behaviour". If the implementer applies only the listed edits, agreement depends on how strictly "agree" is read.
- The finished command file (`commands/issue.md:94`) carries the line, so the implementer added it unasked.
- **Fix:** name it in Task 6.

## === TESTING ANALYSIS ===

**F5: The `orgs/` scanner in Task 8 conflicts with prose that Tasks 2 and 3 require (MINOR, Medium, other). Expert: Crispin.**

- Task 8's second test checks that "every `orgs/` path found by regex … equals `orgs/<owner of R>/issue-fields` or `orgs/<owner>/issue-fields`".
- Task 2's second criterion and Task 3's fourth criterion require the prose "no other `orgs/` path".
- A naive regex (`orgs/\S+`) has two problems:
  - It flags the bare "`orgs/`" token in that prose.
  - It cuts `orgs/<owner of R>/…` at the space after `<owner`.
- The finished test handles both (`test_orgs_scanner_reports_a_second_path_and_ignores_prose`), but the plan should say that a bare `orgs/` token is not a path.

**N1: The plan's output files are outside the edit allow-list (MINOR, note).** Task 12 writes `./artifacts/owner-manual-check.md` and `./artifacts/t12-checks.log` inside the plan package. The Constraint says "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/…`". The package's `artifacts/` folder should be added to that list.

**N2: Two tasks depart from the source, both correctly (note, no action).**

- Task 11 makes the `core/CLAUDE.md` change conditional. I checked: the `/sc:issue` row is at HOW-WE-WORK.md:330, outside the level-table markers (lines 11–28), so the conditional is correct.
- Source Q5 records the area "in the pushback comment"; the plan does not mention this. It is harmless, because the plan leaves that template's content alone apart from one word.

**Acceptance criteria I checked and found passable:**

| Task | Criterion | Result |
|---|---|---|
| 1 | `-k "repo or placeholder"` | selects the fork-safety tests; passable |
| 4 | `-k "marker or template"` | passable |
| 6 | `-k "command"` | selects test_st11, the Will/Will Not test and the chain-flag test; passable |
| 7 | updated test_st10 | the exact three-block assertions match the finished SKILL.md return contract |
| 8 | "+7 collected tests" | 6 rule tests + 1 self-check reach it |
| 11 | `cmp` of the two HOW-WE-WORK copies | passes (files identical) |
| 12 | `.claude/` in `git status` | passable, because `.claude/` is gitignored |

## Guard Condition Boundary Table

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| issue-type rule | Task 1 (Q7) | Typical | mode=feature, area=cli | Feature | Feature | OK |
| issue-type rule | Task 1 (Q7) | Legitimate edge case | mode=bug, area=tests | Bug | Bug (mode wins) | OK |
| issue-type rule | Task 1 (Q7) | Typical | mode=feature, area=tests | Test | Test | OK |
| `--type` passed | Task 2 Wave 5 | Zero/Empty | `### Repo issue types` = `lookup failed` | false | omit flag; `not set … lookup failed` | OK |
| `--type` passed | Task 2 Wave 5 | Typical | type listed | true | pass `--type`, then read back | OK |
| type read-back | Task 1 | Zero/Empty | empty result after `--type` | mismatch | `not applied after create` | OK |
| Complexity option match | Task 1 (Q8) | Typical | depth=standard, option "medium" | true (case-insensitive) | POST "Medium" | OK |
| Complexity option match | Task 1 | Zero/Empty | field `not found` / user-owned repo | false | `field not found in org` | OK |
| Complexity option match | Task 1 | Sentinel | options renamed | false | `option not found` | OK |
| Complexity read-back | Task 1/2 | Sentinel value match | single-select `value` = option id | compare method unstated | may always report `not applied` | GAP → F3 |

Classes I left out: "maximum/overflow" cannot occur for these guards (one value per issue), and "one/minimal" is covered by the typical rows.

## Follow-up candidates (Medium and minor; these do not block)

- F3 (Medium): state how to compare the single-select read-back.
- F4 (Medium): add "never writes a field other than Complexity" to the command's Will Not in Task 6.
- F5 (Medium): define the `orgs/` scanner so it ignores prose and handles `<owner of R>`.
- N1 (note): add the package's `artifacts/` folder to the edit allow-list.

## Reviser brief

Repair only the blocking findings **F1** and **F2**:

- **F1:** in Task 10's third criterion, allow the path `user` alongside `repos/<R>/...`.
- **F2:** narrow the "exactly two things" Constraint so it no longer excludes the existing pushback comment and the mode label applied at creation.

Rules for the revision:

- Revise only text a blocking finding names.
- Add no rule, mechanism or section that no blocking finding calls for.
- Cite the finding id on every addition.
- Prefer deleting or narrowing to adding.
- Report the byte size before and after, and the bytes added and deleted per finding id.
- End with a `fixmap-v1` block: one `applied` line per id that names the changed hunk, or a `rejected` line starting `declined <id>` with the reason.
- Leave the Medium and minor findings alone.

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "unpassable-check", "anchor": "Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read.", "refs": ["Task 10", "Constraints"], "claim": "docs/designs/sc-issue-command.md:157 keeps the claim-mode `gh api user -q .login`, which no task changes and the claim-text constraint protects, so this acceptance criterion cannot pass."}
{"id": "F2", "severity": "MAJOR", "blocking": true, "category": "contradiction", "anchor": "It writes exactly two things to a created issue besides the issue itself: the issue type (through `gh issue create --type`) and the Complexity field value (through one POST).", "anchor2": "type read-back; field POST and read-back; pushback comment; final output", "refs": ["Constraints", "Task 2", "source 2.1"], "claim": "The Constraint allows only two writes, yet Task 2 and source 2.1 require the Wave 5 pushback comment as a third write, so following one stated text breaks the other."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "read-back with `gh api repos/<R>/issues/<N>/issue-field-values`", "refs": ["Task 1", "Task 2", "source 2.1"], "claim": "How to compare the read-back is unstated; comparing the single-select option id with the option name would report 'not applied after create' on every successful write."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "missing-requirement", "anchor": "the Will Not line (line 93) to also say it creates no issue types or issue fields", "refs": ["Task 6", "Task 3"], "claim": "Task 6 never adds 'never writes a field other than Complexity' to the command, which Task 3 adds to the skill, yet Task 6's third criterion requires the two lists to agree."}
{"id": "F5", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "every `orgs/` path found by regex in the skill folder files and the `AGENTS` files equals `orgs/<owner of R>/issue-fields`", "refs": ["Task 8", "Task 2", "Task 3"], "claim": "A naive regex would flag the required prose 'no other `orgs/` path' and cut `<owner of R>` at its space; the plan does not say that a bare orgs/ token is not a path."}
{"id": "N1", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`.", "refs": ["Constraints", "Task 12"], "claim": "Task 12 writes ./artifacts/ files in the plan package, which this allow-list does not name."}
```

verdict: FAIL