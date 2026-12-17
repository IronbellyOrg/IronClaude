pick: advice-4-b.md; runner-up: advice-4-a.md; reason: 2 vs 1 review findings cited
## Task 16: Write SKILL.md and refs/promote.md
Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_protocol.py -q` passes.
- SKILL.md is at most 110 lines and `refs/promote.md` at most 45 (asserted).
- A text test shows only SKILL.md reads the identity file and no script does.
Steps:

1. **Verified facts to rely on (anchors for the implementer and the reviewer).**
   - **Command lines.** Each subcommand lists its flags in one literal `parse_flags` string:
     - `propose` takes `commit development staging release team` (file-tests.sh:512).
     - `open` takes `commit development staging release assignees` (file-tests.sh:808).
     - `rows` takes `parent commit development staging release` (file-tests.sh:1162), and `rows` needs `--parent` (file-tests.sh:1164).
     - `promote.sh` flags are at promote.sh:316, 593 and 631. `record.sh` flags are at record.sh:550, 923, 971 and 1059.
     - Subcommands are listed in each script's `dispatch`: promote.sh:650-655, file-tests.sh:1267-1272 and record.sh:1115-1121.
   - **What `propose` and `open` print.**
     - `propose` stops with `ASSIGNEES confirmed P=<n>` and no check when the open parent holds the confirmed block (file-tests.sh:522-525).
     - Otherwise it prints the `check` output, then `TEAM ok|missing|invalid` (file-tests.sh:552-556). On a missing or invalid team file it prints `COLLAB` lines and stops, with no `ASSIGN` lines (file-tests.sh:557-560). Otherwise it prints the `ASSIGN` lines (file-tests.sh:561).
     - `open` without `--commit` and with no parent is a usage error (file-tests.sh:847). With a parent it refuses another sha as `candidate_open` (file-tests.sh:824-832). Its last line is `PARENT <P> X=<X> state=open|new` (file-tests.sh:841, 867), and it exits 1 after an `UNSET` (file-tests.sh:842, 868).
   - **What `rows` prints.** `rows` refuses `candidate_open` when `--commit` is not the start of the parent's X (file-tests.sh:1177-1183). Its lines are `EXISTS` and `FILED` (file-tests.sh:1216, 1222), `orphan` (file-tests.sh:1233), `SET` (file-tests.sh:1249), then the last line `ROWS ...` (file-tests.sh:1252). It exits 1 unless `orphan` and `unset` are both 0 (file-tests.sh:1253).
   - **The assignee table.** The `parent` line must name a person, and `-` is not accepted there (file-tests.sh:136-138). Every non-human row needs a line, and a `GnnC` row takes its group's (file-tests.sh:974-989, 1195-1196).
   - **`promote.sh`.**
     - `run` prints `NEXT open_pr`, then `cd <path>`, then the `/sc:pr-submit ...` line, then a sentence, and exits 1 (promote.sh:607-612).
     - `WAITING needs_approval pr=<n>` is at promote.sh:460. `PROMOTED` is at promote.sh:619. `MERGED` is at promote.sh:470.
     - The six `check` refusals run in the order given in the header comment (promote.sh:29-30). The evaluation order is in promote.sh:256-313.
     - Every `version_not_ready` advice line names `/sc:release-prep` (promote.sh:213, 225, 234, 244).
   - **`record.sh`.**
     - `build` prints `BUILD ... passes=<n> of 3 fix_cycles=<n> of 2` (record.sh:97). It prints `ESCALATE` and `VERDICT` (record.sh:110-111), and exits 0, 10 or 11 (record.sh:113).
     - `post` refuses GO over a non-PASS verdict as `not_pass` (record.sh:978). It prints `POSTED record #<P> <d> <40-hex>` (record.sh:998).
     - `check` prints `RECORD ok ...` (record.sh:1102) or `RECORD refuse why=<token>` (record.sh:1007).

2. **Write SKILL.md as follows.** Reuse these attempt-3 blocks unchanged: the files table (attempt-3.diff:27-40), the repo and GitHub rules (attempt-3.diff:42-48), the return contract (attempt-3.diff:63-65) and Will Do and Will Not (attempt-3.diff:84-93). Rewrite the waves and the error table (attempt-3.diff:52-61 and 69-82) under the rules below.
   - **Wave 0.** List the literal lines: three `git config -f .github/branch-roles.conf --get roles.<role>` reads (one per role), `gh auth status`, `command -v jq`, `git remote get-url origin`. Name the STOP codes `E-NO-ROLE`, `E-GH-AUTH` and `E-NO-JQ`. Avoid "before any other call", which review 1 flagged as wrong (review-1.md:8).
   - **Command lines.** Write them in the form `scripts/<script>.sh <sub> [--flag <placeholder>] ROLES`. Use only these angle-bracket placeholders: `<C>`, `<X>`, `<P>`, `<n>`, `<file>`, `<id>`, `<sha>`, `<url>`, `<staging>`, `<R>` and `<40-hex>`. `ROLES` means the three role flags.
   - **Wave 1.**
     - (a) Run `file-tests.sh propose --commit <C> [--team <file>] ROLES`.
     - (b) Define `C` in one sentence: the owner's `--commit`, else the full sha of the development tip of `origin` after a fetch.
     - (c) Run `file-tests.sh open [--commit <C>] [--assignees <file>] ROLES`. Pass `--commit` when the owner typed it, or when no `ASSIGNEES confirmed` line appeared.
     - (d) Run `promote.sh run --parent <P> --commit <X> ROLES`, with `P` and `X` taken only from the last `PARENT` line of `open`.
   - **Wave 1 reactions.** One reaction table with one row per token, written as commands to the model, never as claims about the script:
     - `REFUSE <token>`: stop, show the advice in plain words, status `stopped`, the token goes in `stop`. One exception: on `assignee_refused`, ask the owner again naming only the logins on the line, rewrite the file, and rerun `open`. This settles F3.4 (review-3.md:8).
     - `ASSIGNEES confirmed`: ask no question and run `open` with no `--assignees`.
     - `TEAM ok`: use the `ASSIGN` lines as the table. Write `none` as `-`, and give the `parent` line a login.
     - `TEAM missing` or `TEAM invalid`: ask the owner to name a person for each group, or one for all, and offer the `COLLAB` logins. Write one line per catalogue row id from `templates/catalogue.md`. This is the case F3.1 found missing.
     - `UNSET` or `orphan`: stop, report every such line, and rerun only after a person has fixed it.
     - `NEXT open_pr`: run the `cd` line and the `/sc:pr-submit` line that follow it, then rerun `run`.
     - `WAITING needs_approval`: name the pull request to the owner, then rerun the same command.
     - `PROMOTED`: go to Wave 2.
   - **Waves 2 to 4.** Show the command lines for `rows`, `result`, `promote.sh merge`, `build`, `post` and `check`, and a token row for each of `ROWS`, `ESCALATE`, `VERDICT`, `POSTED record` and `RECORD ok|refuse`. Say that `result` takes `--commit <sha>` and `check` takes `--head <40-hex>` from the `POSTED record` line (review-1.md:9).
   - **Style rules for both files.**
     - No third-person sentence about a script. The banned words are `prints`, `printed`, `printing`, `writes`, `reads`, `outputs` and `emits`.
     - No digits other than the wave numbers 0 to 4, `2` cycles, `3` passes and `--monitor 3`.
     - No `<minutes>` figure: drop "30 minutes", because the script's bound is only a test-settable default (promote.sh:44-45).
   - **Line count.** Aim for about 90 lines. Keep the one question's content (a table, a source line, and the answers Yes, Change and Unassigned) in one bullet.

3. **Write refs/promote.md (at most 45 lines).**
   - **The six refusals.** One table in the header order of promote.sh:29-30. Each row has the token and one clause of meaning taken from promote.sh:256-313. For `version_not_ready`, say only "release prep is not ready on `X`: the line names the `/sc:release-prep` command to run".
   - **Run reactions.** Name the run-only tokens `checks_not_green`, `pr_head_moved` and `tree_differs` with one imperative each. Give `tree_differs` the instruction "do not release; the owner decides" (promote.sh:558-560).
   - **Drop and flow-back.** Copy the four drop commands (attempt-3.diff:131-135). Copy the flow-back and changelog bullets (attempt-3.diff:140-143). These four commands are `gh pr close`, `git push origin --delete promote-<sha7>`, `gh api repos/<R>/issues/<P>/sub_issues`, and `gh issue close`. For the sub-issue listing, filter to open issues (review-1.md:11), for example with `select(.state == "open")`.

4. **Delete the attempt-3 ledger, negative-claim and output-line gates.** Leave no `CLAIMS` list.

5. **Keep from attempt 3:** the structure tests (frontmatter, no `model:`, `-protocol` name, no `src/superclaude/` path, no branch name, every script path and catalogue row id the text names exists) and the cap assertions.

6. **Command-line oracle test.** Reuse `ScratchRepo` from tests/skills/release_testing_fakes.py:393-488.
   - Collect every text line that holds `scripts/(promote|file-tests|record).sh <sub>`.
   - Build two forms: one with the `[...]` groups removed and one with them expanded. Take the first alternative of `A|B`. Replace `ROLES` with `repo.roles.args()`, and replace each placeholder from a fixed map. An unknown placeholder fails the test.
   - Run both forms with `repo.run(script, sub, *args)` using a fake `gh` that fails everything (`fail_all`, release_testing_fakes.py:242).
   - Assert `returncode != 2`, and print the script's stderr on failure. The script's own `parse_flags` and `need_set` are the oracle, so a wrong or missing flag fails.
   - Also assert that the set of `(script, sub)` pairs named in SKILL.md and promote.md equals the set of `case` arms of the three dispatchers (all 10).

7. **Token test, read from script source.**
   - Take refusal tokens from every `refuse <token>` and `printf 'REFUSE <token>` in the code lines of the three scripts.
   - Assert that every token the text puts in backticks and that is a refusal is in that set. Assert that every token in that set, minus `record.sh check`'s `why=` values (`none`, `head_moved`, `not_go`, `unreadable`), is named in SKILL.md or promote.md. Allow `refs/run.md` to be missing until Task 17, as attempt 3 did.
   - Assert that the six `check` tokens in promote.md appear in the order given by the header at promote.sh:29-30.
   - Assert that every `refuse version_not_ready` source line contains `/sc:release-prep`. This backs the one clause of meaning in step 3.

8. **Output-line test.**
   - For each backtick span in the text that starts with an upper-case word, require that `printf '<WORD> ` or `"<WORD> ` appears in a script code line. When the second word is lower-case, require the pair. This covers `NEXT open_pr`, `TEAM missing` and `ASSIGNEES confirmed`.
   - Keep a short fixed list of bare tokens that must each appear in the text and in the scripts: `ASSIGNEES confirmed`, `TEAM ok`, `TEAM missing`, `TEAM invalid`, `COLLAB`, `ASSIGN`, `NEXT open_pr`, `WAITING needs_approval`, `UNSET`, `orphan`, `PARENT`, `PROMOTED`, `ROWS`, `ESCALATE`, `VERDICT`, `POSTED`, `RECORD ok`, `RECORD refuse`. These are bare names with no sentence attached, so they cannot be given a wrong pin.

9. **Style test.**
   - Apply the banned-verb regex from step 2 to SKILL.md and promote.md, outside code fences.
   - Apply the digit allow-list from step 2. Check the two numbers against the source: the text's "2" and "3" must equal the `of 3` and `of 2` in record.sh:97 (the `BUILD` printf).
   - Require every `gh` line in the text to carry `--repo`, or be `gh auth status`, `gh api user`, or `gh api repos/<R>/...`.

10. **Identity test.** Search the whole skill folder. `branch-roles` and `git config` must occur in SKILL.md only, once each, under Wave 0, and in no file under `scripts/`, `templates/` or `refs/`.

11. **Finish.** Run `make sync-dev` and `make verify-sync`. Run `uv run pytest tests/skills/test_release_testing_protocol.py -q`, and run the four neighbouring `tests/skills/test_release_testing_*.py` files to confirm they are untouched. Do not change any script. Follow-up to list, not do: `ASSIGN` and `TEAM` have no shared printf format (file-tests.sh:461-463 builds them in jq), so the output-line test relies on matching `"ASSIGN `.
differs-by: The skill text states no fact about what a script prints, reads or writes. It holds only two kinds of script-dependent content: literal command lines, and imperative reactions keyed by an output-line token ("on `TEAM missing`, do Y"). The tests take every fact from the scripts. They run the text's own command lines through the real scripts and fail on a usage exit (2). They also compare the text's tokens with tokens read out of the script source. There is no hand-written phrase-to-test ledger.
