model: claude-opus-5-5 family: claude rung: top launch: default (the Agent model parameter was not passed: standing owner rule, no model override)
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T16.AC1 | The review marks AC1 met (review-3.md:2), so the failure is in the test file. A phrase-to-test ledger pinned one phrase to the wrong test (attempt-3.diff:334-338: "the three version files disagree" is pinned to the entries-case test). The check only looks for the `def` line (attempt-3.diff:726), so any pair that points at an existing test survives (review-3.md:6). The same file also holds a negative-claim gate and an output-line gate (attempt-3.diff:365-387, 729-777, 780-834), and review-3.md:7 says both leave holes. Every hand-written pair or list in the tests is a second copy of a script fact that can be wrong. | Delete the ledger, the negative-claim gate and the output-line gate with their constants (attempt-3.diff:203-363, 365-387, 716-834). Keep the structure tests that passed review (attempt-3.diff:445-545, 681-714). Add only three checks, each derived from the scripts' own text (Steps 6 to 8). The test file has no phrase-to-test pins. `uv run pytest tests/skills/test_release_testing_protocol.py -q` must pass. |
| T16.AC2 | The review marks AC2 met (review-3.md:3), but the cap was met by packing claims into very long lines. Wave 1 (a) is one line holding a prediction of script output (attempt-3.diff:47). Wave 2 holds another (attempt-3.diff:52). The error table lists three per-script token inventories (attempt-3.diff:69-71), one of which drew a finding in round 1 (review-1.md:7). Each packed claim is a place to be wrong. | Aim for SKILL.md at about 80 lines and `refs/promote.md` at about 40, by deleting the per-script token table and every "it prints X when" sentence, not by compressing them. Keep the asserted caps of 110 and 45 (attempt-3.diff:458-463). |
| T16.AC3 | The review marks AC3 met (review-3.md:4). The test (attempt-3.diff:512-523) only looks for the string `branch-roles` in the scripts. A script that reads the file through a variable would pass. No script today contains `git config` (grep of the scripts folder), so the stronger check is free. | Keep that test. Add `"git config" not in` each script's text, and keep the checks that SKILL.md has the exact `git config -f .github/branch-roles.conf --get roles.<role>` line and `E-NO-ROLE`. |

differs-by: State no script behaviour at all. Every script sentence is either a command or "On `<line form copied from the script header>`: <action>". Drop the per-script token inventory, the claim ledger and the negative and output gates. The few remaining checks take their vocabulary from the scripts' own header comments. No earlier attempt removed claims; each added claims or gates.

steps:
1. **Why the three attempts failed (for the implementer).**
   - Attempt 1: three false claims (review-1.md:5-7).
   - Attempt 2: a "Wave 1 step 0" that skipped a refusal, and "propose does not print X" (review-2.md:5-6).
   - Attempt 3: fixed those, then added "propose prints TEAM and one ASSIGN line per row" (attempt-3.diff:47). That is false when the team file is missing. In that case the script prints `TEAM missing <path>` or `TEAM invalid <reason>`, then `COLLAB <login>` lines, then returns (file-tests.sh:552-560). The design says the first run on the owner's machine takes that path (design.md:169, 172).
   - Attempt 3 also wrote "its last line is `ROWS ...`" (attempt-3.diff:52). `rows` prints no `ROWS` line when it refuses or a create fails (file-tests.sh:115-116, 1173-1196). Reviewers have found a new false "when" sentence every round, so stating none is the only fix that does not depend on luck.

2. **Allowed sentence shapes in Waves, `refs/promote.md` and the error table.**
   - (a) A command line with its arguments.
   - (b) "On `<line form>`: <action>", where the form is copied character for character from the Output or Tokens lines of the script's header comment. Reacting to a line that appears is true whenever it appears.
   - (c) A rule the design states, with no claim about the script: the one question before filing (design.md:171-173), "GO needs a PASS verdict", "never a fourth pass".
   - (d) Exactly three read-only claims, worded as the headers word them:
     - `propose` "is read-only" (file-tests.sh:27).
     - `promote.sh check` "changes no remote and no ref" (promote.sh:33).
     - `record.sh build` "writes nothing on GitHub" (record.sh:72). Write "(it reads GitHub and fetches `origin`)" too; "reads nothing" was a round-1 finding.
   - Words to avoid next to a script name: "prints" (use "On"), "last line", "always", "only", "never", "when ... it". Grep your own draft for them before finishing. Any hit needs a code line behind it, or it is deleted.

3. **Intro and Wave 0.**
   - Keep the `C` and `X` definitions of attempt 3 (attempt-3.diff:16). They passed review (F1.1 and F2.1 resolved):
     - `C` is the owner's `--commit`, else the full sha of `origin/<development>` after `git fetch --no-tags origin`. `propose` needs it (file-tests.sh:513).
     - `X` is the `X=<X>` of the `PARENT` line of `open`, and nothing else.
   - Add one sentence: "The comment at the top of each script (the lines before `set -u -o pipefail`) lists every line, refusal token and exit code it has. When a script prints a line this text does not name, read that comment." This is a pointer, not a pre-read step.
   - Wave 0 is as in attempt 3 (attempt-3.diff:45), with `gh auth status` "before any other `gh` call" (F1.4 minor).

4. **Wave 1, shaped as reactions. Verify each against the cited lines.**
   - (a) Run `scripts/file-tests.sh propose --commit C [--team F] ROLES` (read-only).
     - On `ASSIGNEES confirmed P=<n>`: skip (b). Anchors: header line 15, printf at file-tests.sh:523.
     - On `ASSIGN <row> <login|none> <reason>` lines (header 19-20): they are the proposals.
     - On `TEAM missing <path>` or `TEAM invalid <reason>` (header 18, printf 553-555): nobody is proposed. The `COLLAB <login>` lines (header 21-22, 505) are the people who may be named.
   - (b) The one question, as in attempt 3 (attempt-3.diff:48):
     - Table, one line on where the proposals came from, and three answers.
     - With `COLLAB` lines the question says there is no team file at that path and asks for a person per group (design.md:172).
     - Write the confirmed answer to a file of lines `parent <login>` and `<row> <login|->`.
   - (c) Run `scripts/file-tests.sh open [--commit C] [--assignees <file>] ROLES`.
     - Pass `--commit C` when the owner typed `--commit` or when (b) was asked. Pass `--assignees` only when (b) was asked. Anchors: file-tests.sh:824 (commit checked only when given), 847 (no parent needs `--commit`), 859 (`--assignees` checked only when creating).
     - On `PARENT <P> X=<X> state=new|open` (printf 841, 867): keep `P` and `X`. This line also prints before an exit 1 caused by `UNSET` lines (841-842), so read it before reacting to the exit code.
     - On `REFUSE candidate_open` (829, 816, 1180): stop with status `stopped`, stop token `candidate_open`, and give the owner `P` and `X` when the line has them. The owner reruns without `--commit`, or drops the candidate. Do not write "two parents" or "another sha" as a condition. The line says which.
     - On `REFUSE assignee_refused` (751): this is the only refusal that asks again. Name only that login, rewrite the file, run `open` again (design.md:173). It is checked before anything is created (859 comes before 864).
   - (d) Run `scripts/promote.sh run --parent <P> --commit X ROLES`.
     - On `NEXT open_pr` (promote.sh:607-612): run the `cd` line and the `/sc:pr-submit` line printed after it, then run the same `run` again.
     - On `WAITING needs_approval pr=<n>` (460): tell the owner which pull request needs an approval or a hand merge. A person does that. Then rerun.
     - On `PROMOTED commit=<M> source=<X> pr=<n>` (619): Wave 1 is done.
     - Optional, if lines allow: run it in the background, because the CI wait is about 30 minutes (386-399), and run it again if it is cut off.

5. **Waves 2 to 4 and the error table.**
   - Wave 2: `scripts/file-tests.sh rows --parent <P> --commit X ROLES`. Proceed on `ROWS filed=<a> exists=<b> orphan=<c> unset=<d>` only when `orphan` and `unset` are 0. Anchors: printf 1252, exit 1253. `orphan ...` or `UNSET ...` lines mean stop and report. `REFUSE candidate_open` is handled as in Wave 1. Delete "its last line is" (attempt-3.diff:52).
   - Wave 3: `promote.sh merge --pr <n> ROLES` (promote.sh:12-19). On `ESCALATE` (record.sh:687, exit 11): the owner decides; a fourth pass is never run. Do not describe when `ESCALATE` happens (record.sh:93-95 has a compound rule).
   - Wave 4: `record.sh build ROLES`, exit 0, 10 or 11 (record.sh:113). Then `record.sh post --decision GO|NO-GO [--follow-up <url>] ROLES`.
     - On `REFUSE not_pass`: GO is refused unless the verdict is `PASS`; NO-GO is always allowed (record.sh:128-129).
     - Then run `record.sh check --staging <staging> --repo <R> --head <40-hex>` once, with the 40-hex commit of the record just posted (printf 998; F1.5). Put its `RECORD ok` or `RECORD refuse why=<none|head_moved|not_go|unreadable>` line (record.sh:155-156) in the result block.
     - For `record.sh result`, say `--commit <H>` where `H` is the live head of the staging branch (record.sh:46).
   - The error table has these rows:
     - The three STOP codes.
     - One generic row: on `REFUSE <token>` (exit 1), end the wave, say the text in plain words, write nothing by hand, status `stopped`, token in `stop`. The exception is `assignee_refused`, as in Wave 1 (F3.4).
     - Exit 2: a usage error. Show stderr and stop. Do not retry with guessed flags.
     - `UNSET ...` or `orphan` lines (exit 1).
     - `NEXT open_pr` and `WAITING needs_approval` (exit 1) are not refusals.
     - `RECORD refuse why=<token>`.
     - The best-effort secret scan.
   - Delete the three "Refusals of ..." rows (attempt-3.diff:69-71). A token list in this text can only drift.

6. **`refs/promote.md`.**
   - Keep the six refusals in a table, in the order of the header line "(the six lines of check, in that order)" (promote.sh:29-30). Word each meaning from the design's own lines (design.md:68-76) and the code lines:

     | Token | Code lines |
     |---|---|
     | `no_staging` | promote.sh:268, 274 |
     | `not_on_development` | promote.sh:251, 279 |
     | `already_on_staging` | promote.sh:285 |
     | `version_not_ready` | promote.sh:213, 225, 234, 244 |
     | `staging_differs` | promote.sh:302, 307 |
     | `release_not_contained` | promote.sh:312 |

   - `version_not_ready` reads "the version files disagree, `## [Unreleased]` still holds entries, or the tag exists". Do not name the package version file path, because the no-`src/superclaude` test forbids it.
   - Say that `git_old`, `gh_failed` and `no_origin` can appear on any refusal line, and nothing more about them.
   - Run steps: copy attempt 3's six (attempt-3.diff:119-126), with these changes:
     - "about 30 minutes" instead of "at most 30" (promote.sh:390-393 lets the bound pass by one interval and a poll).
     - Each step is written as "On `<line>`" where there is a line.
   - Drop commands: copy attempt 3's four (attempt-3.diff:130-135), except command 3 lists only open sub-issues: `gh api repos/<R>/issues/<P>/sub_issues --paginate --jq '.[] | select(.state=="open") | .number'`. This also fixes the minor finding F1.7.
   - Flow-back and the changelog-line paragraph: copy attempt 3's (attempt-3.diff:139-143). They only restate design.md:115-117 and design.md:289.

7. **Test file, derived checks only (new, about 40 lines).**
   - (i) Tokens: the six tokens of promote.md's table, in table order, equal the tokens the `Tokens:` header line of promote.sh gives before "(the six lines". Each is also printed by a `refuse <token>` in the code. Reuse `script_refusal_tokens` (attempt-3.diff:434-442).
   - (ii) Named tokens: every backticked snake_case refusal token in SKILL.md or promote.md (the E-codes and `needs_approval` are excluded by a short allow-set) is printed by some script. This is one direction only. Do not require every printed token to be named.
   - (iii) Header quotes:
     - Take the set of first words of header lines that start `#` plus spaces plus an upper-case word.
     - Every backticked span in SKILL.md or promote.md that starts with such a word must be a substring of the concatenated header comments of the three scripts.
     - Assert at least 8 spans were checked, so the gate is not empty.
     - Also assert that the three read-only phrases of 2(d) are in their headers.
   - Keep the existing structure tests, minus the ones tied to attempt 3's wording or to the token table:
     - Drop attempt-3.diff:547-559 (the reverse token direction), 578-593 (token table and `git_old`), 596-631 (Wave 1 phrase asserts) and 634-648 (phrase asserts).
     - Replace the identity-file test with the version in the AC3 row.
   - State in the module docstring that these checks stop typos in quoted forms and do not prove the text.

8. **Self-audit before finishing.**
   - In the approach file (not committed), list every sentence of Waves, `refs/promote.md` and the error table that names a script, with the exact code or header line behind it.
   - Delete any sentence you cannot anchor. A sentence whose only anchor is a header comment is allowed only in the quoted-form shape 2(b).
   - Then run `uv run pytest tests/skills/test_release_testing_protocol.py -q`, `make sync-dev` and `make verify-sync`.
   - Confirm the line counts and that `grep -rn 'src/superclaude'` finds nothing in the new text.
   - Do not touch the scripts. If a header comment is wrong, list it as a follow-up.

Not checked: `refs/run.md` does not exist yet (Task 17), so the text names `WAIVE` and the evidence rules only by pointer. I did not re-run the script tests, only read the code. The `ASSIGN` line format comes from the jq program at file-tests.sh:561, which I did not read. Risk: the Step 7 header-quote check needs the implementer to copy slot names exactly, for example `commit=<40 hex>` in `CHECK_OK`.
