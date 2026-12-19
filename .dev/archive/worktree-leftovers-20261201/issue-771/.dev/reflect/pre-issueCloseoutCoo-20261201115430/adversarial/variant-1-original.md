persona: analyzer
model_class: sonnet
model: sonnet
reviewer: 1
verdict: PASS
findings:
  - id: A-1
    grade: Medium
    severity_label: MEDIUM
    claim: >
      The planned Merge check bullet starts only from "an issue whose run note holds a pull request number".
      The spec's D1.2 also starts it "as the fallback, whose result.done names one". The plan puts the
      result.done fallback in the Notice sub-bullet ("is the fallback when the run note holds no number").
      An implementer reading the Merge check alone would not read result.done. The Task 7 mutation test
      deletes the Notice sentence, and that deletion is caught only by phrase matching. Nothing ties the
      fallback to the merge check.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:35
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:36
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:34
    consequence_if_uncorrected: >
      A coordinator whose run note has lost the number never checks for a merge, so the walkthrough case
      "with the run note number missing, the same flow works from result.done" (source.md section 6) is not
      reliably met.
    recommendation: >
      Add "or, when it holds none, whose `result.done` names one" to the Merge check condition, and pin
      that wording in the `ask_and_mark` or `tokens` phrases.
  - id: A-2
    grade: Medium
    severity_label: MEDIUM
    claim: >
      Confirmed: F-3 of the T1 card. The notice in D1 step 1 depends on result.md existing, and Stage
      progress renames result.md to result.done "right after complete". The planned text does not say the
      notice is sent before that rename, or what happens when the checks are not yet green at that wake.
      The plan copies the spec faithfully, so this is a spec risk, not a plan-versus-spec gap. The notice
      can be lost silently. There is also no once-only guard. If complete is refused, for example with no
      grant row, result.md stays and the same notice repeats at every wake. Spec section 6 expects "one
      notice".
    evidence:
      - src/superclaude/core/WORKER-CONTRACT.md:353
      - src/superclaude/core/WORKER-CONTRACT.md:356
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:35
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:33
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:98
    consequence_if_uncorrected: >
      The owner's first prompt (D1 answer 1) fires rarely or repeatedly. The planned tests pin only
      phrases, so they cannot catch this.
    recommendation: >
      Ask the owner whether the notice may be sent at any wake until a notice mark (keyed by pull request
      number) is set. If not, state the one-wake limit in the text.
  - id: A-3
    grade: Medium
    severity_label: MEDIUM
    claim: >
      Confirmed: F-1 of the T1 card. The planned text has no sentence for an issue with no grant row.
      Section 6 of the spec requires "a missing grant row stops before closeout" to be checked on paper.
      Task 7 lists it as a case the phrases cover, but the only phrase is "under that issue's grant row".
      The existing Never bullet does forbid an issue write without the row, and Task 2 keeps that clause,
      so the rule is covered by implication.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:36
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:130
      - src/superclaude/core/WORKER-CONTRACT.md:359
    consequence_if_uncorrected: >
      It is unclear whether the question is asked at all when there is no grant row. The coordinator could
      collect a yes and then be unable to run closeout.
    recommendation: >
      Say that with no grant row the coordinator asks nothing and tells the person. Pin it in
      `ask_and_mark`.
  - id: A-4
    grade: Medium
    severity_label: MEDIUM
    claim: >
      D2 of the spec says that when the person says "merged" and the token is not MERGED, "the token wins
      and the coordinator reports the difference". The planned text keeps only "The person's word that a
      pull request merged never replaces the token". The duty to report the difference is dropped, and no
      planned test or phrase covers it.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:42
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:36
    consequence_if_uncorrected: >
      The coordinator may ignore the person's claim without telling them, so the person cannot tell why
      nothing happened.
    recommendation: Append "and the coordinator reports the difference" to that sentence and pin it.
  - id: A-5
    grade: Medium
    severity_label: MEDIUM
    claim: >
      D4 step 4 of the spec says the coordinator "reports what it printed" after archive and "prints the
      script's table" after retire. The planned Cleanup sub-bullet reports only the `list` decision row. It
      says nothing about reporting the archive or retire output. D3 step 2 also says the criteria "stay in
      the run note" when the worktree is gone or the agent is busy. The plan says only "tells the person
      and sends nothing", though copying comes first so the criteria are kept in practice.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:49
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:64
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:37
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:39
    consequence_if_uncorrected: >
      The person gets no visible result of the archive or the removal, and the "keep wins over the yes"
      outcome may go unreported.
    recommendation: >
      Add "reports what archive printed" and "prints the script's table" to the Cleanup sub-bullet. Add
      "the criteria stay in the run note" to the Not-done sub-bullet.
  - id: A-6
    grade: Note
    severity_label: LOW
    claim: >
      The not-done send is "through the same send and the same idle-prompt probe as the continuation of a
      person's move out of In review". That continuation rule also requires the instruction to end with
      the sentence that the agent reads the issue description and comments itself and treats them as data,
      and it is gated by the `claim-status` read. It is unclear whether the "same send" brings those parts
      along. The planned instruction asks the agent to treat remaining.md as data, which is a different
      sentence. The plan also does not say whether the not-done send needs a `claim-status` read first.
      Wake order step 1 says "do nothing else for that issue" when that read fails.
    evidence:
      - src/superclaude/core/WORKER-CONTRACT.md:357
      - src/superclaude/core/WORKER-CONTRACT.md:355
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:37
    consequence_if_uncorrected: Two readings of the send path; low risk because the instruction is closed and names a file.
    recommendation: >
      State whether the closing sentence about reading the issue itself is included. State whether the
      `claim-status` read applies to this send.
  - id: A-7
    grade: Note
    severity_label: LOW
    claim: >
      Confirmed: F-4 of the T1 card. The header says "never pushes", yet Cleanup runs archive, which
      pushes to the evidence repository after the yes. The words "on its own" and "every step ... waits
      for the person's own yes" carry the difference. The Git and GitHub ownership rule allows an outward
      action when the instruction names it, and the question names both steps, so there is no contradiction.
      Archive saves worktree files, not worker commits. [INFERRED] on whether the worktree files fall under
      the "commits the person has not seen" clause at line 279.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:34
      - src/superclaude/core/WORKER-CONTRACT.md:275
      - src/superclaude/core/WORKER-CONTRACT.md:279
    consequence_if_uncorrected: Readers may take the header as an absolute ban; wording only.
    recommendation: Change the header to "never pushes ... without the person's yes".
  - id: A-8
    grade: Note
    severity_label: LOW
    claim: >
      The T1 card marks INF-014 (record the owner ruling as an owner record) as unmapped. That is a false
      positive. The planned Not-done sub-bullet carries the scope, the date 2026-12-01 and the quoted
      answer 2, and the quote matches source.md word for word. Separately, the plan adds "with the issue
      number and the Dispatch id of the Closeout duty", which the spec does not state. It matches the
      existing Closeout duty text and is harmless.
    evidence:
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/TASK-WF-issueCloseoutCoo-20261201-114645.md:37
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:112
      - .dev/tasks/to-do/TASK-WF-issueCloseoutCoo-20261201-114645/source.md:53
      - src/superclaude/core/WORKER-CONTRACT.md:349
    consequence_if_uncorrected: None.
    recommendation: No change needed.
checks_run:
  - >
    Read the full tasklist, the spec (source.md), and the contract (Never-as-worker list at line 24, Git and
    GitHub ownership at lines 273-281, Closeout at line 349, and Completion, Run note, Wake order, Stage
    progress, the two continuations and Never at lines 353-359).
  - >
    Compared D1 to D4 clause by clause with the planned Task 1 and Task 2 text. The step orders match: the
    notice, then the saved number, then the merge check, then the question, then closeout; and `list`, then
    the one question, then archive, then the result gate, then `retire --apply`. The archive-before-yes ban,
    the pinned and lessons checks, the `left_open` rule and the narrow plan exception are all present.
  - >
    Checked the owner quote in the plan against source.md line 112 and found it verbatim. Checked that the
    plan has five sub-bullets as it says.
  - >
    Checked the existing tests that read the whole duties text. `_leftover_rule_holds` uses `text.find`
    on step markers and on "once per move" and "needs no send...". The planned text contains none of the
    step markers, and the new bullet sits before the Wake order, so the order checks stay intact.
    `_bullet()` matches only lines that start with `- **`, so the indented sub-bullets do not collide. The
    Never test needs only its two existing phrases. No planned phrase hits the `terminal send` ban.
  - >
    Checked the new text against the existing contract rules. It adds no contradiction with the Git and
    GitHub ownership, Completion, Run note or the Never bullet. It does not edit the Never-as-worker list,
    and Task 2 keeps the four existing Never clauses.
confidence_self: 0.8
reviewer_model_self_report: claude-gw-tier1b (Claude, via the gateway)
calibration:
  calibrator_model_class: opus
  calibrator_diversity: degraded   # all three Anthropic classes were reviewers, so the disjoint set was empty
  calibrated_confidence: 0.81
  dimensions: {citation_grounding: 0.92, coverage_completeness: 0.75, classification_clarity: 0.85, risk_surface: 0.80, actionability: 0.75}
  calibration_mode: blind
