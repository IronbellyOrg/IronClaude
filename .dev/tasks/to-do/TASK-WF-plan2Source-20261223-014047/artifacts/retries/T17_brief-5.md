pick: refactor of advice-4-b.md; runner-up: none; reason: escalation 3
## Task 17: Build claim verification

Acceptance criteria:
- T17.AC1: Removing one claim row among forty makes `claims` fail coverage; a contradicted claim returns the card to the judge and a third repair is refused with the card BLOCKED.
- T17.AC2: The verifier brief names no tool beyond `Read`, `Grep` and `Glob`, and a test shows it receives snapshots and claim rows only.
- T17.AC3: A verifier brief that runs in a context that collected, classified or advocated is rejected by a test on the run record.

Steps:
1. Restore these five files with `git show 3d24c89758792d9d6d28daf0f840ad1238294c85:<path>`. Keep the kind `number`, the duplicate key with the sentence, the coverage, repair, BLOCKED and context code, and the verifier bullet, which the last review found sound (review-4.md:6, review-4.md:14).
   - `.dev/issues/917/spec/decide-spec.md`
   - `src/superclaude/cli/review/decide/pipeline/claims.py`
   - `src/superclaude/skills/sc-decide-protocol/refs/roles/verifier.md`
   - `src/superclaude/skills/sc-decide-protocol/refs/stages.md`
   - `tests/review/decide/test_claims.py`
2. In `claims.py`, build every pattern that holds digits from the one `NUMBER` form, so none can cut a written number apart: the issue pattern takes `NUMBER` after its word or `#`, the count pattern is `NUMBER of NUMBER`, `NUMBER out of NUMBER` or `NUMBER%`, and the code pattern accepts a dotted number after `Q`. Add `/` to the characters that join a number, so a date written `12/23/2026` stays whole.
3. In `test_claims.py`, add a test that does not depend on listed answers: for sentences holding percentages of 1,000 or more, decimals before "of" and "%", a dotted question code, an issue number with a comma, and a slash date, every full match of `claims.NUMBER` in the sentence is contained whole in the text of some row, and every row text of the kinds line, issue, count, code and number occurs in the sentence exactly, with no digit directly before or after it there.
4. Run the new test against the restored code first and see it fail, then apply step 2. Then run `make sync-dev`, `make verify-sync` and the two commands recorded in extras-4.log:1 and extras-4.log:3.
lessons from A4:
- A pattern with its own digit form cut numbers that the general number form keeps whole (review-4.md:15).

differs-by: every digit-holding pattern is built from the one NUMBER form and a test checks that no written number is cut, where brief 4 left the count, issue and code patterns with digit forms of their own.
