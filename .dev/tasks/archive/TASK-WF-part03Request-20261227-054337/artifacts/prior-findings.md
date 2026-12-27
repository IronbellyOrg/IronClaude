review: 4 of 4

# Re-review of the part 03 plan (the two-step "find, then disprove" review), issue 1671

## In plain words
The one earlier blocking problem is fixed. The plan now catches the reviewer's four yes/no answers when they are written compactly (`chk=ynnn`) or in quotes (`chk="y,n,n,n"`), and it tests both. A few odder spellings of the compact form still get through. I record that as a non-blocking finding.

**Verdict: PASS.**

## Changed lines

### BEFORE (baseline)
```
slug: TASK-WF-part03Request-20261227-053436
- D4: a find reply has one rule for every other line. Blank lines and code-fence lines are skipped. A finding line starts a finding. A line after a finding line that is no finding line is that finding's continuation, added to `raw` and to the claim `text` (M7). Any other line before the first finding line makes the reply unparseable. A continuation that holds `chk=` followed by four readable answers, a continuation that starts with a criterion id followed by a finding id (M2), a repeated finding id, a line with a finding id that yields no record at the start of a finding, an empty reply, and `NO FINDINGS` with any finding are unparseable.
- D8: a finding whose raw line holds a readable answer outside its own `chk=` value (M5), or a `safety=` value outside its own tag, is protected. A readable answer (M5) is `amiss`, `false`, `harm` or `constraint` followed by `=` or `:` and `y`, `n`, `yes` or `no`, or `chk=` followed by one of those four values as a whole word. So the disprove prompt check never has to refuse an honest unprotected finding.
- A raw line holding one answer outside its own `chk=` value (M5), or a second `safety=`, is protected.
- It raises when the findings section would hold one readable answer (M5) or a `safety=` value. A test passes a finding whose `raw` matches no signal (M10) but whose text holds `chk=y,n,n,n`, one whose text holds `harm=y` (M5), and one whose fix holds `safety=y`, and sees the stop. A claim that quotes `chk=None` is accepted.
```

### AFTER (candidate)
```
slug: TASK-WF-part03Request-20261227-054013
- D4: a find reply has one rule for every other line. Blank lines and code-fence lines are skipped. A finding line starts a finding. A line after a finding line that is no finding line is that finding's continuation, added to `raw` and to the claim `text` (M7). Any other line before the first finding line makes the reply unparseable. A continuation with a `chk=` that `reply._answered` accepts (four readable answers, F1), a continuation that starts with a criterion id followed by a finding id (M2), a repeated finding id, a line with a finding id that yields no record at the start of a finding, an empty reply, and `NO FINDINGS` with any finding are unparseable.
- D8: a finding whose raw line holds a readable answer outside its own `chk=` value (M5), or a `safety=` value outside its own tag, is protected. A readable answer (M5) is `amiss`, `false`, `harm` or `constraint` followed by `=` or `:` and `y`, `n`, `yes` or `no`; `chk=` followed by one of those four values as a whole word; or four answers after `chk=` in any form `reply._answered` accepts, such as `chk=ynnn` or `chk="y,n,n,n"` (F1). For the first two, letter case does not matter, and white space and quote, bold and code marks around the sign and the value are ignored (F1). So the disprove prompt check never has to refuse an honest unprotected finding.
- A raw line holding one answer outside its own `chk=` value (M5), also in the compact form `chk=ynnn` or the quoted form `chk="y,n,n,n"` (F1), or a second `safety=`, is protected.
- It raises when the findings section would hold one readable answer (M5) or a `safety=` value. A test passes a finding whose `raw` matches no signal (M10) but whose text holds `chk=y,n,n,n`, one whose text holds `harm=y` (M5), one whose text holds `chk=ynnn` (compact, F1), one whose text holds `chk="y,n,n,n"` (quoted, F1), and one whose fix holds `safety=y`, and sees the stop. A claim that quotes `chk=None` is accepted.
```

## The earlier blocking finding

**F1 (compact and quoted forms of the four answers were neither protected nor stopped): resolved.**
- **The defect:** the definition of "a readable answer" required `y` or `n` as a whole word, so `chk=ynnn` and `chk="y,n,n,n"` slipped into the second model's prompt.
- **The change:** it now also counts anything the existing four-answer check, `reply._answered`, accepts.
- **Checked against the code:**
  - That check finds `chk=`, removes white space, quote, bold and code marks from what follows, then matches the pattern `_CHK` (`ftd/reply.py:33-35` and `:152-154`).
  - Both `chk=ynnn` and `chk="y,n,n,n"` match.
  - `chk=None` does not match, so the "accepted" test still holds.
- **Tests:** both forms are now required in the protection step (Task 3) and in the prompt-building step (Task 4).

## New finding

**G1. Medium, origin=changed: three odd spellings of the compact form still pass.**
- **What slips through:** `chk = ynnn`, `CHK=ynnn` and `chk: ynnn` in a finding's claim or fix.
- **Why:**
  - `reply._answered` only finds a lower-case `chk` directly followed by `=`, apart from bold or code marks.
  - The plan's tolerance for letter case and spaces applies only to "the first two" forms. Those need a single `y` or `n` as a whole word.
- **Outcome:** such a finding is not protected and the second prompt is built with all four answers in it, against the spec's requirement that the answers are never sent (FR-31, `SPEC.md:157`).
- **Why it does not block:**
  - The reply reader does not read these spellings as answers either.
  - To leak, a model would have to write its answers a second time in one of these unusual forms.
  - The earlier "four readable answers" wording did not clearly cover them.
- **Fix:** let the four-answer form also ignore letter case and white space, and accept `:` as well as `=`.

## Other checks
- **The continuation-line rule (D4):** naming `reply._answered` states what "four readable answers" already meant, and the existing test for it still applies.
- **Honest findings:** the claim and fix are parts of the raw line that protection scans, so the wider definition gives no new reason for the prompt check to refuse an unprotected finding.
- **Earlier note F2:** the "no network" constraint still reads as if it forbids the `git fetch` in Task 1. It remains a note.

## Coverage
I read the supplied diff, the prior report, the whole revised plan, `ftd/reply.py`, and the spec lines on the four answers. I ran no code, did not run the diff myself and did not check the three file hashes, so the pattern results above come from reading the code.

verdict: PASS
scoped PASS: changed lines + prior blockers; 1 critical or major finding(s) deferred, demoted or withdrawn

## Findings block
```findings-v1
{"id":"G1","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"For the first two, letter case does not matter, and white space and quote, bold and code marks","refs":["ftd/reply.py:23","ftd/reply.py:152-154","SPEC.md:157"],"claim":"Spaced, upper-case or colon spellings of the compact four answers, such as chk = ynnn, are neither protected nor stopped, so they can reach the disprove prompt."}
{"prior":"F1","status":"resolved"}
```
