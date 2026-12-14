reviewer: 2
persona: refactorer
model_class: opus
verdict: FAIL
checked: >
  Read all of source.md, the tasklist, the Tier 1 coverage matrix and the Tier 1 card. In gap-coverage-761.md re-read the
  header (lines 1-21); register rows S-01 to S-11 and S-268 to S-281; the gap 14 entry (lines 1608-1637); the end section
  from 2615 to 3567 (P2/P4/P5, change log, one-to-one check, `### Not fully re-read` at 3546, bullets at 3565 and 3566);
  grepped section markers, gap headings (1509, 1608, 1791, 1881) and register row ids. In the archived package read
  open-findings-t6, t7, t10 and t11, change-feed.md lines 772-776 and 1230-1234, mk_review.py lines 1-30, the first lines
  of final-gate.sh, credit-lint.sh and readtime-cover.sh; grepped every *.py and *.sh for the stale paths. Read the
  sc-workflow quality-gates.md and SKILL.md lines 60-99. Facts that hold: the plan's facts about headings, bullets, rows
  S-268 and S-270 to S-281, feed lines 773/776/1231-1233 and the script line numbers are correct; schema rules pass; the
  plan keeps the owner's confirmation with the owner. Defects: three acceptance checks can fail even when the work is done
  right (F1, F2, F3), and the frozen-line filter is never defined (F4).
findings:
  - id: F1
    where: TASK-WF-issueSummary-20261211-025241.md:107
    class: blocking
    blocking_basis: decision
    claim: >
      Broken plan check. Task 6 requires each newly registered number to score "count 1" on "the same whole-word search
      that the bullet describes". That search counts every line of the register section that contains the number, including
      other rows' notes and cross-repository forms such as Coder#554. So a correctly registered number scores 2 or more.
      Affected action: Task 6's acceptance check for every `read` number that other register rows already mention.
    evidence: >
      gap-coverage-761.md:3565 describes the search as "grep -c -E '(^|[^0-9])#<n>([^0-9]|$)' over the 286 lines of the
      register section", says "the count is a lower bound, because a row for Coder#554 also counts for the number 554 of any
      other repository", and reports "#1031 has the row S-268 (the same scan counts 2 lines for `#1031`)". #721 is among the
      146 numbers with no row, yet it already appears inside the register section at lines 87, 114 and 115. The register
      spans lines 23-323.
    consequence: >
      The check has to test the number column only (column 4 of the `| S-` rows, together with the repo column), not whole
      lines. Otherwise a correct Task 6 fails for #721 and for any number that other rows' notes cite.
    confidence: 0.8
  - id: F2
    where: TASK-WF-issueSummary-20261211-025241.md:134
    class: blocking
    blocking_basis: decision
    claim: >
      Tasks contradict each other. Task 3 re-reads the Task 11 correction: 15 rebuilt lines of the change-log block, plus
      L433 and the scan sentence. Task 4 then applies every `wording fix` from that re-read to the document. But Task 8's
      whole-work check allows hunks only in gap wording lines, the register, the `### Not fully re-read` section and the
      follow-up block. The change-log block is none of these, so a correct Task 4 fix there fails Task 8.
    evidence: >
      Tasklist line 62: "the 15 rebuilt lines of the change-log block ... and the line L433 with the scan sentence". Line
      78: "Apply ... every item marked `wording fix`". Line 134: "hunks only in: the gap wording lines listed in the follow-up
      block, the `register` section, the `### Not fully re-read` section and the follow-up block". open-findings-t11.md:6:
      "Where: the change-log block of the `end` section: 15 rebuilt lines ... and line L433 plus the scan sentence". In the
      document, the change-log lines (for example 3530-3537) and the scan text (3540) sit under `### Change log`, before
      `### Not fully re-read` at 3546.
    consequence: >
      Either Task 8's allowed-hunk list must include the change-log lines that Task 4 lists in the follow-up block, or Task 4
      must send change-log fixes to owner-hold.md. As written, the Task 8 check or the Task 4 fix has to give way.
    confidence: 0.75
  - id: F3
    where: TASK-WF-issueSummary-20261211-025241.md:109
    class: blocking
    blocking_basis: decision
    claim: >
      Task 6 depends on Task 4, but its check says `git diff -U0` shows changes "only in the register section, the Not fully
      re-read section and the new change-log block". It names no baseline. Compared with HEAD or the index, as `git diff`
      does by default, the diff also contains Task 4's gap-entry wording fixes, so the check fails whenever Task 4 applied
      any fix outside those areas. Task 8 (line 134) lists "the gap wording lines" as allowed; Task 6 does not.
    evidence: >
      Tasklist line 102: "Depends on: Task 4, Task 5". Line 109: "`git diff -U0` shows changes only in the `register`
      section, the `### Not fully re-read` section and the new change-log block". Line 78: Task 4 applies wording fixes to
      the document, for example to the gap 8 cover-items row that Task 3 targets (line 62).
    consequence: >
      Task 6's check must either compare against the state after Task 4 or allow the gap wording lines that the follow-up
      block lists. Otherwise it fails for correct work.
    confidence: 0.6
  - id: F4
    where: TASK-WF-issueSummary-20261211-025241.md:51
    class: blocking
    blocking_basis: decision
    claim: >
      The plan never says which lines are "verdict, state, owner and slot lines", but in gap entries the coverage verdict
      sits inside long prose lines: the `**coverage**:` paragraph, the claim-table rows and the `decided cover:` lines, which
      carry "evidence verdict". Task 10's gap-14 edits were exactly to "coverage (decided cover display)" and "coverage
      (search block)". So whether a fix there is a `wording fix` (applied) or `held for owner` is undecided, and Task 8's
      "filtered to those lines, count 0" check could pass with a narrow filter while a verdict-bearing line was reworded in
      the same pull request. Affected action: how Tasks 2 and 4 route the findings, and Task 8's frozen-line check.
    evidence: >
      gap-coverage-761.md:1623 "**coverage**: `not at all`. Roll-up ... No sub-claim has an owner issue..." (verdict and
      prose on one line). Lines 1627-1628 hold claim-table rows with the state and coverage columns. Line 1630 "decided
      cover: #816 ... evidence verdict `not at all` for gap 14". change-feed.md:773 "1573 (coverage (decided cover display)
      ...); 1577 (coverage (search block)". Tasklist line 134: "checked with `git diff -U0 HEAD -- <document>` filtered to
      those lines, count 0".
    consequence: >
      The plan must define the frozen-line set at line level. For example: every line that starts `**coverage**:`,
      `**state**:` or `**owner decision**:`, every claim-table row, and every `decided cover:` line of the 18 entries. Then
      Task 2's copy and Task 8's filter test the same lines.
    confidence: 0.6
  - id: F5
    where: TASK-WF-issueSummary-20261211-025241.md:117
    class: medium
    blocking_basis: null
    claim: >
      Task 7 appends a section to ./artifacts/owner-hold.md, which Task 4 creates with "Write", but Task 7 has no "Depends
      on: Task 4". Only the phase order keeps them in sequence. If Task 7 runs first, Task 4's Write replaces Task 7's held
      items. Separately, Task 4 makes `Owner confirmation:` the last field, and Task 7's append means it is no longer last.
    evidence: >
      Tasklist line 78: "Write `./artifacts/owner-hold.md` with ... a last field `Owner confirmation:` left empty". Line
      117: "record it as a held item in `./artifacts/owner-hold.md` (append a section, do not alter the earlier ones)". There
      is no Depends on line between lines 115 and 117.
    consequence: >
      Add "Depends on: Task 4" to Task 7. Either drop "last field" or have Task 8 move the field to the end.
    confidence: 0.7
  - id: F6
    where: TASK-WF-issueSummary-20261211-025241.md:33
    class: medium
    blocking_basis: null
    claim: >
      In mk_review.py, line 1 opens a docstring that runs to line 9. The plan says to insert the block "after the first
      line", which puts `#` lines inside the string literal, so they are not comments. The ast.parse check and a "lines start
      with #" reading of git diff both still pass.
    evidence: >
      census-tools/mk_review.py:1 is `"""Make the review inputs and the closed-template prompt ...` and line 9 is `"""`.
      Tasklist line 33: "add a comment block after the first line (the shebang, or the first line when there is none)".
      Line 39 gives only the ast.parse check.
    consequence: >
      For mk_review.py, place the block before line 1 or after the docstring.
    confidence: 0.85
  - id: F7
    where: TASK-WF-issueSummary-20261211-025241.md:33
    class: medium
    blocking_basis: null
    claim: >
      The same comment text goes into all four files and says the package path names the old to-do location. final-gate.sh
      gets its package folder from its own location, so the block would put a false statement in that file. A second stale
      default, in section-hashes.sh, is not in the list.
    evidence: >
      census-tools/final-gate.sh:10-11 `HERE=$(cd "$(dirname "$0")" && pwd)` and `PKG=$(cd "$HERE/../.." && pwd)`; only
      line 13 is stale (the draft path). artifacts/section-hashes.sh:4 is
      `f="${1:-.dev/issues/761/gap-coverage-761.draft.md}"`.
    consequence: >
      Word the final-gate.sh block per file (draft dependency only), and decide on purpose whether section-hashes.sh gets a
      block too.
    confidence: 0.8
  - id: F8
    where: TASK-WF-issueSummary-20261211-025241.md:130
    class: medium
    blocking_basis: null
    claim: >
      Tasks 7 and 8 read the post-pin paths and the pull request hunks. But Task 8's whole-work check forbids hunks in the
      header, the search-scope section and the change-log prose, and those places still say nothing was read at the newer tip
      and that U-49 (pull request code not read) is open. The document would then contradict its own updated bullet.
    evidence: >
      gap-coverage-761.md:11 (header second-pin line): "nothing was re-read at those commits". Line 2683: "The 100 commits
      after pin 2 ... nothing was re-read at them". Line 3559: "U-01 to U-52, every item still open ... U-49 the code and
      text of the pull requests merged after pin 2". Tasklist line 134 allows hunks only in the gap wording lines, register,
      Not fully re-read and follow-up block.
    consequence: >
      Either allow date-marked updates to those lines (header line 11 is not the frozen status line 5), or have Task 8 state
      in the follow-up block that they now hold only as of 2026-12-02.
    confidence: 0.6
  - id: F9
    where: TASK-WF-issueSummary-20261211-025241.md:91
    class: medium
    blocking_basis: null
    claim: >
      Task 5 leaves part of the discovery to the executor and is large. It covers 146 or more numbers in up to four
      repositories each, plus full body and comment reads for every `read` number. It never says which repository a bare
      `#<n>` means; the parse rule counts "Coder #432", with a space, as a bare #432. Task 7 is also bulky: 40 path histories
      (up to 10 commits each) and 7 pull requests of 54 to 69 files. The Tier 1 card already marks Task 7's size as an open
      risk.
    evidence: >
      gap-coverage-761.md:2616 "... #806 (closed; the closing comments read) and Coder #432". Line 3566 lists
      tests/skills/test_issue_protocol.py with 10 commits and WORKER-CONTRACT.md with 7. Rows S-275 and S-280 give 54 and 69
      changed files. reflection-card-t1.md:13 "reading 40 paths and 7 pull requests in Task 7 may be larger than one task can
      hold".
    consequence: >
      State that a bare `#<n>` means IronClaude unless a repository name precedes it, and consider splitting Task 7 into
      paths and pull requests/closures.
    confidence: 0.6
  - id: F10
    where: TASK-WF-issueSummary-20261211-025241.md:20
    class: note
    blocking_basis: null
    claim: >
      The Constraints say "never made in the same edit", while the source says "in the same pull request". The plan holds
      every frozen change out of the document anyway, so the outcome is the same, but the rule is stated more weakly than the
      source.
    evidence: >
      source.md:25 "Frozen lines ... must not change in the same pull request as a wording fix." Tasklist line 20: "A wording
      fix is never made in the same edit as a change to one of them."
    consequence: Wording only; align it with "same pull request".
    confidence: 0.7
  - id: F11
    where: TASK-WF-issueSummary-20261211-025241.md:104
    class: note
    blocking_basis: null
    claim: >
      Task 6's step "update only a statement of the current total of register rows if the header or the summary table
      states one" does nothing: neither states a total. If an executor did act on it, the change would break Task 6's own
      diff-scope check.
    evidence: >
      Grep for "<n> rows" and S-281 in the document found only line 2618 ("268 register rows", a dated scan inside
      search-scope) and no total in the header (lines 3-21) or the summary.
    consequence: Drop the clause.
    confidence: 0.7
