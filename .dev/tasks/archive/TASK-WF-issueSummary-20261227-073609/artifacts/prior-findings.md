# Plan review 2: TASK-WF-issueSummary-20261227-072942

## In plain words
Background: review of the replacement plan for issue 1854.
What each answer does: No answer needed.
Risks: detected values could still reach outputs or posted comments.

Verdict: FAIL.

## Findings
- id: M1
  grade: Blocking (Safety)
  plan_lines: 64,105
  claim: exact-value replacement misses one line of a key, JSON-escaped and indented forms; local reviews
    read unmasked files
  fix: replace each line and escaped forms; tests
  sources:
  - reviewer-2:F1
- id: M2
  grade: Blocking (Safety)
  plan_lines: 64,95,96
  claim: nothing stops posting when the output check fails, still finds a value, or a source changed
  fix: post nothing and set partial unless the output check exits clean
  sources:
  - reviewer-2:F2
- id: M3
  grade: Blocking (Decision)
  plan_lines: 68,74
  claim: the failure rule contradicts its acceptance check and can save a detected value; after a scanner
    failure collect writes with per-line redaction only and can save an already detected value
  fix: keep hits; write a placeholder or withhold failed files; keep earlier hits; save no affected input
    if safe collection cannot finish; test detection then raise
  sources:
  - reviewer-2:F3
  - reviewer-1:F2
- id: M4
  grade: Blocking (Safety)
  plan_lines: '66'
  claim: the name search covers unchanged files the scan does not clearly read
  fix: scan every file present in search output before writing
  sources:
  - reviewer-2:F4
- id: M5
  grade: Blocking (Safety)
  plan_lines: 90-91,114
  claim: the lead's own repository text search on a pull request still prints unmasked lines
  fix: route through collect or limit to Grep over masked copies
  sources:
  - reviewer-2:F5
- id: M6
  grade: Blocking (Missing)
  plan_lines: '125'
  claim: the live snapshot check can run before landing, from project copies
  fix: move both runs into Task 4 criteria
  sources:
  - reviewer-2:F6
- id: M7
  grade: Blocking (Safety)
  plan_lines: 95,105
  claim: outputs are written first and cleaned afterwards; an interruption leaves a detected value on
    disk
  fix: mask before every output write; test interrupted writes
  sources:
  - reviewer-1:F1
- id: M8
  grade: Blocking (Safety)
  plan_lines: 64,68
  claim: rereading changed or deleted local sources cannot recover values detected earlier
  fix: keep originally detected values available without rereading mutable files; test replacement and
    deletion
  sources:
  - reviewer-1:F3
- id: M9
  grade: Medium
  plan_lines: '94'
  claim: removed-line hits have no posting rule
  fix: in_diff false, never inline
  sources:
  - reviewer-2:F7
- id: M10
  grade: Medium
  plan_lines: 62,90
  claim: name search size and .dev rules not carried into collect
  fix: name both rules
  sources:
  - reviewer-2:F8
- id: M11
  grade: Medium
  plan_lines: '94'
  claim: High by default does not fit the severity rules
  fix: High is a floor, Critical possible, skip lowering
  sources:
  - reviewer-2:F9
- id: M12
  grade: Note
  plan_lines: 68,88
  claim: two descriptions of the missing library case
  fix: line 68 applies only if the library disappears after check
  sources:
  - reviewer-2:F10

## Note from the run owner (design direction, not a finding)
M1, M2, M7, M8 and M5 share one cause: the model can see unmasked text and outputs are cleaned after writing. The smallest repair is to delete the after-the-fact output cleaning and instead give the model only masked copies in every mode (pull request, local diff, snapshot), with all its repository text searches going through the same collecting command, so no detected value ever enters the model's context. The reviewer agent file stays unchanged; its brief names the copies.
