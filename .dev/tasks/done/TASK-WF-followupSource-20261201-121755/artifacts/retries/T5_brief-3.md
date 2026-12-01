pick: advice-3-b.md; runner-up: none; reason: only passing answer
## Task 5: Wire the audit into the closeout skill steps, result block and references

Acceptance criteria:
T5.AC1: The skill text, `refs/settle.md`, `refs/result.md` and `templates/result.md` name the audit step, the `AUDIT` line shapes and the `audit` result field with the same tokens as `settle.sh audit`; a test greps those four files for each token of the closed sets.
T5.AC2: `test_result_template_holds_every_field_and_parses` passes with the `audit` key in the template and the `closeout.audit` mention in `refs/result.md`; the count test of the `why` token table (near line 3217 of the test file) still passes unchanged.
T5.AC3: A `flagged` run keeps the `ISSUE` line byte-identical to an unflagged run (golden test), and the result template holds the four `audit` values with their reasons.
T5.AC4: `grep -rn 'src/superclaude' src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md` finds no new hit compared with the committed tree.
T5.AC5: `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q` passes, and `make sync-dev` followed by `make verify-sync` passes.

Steps:
1. Start from the reverted tree. Do not touch `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. You may reuse attempt 2's content where it was correct: the command sentence (attempt-2.diff:10), the file-table row (attempt-2.diff:23), the error-table row (attempt-2.diff:46), the return-contract sentence (attempt-2.diff:38), the `closeout.audit` row and paragraph (attempt-2.diff:58, 66), the direct-call line (attempt-2.diff:95) and the test key-set changes (attempt-2.diff:148, 156-165).
2. `refs/settle.md`: add one paragraph after the section 2 line-shape table. Do not add rows to the section 3 table. It must contain:
   - the shape `AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none`, with statuses `clear` and `flagged` (a `flagged` line ends `remaining=<k>`), and `AUDIT escalated ... why=<token>`;
   - that `n=` and `links=` are left out when not yet known: `no_issue_named`, `several_issues` and an explicit `not_an_issue` have no `n=`, `merge_differs` has no `links=` (settle.sh:223-224, 267-268, 868-869);
   - the `how` tokens `not_closing`, `done`, `remaining`, each in backticks;
   - the 7 `why` tokens `issue_lookup_failed`, `no_verdict`, `unclear`, `merge_differs`, `no_issue_named`, `several_issues`, `not_an_issue`, each in backticks;
   - exit 0 for `clear` and `flagged`, exit 1 for `escalated`;
   - the words "writes nothing" and "never changes the `ISSUE` line";
   - one sentence naming `settle.sh audit`, the `audit` result field (`closeout.audit`) and `not_run`.
   Add a subsection "The audit sentence" holding one sentence. It names issue `#<N>` and `<k>`, and contains the words "nobody reopened or edited the issue" with no `gh` verb. For example: "This pull request names issue #<N> with a closing word, but the done-check lists <k> criteria that are not delivered; nobody reopened or edited the issue in this run, and the orchestrator takes the rest from here; by hand, run `/sc:issue --plan <N>` and start a worker on what remains."
3. `SKILL.md`, step (d) of wave 2 (attempt-2.diff:32 as the base): add the line shape `AUDIT <status> n=<N> links=`, every `how` token, every `why` token written as `why=<token>` (all 7 are in the known set), the statuses `clear`, `flagged`, `escalated`, `not_run`, the `audit` field, and the phrases "writes nothing" and "never changes the `ISSUE` line". Also state that `Fixes`, `Closes` and `Refs` decide no item status. In wave 3, a `flagged` audit always fills the hand-back with the audit sentence, including when the issue line is `left_open`. Do not touch the Will Do or Will Not Do bullets.
4. `refs/result.md`: keep attempt 2's row and paragraph (attempt-2.diff:58, 66). Add the line shape, the 3 `how` tokens, the 7 `why` tokens and the three status words. Rewrite the flagged hand-back rule (attempt-2.diff:86) as: for any `flagged` audit, `issue.handback: remaining`, `issue.remaining` from the verdict file, and `issue.handback_text` = the audit sentence with `<N>` and `<k>` filled in. This applies also when the issue line is `left_open`. `issue.status`, `issue.detail` and `issue.note` keep the values of the `ISSUE` line.
5. `templates/result.md`: replace the audit line with `audit: not_run | clear how=<not_closing or done> | flagged remaining=<k> | escalated why=<issue_lookup_failed, no_verdict, unclear, merge_differs, no_issue_named, several_issues or not_an_issue>`. After the line-1 stub comment, outside the yaml fence, add a second HTML comment: "audit: the AUDIT line of settle.sh audit (step (d)), shape AUDIT <status> n=<N> links=<closing, refs or none> how=<token> note=none, short form as refs/result.md says; flagged means how=remaining; the audit field is not an item." Leave line 1 unchanged.
6. `tests/skills/test_closeout_protocol.py`:
   - Add `test_the_audit_tokens_and_field_are_written_in_the_skill_files`. For each of `SKILL_MD`, `REFS_DIR/"settle.md"`, `REFS_DIR/"result.md"` and `TEMPLATES_DIR/"result.md"`, and for each token in `(*AUDIT_HOW_TOKENS, *AUDIT_WHY_TOKENS, "clear", "flagged", "escalated", "not_run", "settle.sh audit", "AUDIT <status> n=<N> links=")`, assert `token in text`, with the message `(path.name, token)`. Also assert `"`audit`" in text or "audit:" in text`.
   - In the same test, assert `set(AUDIT_WHY_TOKENS) == set(re.findall(r"why=([a-z_]+)", body))`, where `body` joins the function bodies of `cmd_audit`, `find_issue`, `read_issue` and `load_pr`, cut out of `SETTLE` text with `re.search(r"^NAME\(\) \{\n.*?^\}", text, re.M | re.S)`. Assert `set(AUDIT_HOW_TOKENS) == set(re.findall(r"how=([a-z_]+)", cmd_audit_body))`.
   - Keep the audit-sentence checks: it appears exactly once in settle.md, and result.md points to it.
   - Add `test_a_flagged_audit_leaves_the_issue_line_as_an_unflagged_run_does`, parametrized over `state` CLOSED and OPEN. In setup A run `make_world`, `run_issue`, `audit_with_verdict(not_done, TWO_REMAINING)`, `run_issue`. In setup B do the same with `verdict_text()` (done). Assert the A audit line starts `AUDIT flagged ` and the B audit line starts `AUDIT clear `, all four `ISSUE` lines are equal, and `writes(scratch) == []` after each audit.
   - Extend the audit-line assertion of the template test so every `how` and `why` token appears on the `audit:` line.
7. `src/superclaude/commands/closeout.md`: change only the Outputs sentence (attempt-2.diff:10). Its Will and Will Not bullets stay byte-equal to the skill's.
8. Run these checks:
   - `bash -n src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh && git diff --quiet -- src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`
   - `uv run pytest tests/skills/test_closeout_protocol.py tests/commands/test_closeout_command.py tests/skills/test_worker_contract.py -q`
   - `grep -rn 'src/superclaude' src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md | wc -l` must equal `git grep -n 'src/superclaude' HEAD -- src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md | wc -l`
   - `grep -rnE 'gh issue (reopen|edit)|git add' src/superclaude/skills/sc-closeout-protocol src/superclaude/commands/closeout.md` must print no new line
   - `make sync-dev && make verify-sync`
   - `git status --porcelain .claude` must show nothing staged
   - `uv run ruff check tests/skills/test_closeout_protocol.py && uv run ruff format --check tests/skills/test_closeout_protocol.py`

differs-by: Each of the four files is checked on its own for every token of the closed sets, and that test also pins the documented `how` and `why` sets to the tokens that settle.sh's audit code paths can print. Attempt 2 checked the closed tokens only in refs/settle.md and used fixed phrases elsewhere.
