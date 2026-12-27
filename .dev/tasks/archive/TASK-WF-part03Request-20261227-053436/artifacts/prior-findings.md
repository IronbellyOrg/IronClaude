```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.78
coverage_degraded: parsed-sparse
```

# Plan review before execution: issue 1671, part 03 (the two-step review as pure functions)

## In plain words

Background: this reviews the plan `TASK-WF-part03Request-20261227-051122`, which builds the logic of the two-step "find, then disprove" review with no model call. Two reviewers read it against its request, were scored blind, debated twice and were probed for shared blind spots.
What each answer does: No answer needed. The plan generator repairs the plan and has it reviewed again.
Risks: the second reviewer and advocate were asked as the small model and served by another, so the two are not proven independent; the plan author runs on the same model class as reviewer 1; nobody ran code.

**Verdict: FAIL.** 10 blocking findings, 8 medium, 2 notes.

## Findings

### M1 (Blocking)
D2 keeps the safety tag when the line holds exactly one readable safety=, but Task 2 requires no tag when the only safety=n is inside fix text. No tag position is defined, so a security finding can reach the disprove step.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:35-35`. Source: v1 F1; Task 2 at line 83.

### M2 (Blocking)
A later line that today's checks do not catch, such as one starting with a criterion id, becomes a continuation of the finding before (D4). Its identity and place are lost and nothing asks again, against 'asked again rather than read shorter'. Lines with four readable answers or a finding number that gives no record are already refused. Repair: also refuse a continuation that starts with a criterion id followed by a finding id.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:37-37`. Source: v1 F3, v2 F1; limit stated at line 53.

### M3 (Blocking)
The purity allow-list of Task 6 omits ftd.hunks, which the disprove module must import, so the plan's own test fails on a correct build.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:147-147`. Source: v1 F2, v2 F3.

### M4 (Blocking)
D6 does not say whether '_' starts a new word, so skip_authentication or no_escape may not be protected; no test covers it. Contested grade: one advocate holds Medium.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:39-39`. Source: v1 F4.

### M5 (Blocking)
SPEC.md:369 requires that one answer or a safety tag in a disprove prompt stops the call; Task 4 stops only on all four answers or a safety= value, with no single-answer test.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:117-117`. Source: v1 F5.

### M6 (Blocking)
Task 1 checks the merge with git diff origin/integration...HEAD, which compares the common ancestor with HEAD, so it can pass while the branch lacks merged changes; no fetch is asked.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:62-62`. Source: v1 F6.

### M7 (Blocking)
No decision says that continuation lines join the claim text sent to disprove; the plan only requires them in the raw line used for protection, so a wrapped finding may reach the second model cut short.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:112-112`. Source: round 2, both advocates.

### M8 (Blocking)
The quote rule D9 is wrong both ways: it rejects a meaningful symbol-only quote such as ==, and accepts any single letter or digit found in the code or criteria. State which quotes count, with tests.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:42-42`. Source: v2 F2, probe INV-005, v1 F9.

### M9 (Blocking)
No planned test rejects a disproof quoted only from a deleted line, a block header or a block that was not sent, so a check over the whole diff passes and a removed safety check could disprove a finding.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:130-132`. Source: probe INV-001.

### M10 (Blocking)
The guard that keeps protected findings out of the disprove prompt trusts a stored list of signals that no task says who attaches; an empty list passes, and the score functions state no rule for a finding without one.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:116-116`. Source: probe INV-002.

### M11 (Medium)
D9 limits quotes to the blocks sent, but the quote check takes 'findings' without saying it means only the findings sent, and no test checks it.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:127-127`. Source: probe INV-003.

### M12 (Medium)
A finding line with no closing colon gives an empty claim that nothing refuses, protects or flags.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:112-112`. Source: probe INV-004.

### M13 (Medium)
No test pins the wording of the disprove prompt: claims and code are data, the answer forms, what each needs.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:115-121`. Source: probe INV-006.

### M14 (Medium)
No test loads the shipped word list file, so it can lack a required kind; blank lines in it have no stated rule.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:98-99`. Source: probe INV-007.

### M15 (Medium)
No rule says whether arm B's second score keeps 'cannot verify' when only a disproved finding cites a forbidden folder.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:135-136`. Source: probe INV-008.

### M16 (Medium)
No task says how the criteria text is taken from the task file.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:112-112`. Source: v1 F7.

### M17 (Medium)
The disprove reader has no stated rule for blank, fence, prose or wrapped lines.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:43-43`. Source: v1 F10.

### M18 (Medium)
The reader limits to be written down do not say that the word list and the word scan work on English text only.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:53-53`. Source: debate, shared assumption.

### M19 (Note)
D5 says protection never reads a file path, but a bare path inside a claim is still scanned.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:38-38`. Source: v1 F8.

### M20 (Note)
The find prompt test only requires the text safety=, not that the prompt says what the tag means.
Place: `.dev/tasks/to-do/TASK-WF-part03Request-20261227-051122/TASK-WF-part03Request-20261227-051122.md:68-68`. Source: probe INV-009.

