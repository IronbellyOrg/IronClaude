sha256 of the file the reader was given: 3db484c405266e4c34a7e9cf4e61d3ed9249f8924bc3938b400a9adba9420b42
reader prompt: ./artifacts/reader-prompts/apply-read-16.md

**Disagreements (A and O)**

There are no A items. Every checkable statement in the text agrees with the code. There is one O item.

**O-1 (COMPLETE-CLAIMING, low impact).**
- Text, Constraints bullet 4 (line 10): "it is written only when all of these hold: its value is still the plan-time one; the plan does not mark it as set to another value ...; the plan does not mark the writer as lacking the permission ...; and the watcher-piece exception below does not apply."
- Code: `apply.py:739-798` (`_build`, called from `_write` at 866). A row is also not written, and ends `failed`, when:
  - the trigger label does not exist (`apply.py:762-763`);
  - the issue has no Project item, for iteration, pipeline and status rows (`apply.py:768-772`);
  - the target iteration is not on the board (`apply.py:778-781`);
  - the Pipeline or Status value is not an option of the Project (`apply.py:786-794`).
- The same code also stops a write when the read of the value fails (`apply.py:395-402`). It also refuses a write the gh wrapper rejects, with `E-ITER-REPO-REFUSED` (`gh.py:542-617`, caught at `apply.py:398-402`).
- The Journal states paragraph (line 25) does name these four cases and the wrapper refusal. So the information is in the text, but this bullet reads as the whole list of conditions for a write.

**Notes (N)**

- N-1: Line 10 quotes the drift detail as "an earlier run settled this row and the value has changed since". The code detail (`apply.py:447`) continues "; it is not written again". The quoted part is a true prefix, and no decision depends on the tail.

**What I compared and found equal**

Constraints:
- **Line 7:**
  - The eight kinds match `EXECUTED` (`apply.py:292-294`).
  - A plan with a blocked-by kind is refused with `E-ITER-KIND-NOT-APPROVED` (`apply.py:88-94`), exit 4.
- **Line 8:**
  - The `E-ITER-LIVE-STALE` check and the "read later than the approval" test match `apply.py:69-84`.
  - The dry run makes no such check (`iterplan.py:2368-2389`).
  - A fresh issue read gives `skipped-closed`, and a fresh value read gives `drift` or `already-correct` (`apply.py:405-423`).
  - A repeat run needs no new `live`: the digest, plan receipt and read time are all unchanged by `apply`.
- **Line 9:**
  - The plan-time values match `writeplan.py`: empty, Status empty or `Backlog`, and the login for `assignee-remove` (`writeplan.py:214, 277-300, 399-410`).
  - The two exceptions match: `move_rows` sets the iteration observed value to the set value (`writeplan.py:483-522`), and the `assignee-remove` ruling (`writeplan.py:277-300`).
  - Any other value is `drift` (`apply.py:208-216`).
- **Line 10:**
  - A row an earlier run settled `verified` or `already-correct` becomes `drift` at the plan-time value (`apply.py:434-448`).
  - The `approved` row an earlier run verified is read again (`apply.py:477-488`).
  - A watcher piece whose own `approved` row is `verified` is never written (`apply.py:449-458, 693-700`).
  - The exception is off when `approved` is dropped or switched off (`approved_ids` is built from the rows run, `apply.py:356-358`; `apply.py:706-719`).
  - On a third run the `approved` row's earlier state is `already-correct`, so the pieces and the `approved` row read as `drift` (`apply.py:489-499`).
  - That gives exit 1 with `E-ITER-WRITE-DRIFT` (`apply.py:1050-1055`), and `ends_11` fails on `drift` (`state.py:901`).
  - The `approved` row with an earlier `already-correct` has no read-only branch, and the guarded write can run (`apply.py:477-518`).
  - The `blocks approved` and `restricted` columns behave as described (`apply.py:210-211, 855-861`).
- **Line 11:**
  - The guard conditions match `gh.py:661-755`: the account, the approver role, the plan hash, `without approved`, the earlier rows, the whole second, `approved_value`, approver rule `yes`, owner not writer, the kind on, the blocker and prerequisite checks, and the assignees.
  - Both inputs of the whole-second check must be known (`gh.py:695-708`), and the wait is 6 short tries (`apply.py:312-315, 569-581`).
  - `drift` comes before the guard (`apply.py:489-499`).
  - The first refusal is journaled `failed` (`apply.py:510-513`).
  - Inherited state: `restricted` and `skipped-closed` pass through, and any other required state gives `failed` (`apply.py:384-393`).
  - A row marked restricted gives `restricted` with no call (`apply.py:502-508`).
- **Line 12:**
  - `render.untrusted_title` is used on all five outputs: the log (`apply.py:377-381, 1077`), the dry run (`apply.py:257-266`), the journal detail (`journal.py:39`), `restricted-writes.md` (`apply.py:937-944`) and `ready-check.md` (`readycheck.py:383`).
  - The machine columns are folded by `snapshot.cell` (`snapshot.py:57-59`).

Order:
- **Line 16:**
  - The digest is the whole-file hash of `map.json` and `rulings.tsv` (`live.py:349-355, 416-428`).
  - The `plan_stale` reasons match: no ok receipt, a changed input, the newest read not among the inputs, and an edited plan file (`qa.py:62-81`).
  - The code is `E-ITER-LIVE-STALE`, exit 4.
- **Line 17:**
  - The dry-run scope matches `apply.py:231-271`.
  - The missing-plan stop is exit 1, `failed`, with no code (`iterplan.py:2372-2378`).
  - The order matches `_main` (`iterplan.py:387-403`): flags (`E-ITER-USAGE`, exit 2), open run (`E-ITER-RUN-NOT-FOUND`), lock (`E-ITER-RUN-LOCKED`, exit 4), stopped run (`state.py:716-723`), overwrite refusal (`state.py:650-659`), then the config read and the missing-plan stop (`iterplan.py:190-204, 2370-2378`).
  - `ConfigError` is not a `ValueError` (`config.py:90-98`), so valid JSON that breaks the rules gives `E-ITER-CONFIG-INVALID`, exit 2.
  - A missing `facts.json` is raised in `_facts` as an argument of `approved_run`, after `check_approved` and before `project_of` (`iterplan.py:2390-2391, 647-653`).
- **Line 18:**
  - The order in `check_approved` is: approval row, plan hash, live, review, writer, blocked-by kinds, then Project (`apply.py:60-95, 1066`).
  - The `E-ITER-PROJECT-FIELD` conditions and exit 2 match (`intake.py:147-193`).
  - The Project mismatch gives `E-ITER-REPO-REFUSED`, exit 4 (`apply.py:948-959`).
  - The `E-ITER-GH-READ` exit 3 and `TRIES` match (`gh.py:24, 311-315`).
  - Review refusal: every non-`resolved` row that is not category `other` blocks, `deferred` included (`review.py:305-309, 390-411`), with exit 5.
  - Nothing is written before the Project check.
- **Line 19:**
  - `without` and config-off rows are listed as "not run" (`apply.py:1072-1073`).
  - Required rows are checked in column order, and the first one that did not end well decides the state (`apply.py:384-393`).
  - The two checks before it (closed issue and approved-since-planning) match, as does the detail "the approval cannot be read, so the issue counts as approved" (`apply.py:407-420, 702-719`).
- **Line 20:**
  - The skipped and left lists match `readycheck.py:342-387`.
  - The word `blocked` is `own_skip_word` and is the last check (`readycheck.py:192-193`; `release-pieces.json:70`).
  - The `already-correct` reason, the "not run" reason, the "approval line left out approved" reason and the "no approved row" reason all match.
- **Line 21:** the wave 11 end conditions match `state.py:858-913`, including the wave filter on receipts, the `ready-check.md` mtime test, and the journal-must-exist rule.

Journal states:
- **Per-state meanings:** the `verified`, `already-correct`, `left-alone` (`apply.py:425-431`), `restricted` (403 or 404 regex, `apply.py:297`), `skipped-closed` and `failed` meanings all match.
- **Timeout rules:**
  - The timeout regex matches the listed phrases (`apply.py:298-301`).
  - Exit 124 or 125 match (`apply.py:525, 872`).
  - The `assignee-add` read-back rule matches `_landed` (`apply.py:821-838`).
- **The four failed-before-call cases:** these match `_build`, apart from the O-1 point above.
- **The wrapper refusal:** it is caught as `failed` with the code in the detail (`apply.py:398-402`).
- **After a call:**
  - A row ends `failed` for any other error, or when the read-back still shows the plan-time value (`apply.py:844-851`).
  - The `approved` row ends `failed` when the read-back shows it not approved, and `drift` when the value is a third one (`apply.py:543-558`).
  - The assignee set rules match (`apply.py:815-843`), and `assignee-add` never ends `drift` from the read-back.
- **`intent` and `resume`:** the handling matches `apply.py:647-681`, including `unknown` settling as `drift` and the plan-time value staying open.

Counts and exit codes:
- **Count rule:** it matches `apply.py:972-1034` and `selection.py:80-89`.
- **Exit codes:**
  - Exit 0, `E-ITER-WRITE-FAILED` and `E-ITER-WRITE-DRIFT` match `verdict` (`apply.py:1037-1056`).
  - The exit is decided from the last journal state of all actions (`journal.py:46-68`).
  - `E-ITER-WATCH-NOT-READY` and its message match `iterplan.py:2431-2442`.
- **`restricted-writes.md`:**
  - The two whole-board reads sit at `apply.py:1079` and `apply.py:998`.
  - A failed read, or a cut-off page, is not caught and exits 3 (`snapshot.py:185-192`; `iterplan.py:406-407`).
  - The per-row board read is caught and the row ends `failed` (`apply.py:148-153, 398-402`).
  - `write_restricted` runs after `count_rule` (`apply.py:1092-1093`).

Not built:
- **Verbs and flags:** `prepare place` and `prs` have no wave and exit 2 (`iterplan.py:110-116, 320-338`). `pull --refresh` is exit 2 (`iterplan.py:672-675`). `pairs --new` and the `handoffs` and `refresh` review targets also exit 2 (`vocabulary.json:373-376`).
- **Waves:** waves 8 and 12 are listed as unbuilt (`vocabulary.json:299-302`).
- **Blocked-by kinds:** the two blocked-by kinds are refused (`apply.py:35, 88-94`).

**Not verified (read only in part, or not read)**

- The `status --final` sentence: I read only `closeout.py:222-261`, where outcome is `partial` when escalations exist. I did not read the close path.
- I did not read `tables.py`, `keys.py`, `rulings.py` or `planrecord.py` beyond the calls above. No sentence rests on them beyond the folding rule.
- I read `cli/review/ledger.py` only up to line 120 (statuses). I took the "strictest member" rule from `review.py`.
- `config.validate` internals were not read. I relied on `ConfigError` not being a `ValueError`.
- `ends_11` tests `v is False` for a switched-off kind, while `filtered` tests falsy. I did not check whether config validation forces booleans, so I did not report it.

I did not run anything. Two things are unchecked: the sub-modules listed above, and the `closeout.py` close path.
