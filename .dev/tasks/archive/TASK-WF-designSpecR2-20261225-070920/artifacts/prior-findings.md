```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.79
citations_total: 95
citations_revalidated: 95
citations_dropped: 0
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Review of the implementation plan for issue 1793, deliverable 1

## In plain words

Background: This is the second review, before any building, of the plan that moves the `/sc:auggie-review` command from the `auggie` command line program to the Augment code search tool. The first plan failed its review and was written again; this report reviews the new one. Two independent reviewers checked it against its design and requirements, and a structured debate merged what they found.
What each answer does: No answer needed. The plan generator repairs the plan from this report by itself.
Risks: The plan fails this review with 5 blocking findings, so building from it as written would leave required behaviour out and would push the builder to widen the list of allowed commands. One blocking finding (M5) came from the fault-finding round only. Reviewer 2 was served by a different model than the one pinned for it.

## Verdict

**FAIL.** 5 blocking findings, 5 Medium, 2 Note. 1 finding carries the label CRITICAL (M1, a safety point).

- Plan reviewed: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md` (301 lines, 17 tasks, 7 phases). It is the regenerated plan; the first plan failed its review with 7 blocking findings (`.dev/reflect/pre-issue-1793-20261225054626/REPORT.md`).
- Reviewed against: `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md` and the requirements file `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md`.
- Why the status is `partial` and not `success`: the debate ended with two high-severity points from its fault-finding round unaddressed (depth standard has no third round). Both were checked against the cited lines by the debate judge and folded into findings M5 and M1.
- Debate agreement: 14 of 14 points (1.0). The confidence figure 0.79 is the mean of the two blind calibration scores of the reviewer cards before a gate that did not apply (0.75 and 0.83); with that gate both calibrators returned 0.30, because they were handed no rubric and used one written for another command (`panel/notes.md`).
- Nothing was run: this review reads the plan, it does not test a built change.

## Coverage

- Labelled requirements: 8 of 8 are named by at least one task (`coverage_pct` 1.0).
- Requirements read from the design text (rows INF-001 onward): 40 of 52 match a task by wording; with the labelled ones that is `coverage_pct_union` 0.8. The design labels far fewer requirements than it states (`coverage_degraded: parsed-sparse`), which is why the review went to two reviewers.
- [INFERRED] Most unmatched rows are covered in substance by a task that points to the design section instead of repeating its words; the findings below name the ones that are not.

## Findings

### Finding M1 (Blocking (Safety))

- **Claim:** Task 6 requires every shell command in a code block or inline code of SKILL to be covered by the permission list, and says a gap is closed by adjusting the list. SKILL keeps or gains text that names commands it must never run or only mentions (git add -N, gh pr review --approve, gh auth login, and gh pr review with no option in pinned lines), and its copy block uses the shell word read. As written the check fails, or the list gains permission to stage files or to approve pull requests. Repair: check only the programs started by the commands SKILL tells the lead to run; say that shell built-in words are not programs; say that a banned or advisory mention is never a reason to add an entry.
- **Requirement ids:** FR-1.19, FR-1.8
- **From:** reviewer-1:F1, INV-002
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:131`: "Every shell command in a code block or inline code of SKILL is covered by an entry"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:56`: "`git add -N` is never run"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:125`: "only the program wording is replaced"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:101`: "never back to a wildcard for `gh` or `git`"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:256`: "finds every command of SKILL covered by a listed entry"
  - `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:378`: "Use `gh pr review --approve` or `--request-changes`"
  - `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:392`: "`gh auth login` hint"

### Finding M2 (Blocking (Missing))

- **Claim:** The requirements say a snapshot stopped for size lists its subfolders with their counted lines. Task 2 lists the snapshot guards without it, Task 3 writes the size stop without it, and no check looks for it, so every acceptance check passes with the behaviour absent. Repair: add the list to the task that writes the size stop, with a check, and say what is listed for a single file or a folder with no subfolders.
- **Requirement ids:** FR-1.9, FR-1.11
- **From:** reviewer-1:F2, INV-009
- **Evidence:**
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:194`: "A size stop lists the subfolders with their counted lines."
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:56`: "and the snapshot guards of FR-1.9 (one readable file, or one directory;"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:63`: "each of the three snapshot guards are present."
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:74`: "the size table of FR-1.11 with its stop message"

### Finding M3 (Blocking (Missing))

- **Claim:** Behaviours of the requirements' Cases table reach no task and no check: the report text No changes to review for an empty diff; for a deleted file, that a finding cites a remaining line or is listed with the file name and no line number; for a renamed file, that the new path is cited. A deleted file's numbered copy is the merge-base version, so without the rule a finding can cite a removed line while the report names the head commit. Repair notes: the deleted-file rule belongs in PROMPTS, because the agent text is fixed, and such an item must not be dropped by the line check; the rule not to post on an empty result exists already; the old-name search is partly covered by the name search.
- **Requirement ids:** FR-1.10, FR-1.16, FR-1.30, INV-R1
- **From:** reviewer-1:F5, INV-004, INV-007
- **Evidence:**
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:501`: "Write `REVIEW.md` saying `No changes to review`"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:503`: "A finding must cite a remaining line"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:505`: "Cite the new path."
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:488`: "Every finding in the report cites a line that exists in the version named"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:74`: "each file marked added, changed, renamed, deleted or binary"

### Finding M4 (Blocking (Decision))

- **Claim:** Task 1's acceptance line says ENGINE-TEST calls no program outside git, and Task 3 requires ENGINE-TEST to run the copy block extracted from SKILL, which is a shell loop. The closing review of the implement command checks every task's acceptance line against the finished files, so the two lines cannot both hold and the plan could not close. The requirements allow a fixed git or shell step in a temporary repository. Repair: let Task 1's line allow a shell for that one fixed block, and say what the test runs if Task 16 splits the block.
- **Requirement ids:** FR-1.10
- **From:** reviewer-2:F1, INV-008
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:46`: "calls no model and no program outside `git`"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:83`: "the copy block extracted from SKILL, run on changed, added, renamed, deleted and oddly named files"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:151`: "while IFS="$(printf '\t')" read -r st p; do"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:44`: "A few static checks also run a fixed `git` or shell step in a temporary repository"

### Finding M5 (Blocking (Missing))

- **Claim:** No task tells the lead to read pull request content, or to check each cited line, from the numbered copies of the reviewed commit. Task 5 gives the line check its match rule only, and today's SKILL reads the cited file from the checkout. An implementer following the plan keeps the checkout read, so a pull request review checks findings against whatever is checked out. The rule that the lead may append more copies is in no task either. Repair: one sentence in the Wave 3 task (and the lead pass) with a check.
- **Evidence validator:** Dropped: 'and the plan states the source of content for local modes only'. The plan also states it for pull requests: plan line 281 says 'The report header names the pull request head commit as content source', and line 109 requires every header form of FR-1.25, which includes the pull request head commit form (merged-requirements.md line 279). The main point, that no task body tells the lead to check cited lines against the numbered copies, holds. The claim above is the narrowed one.
- **Requirement ids:** FR-1.23, FR-1.10, INV-R1
- **From:** INV-001
- **Evidence:**
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:270`: "Each cited line is read from the source of Q2, never from another version."
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:197`: "The lead may append more copies during the run"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:109`: "gets the match rule (white space collapsed, masked parts skipped"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:113`: "The match rule, the one correction to the nearest matching occurrence"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:82`: "Local or unpushed content is stated as read from the working tree."
  - `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md:230`: "`Read` the cited file at the cited line range"

### Finding M6 (Medium)

- **Claim:** Task 16 counts as complete once any coordinator answer is quoted, an answer of run again or do not ship included; nothing then holds the pull request text task back beyond the wait for that answer.
- **Requirement ids:** FR-1.44
- **From:** reviewer-1:F3
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:283`: "or when the coordinator's answer to the one question is quoted"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:287`: "the pull request text task starts only after the answer"

### Finding M7 (Medium)

- **Claim:** Task 16 does not record which reviewer agent definition served the deep run, so a run served by the older agent text could pass as evidence for the new one. The plan does say that the run follows the project copies of the command and the skill.
- **Requirement ids:** FR-1.28, FR-1.44
- **From:** reviewer-1:F4
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:275`: "one agent run shown to be grounded in numbered copies"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:273`: "The run follows the project copies of the command and the skill that Task 15 made"

### Finding M8 (Medium)

- **Claim:** The check that the grading tables of RUBRIC did not change compares stored counts only, so a changed table cell passes.
- **Requirement ids:** FR-1.24
- **From:** reviewer-1:F6
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:161`: "ENGINE-TEST compares with stored counts taken from the file before the edit"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:189`: "RUBRIC: wording only, same line count, same table rows (FR-1.24)."

### Finding M9 (Medium)

- **Claim:** More sentences of requirements that a task names by id are in no task body that writes the skill file and in no static check: that audit.log records both commits and the merge base (only the live run of Task 16 looks at it); a snapshot path inside .dev/ is never left out of the count; a failed run with a usable output folder still writes a short REVIEW.md; HEAD and the first snapshot hashes are saved at collection, which the second comparison of Task 5 needs.
- **Evidence validator:** Dropped: 'audit.log records both commits and the merge base (Task 16 reads it after the one allowed run);'. Plan line 275 puts it in Task 16's body and line 282 makes it an acceptance check. The narrower point holds: no task that writes the skill file tells it to record these, and no static check looks for it. The claim above is the narrowed one.
- **Requirement ids:** FR-1.4, FR-1.11, FR-1.22, FR-1.30
- **From:** INV-005, INV-006
- **Evidence:**
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:169`: "`audit.log` records both commits and the merge base."
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:208`: "A snapshot path inside `.dev/` is never left out."
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:339`: "still writes a short `REVIEW.md`"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:267`: "save `HEAD` and the diff at collection"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:74`: "leave out `.dev/**`, count again"

### Finding M10 (Medium)

- **Claim:** Two more Cases rows reach no task: in local diff mode a link that leaves the repository is not followed (the plan states this for snapshots only), and for a merged pull request a search hit in a changed file is not a second place with the same problem.
- **Requirement ids:** FR-1.9, FR-1.44
- **From:** INV-003
- **Evidence:**
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:506`: "do not follow a link that leaves the repository"
  - `.dev/brainstorms/20261225-041929-auggie-review-mcp-refactor/merged-requirements.md:509`: "a hit in a changed file is not a second place with the same problem"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:56`: "a symbolic link that leaves the repository is not followed"

### Finding M11 (Note)

- **Claim:** Task 13 names only gh lines, but the pinned-line test also matches the new git add -N line of SKILL; the test fails until a row is added, so the implementer will notice.
- **Requirement ids:** NFR-5
- **From:** reviewer-1:F7
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:226`: "Update the row of every `gh pr` or `gh api` line that Tasks 2, 6 and 7 changed"

### Finding M12 (Note)

- **Claim:** Task 17 requires fixed figures such as 5000 and eight in the pull request text, while its check says every figure comes from the two run records; the check should say every measured figure.
- **Requirement ids:** 
- **From:** reviewer-1:F8
- **Evidence:**
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:294`: "eight known token shapes only"
  - `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/TASK-WF-designSpecR2-20261225-063158.md:301`: "Every figure in the text is taken from"

### Not defects

- Reviewer 2's second finding (a row missing in this review's own coverage table): the plan supplies the helper (plan line 41), so nothing is missing from the plan.
- Submodules (part of reviewer 1's F5): nothing needs to be built for them.

### Unresolved in the debate

- None between the two advocates (14 of 14 points agreed). M5 came from the fault-finding round only and was not debated; the debate judge re-read its citations and the evidence validator re-read them again.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | No test calls a model. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:19` | matched Task 14 |
| INF-002 | Exactly one small real review of a merged pull request is allowed before the pull request. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:19` | matched Task 16 |
| INF-003 | Nothing under `.claude/` is staged. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:19` | matched Task 15 |
| INF-004 | One list is added: `degraded` (strings; `search:absent`, `search:failed`, and the `graph:*` tokens of `~/.claude/CODEGRAPH.md`). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:57` | no task matched by wording |
| INF-005 | Values that come from the reviewed change (paths, names, finding text) reach a command only through a file, or as a quoted shell variable read from a file, never typed into the command text. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:61` | matched Task 16 |
| INF-006 | If the fetch by id fails, the run fetches `refs/pull/<N>/head` once and confirms that it resolves to `headRefOid`; if that fails too, the run stops with status `failed`. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:82` | no task matched by wording |
| INF-007 | The names file, each `inline-<n>.json`, each findings file, `REVIEW.md` and `audit.log` are written with the Write tool, not through the shell. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:84` | matched Task 16 |
| INF-008 | The implementer adjusts an entry only when the static check "every command of SKILL is covered by a listed entry" or the live run shows a gap, and never back to a wildcard for `gh` or `git`. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:101` | no task matched by wording |
| INF-009 | `names.txt` holds at most 40 names, each at least 4 characters long, taken from the changed or removed definitions (functions, classes, constants, options, file names without extension). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:107` | no task matched by wording |
| INF-010 | If `name-search.txt` is over 256 KiB, the search is repeated once with `-C 0` in place of `-C 10`. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:107` | matched Task 3 |
| INF-011 | A static check runs the base rule in a temporary repository for a merge commit and for a squash commit and compares the file list. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:108` | matched Task 3 |
| INF-012 | The `## Audit` list gains the line `- Chunks with two sources: <N> of <M>`. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:109` | matched Task 5 |
| INF-013 | In addition, every finding that cites one of the named files is checked once more against the current content by the rule of FR-1.23, and dropped when it no longer matches. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:110` | no task matched by wording |
| INF-014 | Then it posts that file as the summary, with no inline comment. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:111` | matched Task 6 |
| INF-015 | Chunks are numbered `01`, `02`, ... in path order; the findings files are `findings-01.json` and `findings-reviewer-01.json`. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:115` | matched Task 3 |
| INF-016 | The per-viewpoint section of PROMPTS (lines 136-144) and SKILL step 4 of Wave 2 (line 205) are deleted and not replaced (decision Q1 of the requirements). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:116` | no task matched by wording |
| INF-017 | `--auggie-model` row removed with no notice; `--force` row added (default off; reviews a change over 5000 counted lines in chunks and leaves nothing out) | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:129` | no task matched by wording |
| INF-018 | Word for word, plus the one sentence of FR-1.35 | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:133` | matched Task 1 |
| INF-019 | The data rule of FR-1.18 is placed directly after the "Hallucination contract" paragraph. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:140` | matched Task 2 |
| INF-020 | Step 3: only `git rev-parse --is-inside-work-tree` and `gh auth status`. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:144` | matched Task 2 |
| INF-021 | Step 7 (codegraph readiness) unchanged. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:145` | matched Task 3 |
| INF-022 | only paths that match `[A-Za-z0-9._/@+ -]+` are listed, the others are reported as not reviewed (`unusual file name`). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:147` | matched Task 6 |
| INF-023 | If this block causes a permission prompt in the live run, it is split into one `git show` command per file under the listed `Bash(git show *)` entry, each path single-quoted after the regex check. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:158` | matched Task 16 |
| INF-024 | Step 3 keeps the name `File:line validation pass` and gets the match rule of FR-1.23 | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:160` | matched Task 5 |
| INF-025 | Summary header: `auggie_chunks` becomes `review_passes`; `status` gains `failed`. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:160` | matched Task 5 |
| INF-026 | inline comments through `inline-<n>.json` and `--input`; `commit_id` is the reviewed head commit. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:174` | matched Task 6 |
| INF-027 | The two `--revagent` rows stay word for word. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:176` | matched Task 6 |
| INF-028 | Heading kept; table and promise replaced by one sentence; the measured row of the live run is added afterwards (FR-1.32). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:177` | no task matched by wording |
| INF-029 | The category list of the finding shape is the one of line 49, which matches RUBRIC. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:181` | matched Task 1 |
| INF-030 | Until the yes arrives, AGENT is not edited and every other part is built. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:185` | no task matched by wording |
| INF-031 | RUBRIC: wording only, same line count, same table rows (FR-1.24). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:189` | matched Task 8 |
| INF-032 | FALLBACK: FR-1.37 (line 28 byte for byte; line 37 replaced; four status rules; the limited sentence at 56-57; the data rule; no shell or version-control command words in the added text). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:195` | matched Task 9 |
| INF-033 | VERIFY: FR-1.39 (section names in place of line numbers). | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:196` | matched Task 9 |
| INF-034 | Dated records are not touched. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:198` | matched Task 11 |
| INF-035 | three tests with `git` in a temporary directory: the merge-base diff includes committed, staged and unstaged work (FR-1.6), the copy block extracted from SKILL (FR-1.10), and the base rule for a merge commit and a squash commit (gap 2) | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:207` | matched Task 3 |
| INF-036 | While building, only the affected test files are run. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:216` | matched Task 10 |
| INF-037 | If it is not there when everything else is done, the run waits for it; the pull request is not opened with the old agent text, because SKILL would then brief an agent that still carries a shell and a skip list. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:225` | no task matched by wording |
| INF-038 | Merge of the development branch into the feature branch, full test and lint run, commit, push, pull request. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:228` | no task matched by wording |
| INF-039 | A note with the target, the expected chunk count and the cost estimate is written to `.dev/issues/1793/live-run-plan.md` before the run. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:233` | matched Task 16 |
| INF-040 | The result, the saved `REVIEW.md` and `audit.log` paths, and the measured figures go into the pull request text. | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:235` | matched Task 16 |
| INF-041 | The new plan gives the sentence a finishing step and an acceptance check in a task that runs after the agent task | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:274` | matched Task 3 |
| INF-042 | The new plan requests each one, in the test file of section 5, from the task that edits the file concerned: | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:275` | no task matched by wording |
| INF-043 | The new plan restores it and says how it is met: the live-run note records the session's permission mode before the run, and the record says whether the new `allowed-tools` line was in force for the run | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:286` | matched Task 16 |
| INF-044 | In the new plan every pass condition of FR-1.44 is a completion condition | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:287` | matched Task 16 |
| INF-045 | The new plan makes the Wave 2 task write the brief: `target_summary`, `diff_path` (not for a snapshot), `file_list` and `chunk`, `manifest_path` and `name_search_path` (pull request only), `focus`, `content_source`, `checkout_is_reviewed`, `format_path`, `search_owner`, `search_name`, `search_branch`, `search_calls`, and the four codegraph state names, which stay on the one line that holds the spawn phrase | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:288` | matched Task 4 |
| INF-046 | The new plan puts the sentence into SKILL where the fixed commands are introduced and again in Wave 2 for the lead's own text searches (a searched name goes through a names file with `-f`, or through the Grep tool), each with a static check | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:289` | matched Task 4 |
| INF-047 | The new plan adds them to its record and its completion conditions: `audit.log` records the head commit, the base side and the merge base (FR-1.4); the report header and `## Audit` list hold real values and no placeholder (FR-1.25); one finding is followed from the report to its findings file and its numbered copy (FR-1.26); one agent run is shown to be grounded in numbered copies (FR-1.28) | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:290` | matched Task 16 |
| INF-048 | Two command rules reached no task body: the files the lead writes are written with the Write tool (section 2.4), and a path used in a command is put in single quotes (FR-1.20) | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:294` | matched Task 2 |
| INF-049 | The new plan reruns the engine test file after every edit of SKILL in that task | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:295` | matched Task 14 |
| INF-050 | FR-1.21 requires the pull request text to say that masking of secrets is done by the model and that the check catches known shapes only; the old pull request text task did not list it | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:296` | matched Task 17 |
| INF-051 | The small safety cases use a recognisable fake token | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:297` | matched Task 16 |
| INF-052 | The new plan adds `Bash(printf *)` to the line, under the rule of section 2.5 that an entry is adjusted when the static check shows a gap | `.dev/tasks/to-do/TASK-WF-designSpecR2-20261225-063158/source.md:298` | matched Task 2 |

POSTSCRIPT: 2 rows were dropped when the rows were first written (quote not on cited line, line 19; inside a parsed span, line 254) and never entered the table. Rows dropped by the evidence validator: none.

## Inferred-claim audit

- `citations_inferred: 1`: the one `[INFERRED]` line in the Coverage section. No finding rests on it.

## Recommendations

- **R-M1**: File: the plan, Task 6 (and the rule in Task 2). Change: Check only the programs started by the commands the skill itself runs. A shell built-in word is not a program. A command that the text bans or only mentions never adds an entry to the permission list; name `git add -N`, `gh pr review --approve`, `gh auth login` and the bare `gh pr review` as such mentions. Verifier: the next review of the regenerated plan. Linked finding: M1. Priority: High.
- **R-M2**: File: the plan, the task that writes the size stop. Change: State that the size stop lists the subfolders of the reviewed path with their sizes, what is listed for a single file or a folder with no subfolders, and add one acceptance line for it. Verifier: the next review of the regenerated plan. Linked finding: M2. Priority: High.
- **R-M3**: File: the plan, Tasks 3, 5 and the PROMPTS task. Change: Add the Cases behaviours with one check each: the text `No changes to review` for an empty diff; a finding on a deleted file cites a remaining line or is listed with the file name and no line number, and the line check must not drop it; a finding on a renamed file cites the new path. Verifier: the next review of the regenerated plan. Linked finding: M3. Priority: High.
- **R-M4**: File: the plan, Task 1. Change: Allow the test to run a shell for the one fixed copy block, and say what the test runs if Task 16 splits that block. Verifier: the next review of the regenerated plan. Linked finding: M4. Priority: High.
- **R-M5**: File: the plan, Tasks 3 and 4. Change: Tell the lead to read pull request content and to check cited lines from the numbered copies only, and add the rule that more copies are appended when a finding cites a file that has none. Verifier: the next review of the regenerated plan. Linked finding: M5. Priority: High.
- **R-M6**: File: the plan, Task 16. Change: Complete only on an answer that accepts or settles the open pass condition. Verifier: the next review of the regenerated plan. Linked finding: M6. Priority: Medium.
- **R-M7**: File: the plan, Task 16. Change: Record which agent definition served the live run. Verifier: the next review of the regenerated plan. Linked finding: M7. Priority: Medium.
- **R-M8**: File: the plan, the RUBRIC task. Change: Compare the rubric text with the requirement, not only stored counts. Verifier: the next review of the regenerated plan. Linked finding: M8. Priority: Medium.
- **R-M9**: File: the plan, Task 3 and the task that writes the records. Change: Add the partly listed sentences: audit.log commits and merge base, the snapshot path inside `.dev/`, the short REVIEW.md on a failed run, HEAD and first hashes saved at collection. Verifier: the next review of the regenerated plan. Linked finding: M9. Priority: Medium.
- **R-M10**: File: the plan, Task 2 or 3. Change: State the link rule for local diff mode and that a merged pull request hit is not a second place. Verifier: the next review of the regenerated plan. Linked finding: M10. Priority: Medium.

## How this review was run

- First pass by this session, blind calibration 0.66; the design's sparse labelling sent the review to two reviewers (rule 4 of the tier rubric).
- Reviewer 1 (persona analyzer): pinned and served `claude-sonnet-5-6`. Reviewer 2 (persona qa): pinned `claude-haiku-5-5`, served `gpt-6.1-sol` through the gateway, so the pin was not honoured for it.
- Merge by structured debate (`sc-adversarial-protocol`, compare mode): two rounds and a fault-finding round. Artifacts: `adversarial/adversarial/` in this folder; merged file `adversarial/merged-findings.md`. The merge step was done by a script (`adversarial/adversarial/build_docs.py`) instead of the merge agent, because it only copies fixed lines.
- Every citation above was re-read by the evidence validator before this report was published.
