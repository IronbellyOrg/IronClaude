Status: complete

# Drift sweep, I-2d: independent reads of each ref


Method: for each ref the editing task re-reads the code line of every verification row it owns (table B, table U) and decides whether a table U row holds; then a fresh read-only `reflect-reviewer` reads the ref against the code with no edit notes and no verification tables; every disagreement it reports is re-read at the code line by the editing task and fixed when it holds; a new fresh reader repeats, three reads at most per ref. Row columns: read number, text line (of the ref before that read's fix), code (file and lines), what the text said, what the code does, what changed. A fix made from a read's "notes" part is a row too, with read number followed by "n".

## refs/map.md (Task 1)

Code read: `scripts/lib/mapcheck.py` (every `map_N` and `check`), `workmap.py`, `planrecord.py`, `render.py`, `assignment.py`, `rulings.py`, `selection.py`, the `build map` and `check map` verbs of `scripts/iterplan.py`.

Verification rows owned: B5 (MAP-10 gate test only when the gate is not `none`, `mapcheck.py:212`): held, fixed. MS-D1 (every check can fail with "the check could not read the map", `mapcheck.py:621-637`): held, fixed. MS-D2 (MAP-7 tests every `PLAN.md` line that holds the story's reference, `mapcheck.py:149-154`): held, fixed. MS-D5 (MAP-22 substring match, overviews have no allowed place, `mapcheck.py:473-480`): held, fixed. Text lines below are the lines of `refs/map.md` before the fix of that read.

Disagreements reported by read 1: 4, by read 2: 4, by read 3: 3 (three reads, the cap). All 11 held. Fixes made after read 3 have no read after them.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 20, 29 (MAP-2) | `mapcheck.py:59` | every story is open | open is read from `keys.tsv`; a story it does not hold counts as open | row says "(by `keys.tsv`)"; sentence says it |
| 1 | 48 (MAP-21) | `mapcheck.py:17-19, 442-449` | minutes, hours, days, weeks, months, h, d, w; sources "cards" | also min, hr and decimals; "cards" is only `fit-reason` of a story in the map | row lists the forms and the five texts read |
| 1 | 22 | `mapcheck.py:627-633` | a failed read is never a crash | only `KeyError`, `IndexError`, `TypeError`, `ValueError`, `StopIteration` are caught | sentence names them and says others are not caught |
| 1 | 18 | `planrecord.py:82-108` | a bare number fails `build map` and MAP-19 | `build map` rewrites `#123`, `PR 123` and wide dashes, then refuses only a bare number that is left | sentence rewritten |
| 2 | 20 | `selection.py:333-347` | board iteration source not stated | the live read overrides the snapshot's board iteration | sentence says so |
| 2 | 47 (MAP-20) | `mapcheck.py:20-22` | a stamp with a space | the stamp may have `T` between date and time | row names both forms |
| 2 | 12 | `workmap.py:463-466` | most direct dependents (edges, any owner) | counts one per edge, so a dependent with two edges counts twice | wording says so |
| 2 | 14 | `workmap.py:219-229, 230-232, 260-263` | blocking is the story before it in its lane | the start line names the lane predecessor only with no same-owner prerequisite; a `partial` edge adds a note and, across owners, a between-people check | sentence rewritten |
| 3 | 12 | `workmap.py:23-31, 103-113` | order by the listed values only | no Priority sorts after Low, no kind counts as `chore`, an unknown kind or size sorts last, no Complexity sorts after Complex | sentence added |
| 3 | 11 | `workmap.py:331-336` | a proposal exists for a task below `tasks.min_stories`, into the largest task | the largest task itself never gets a proposal | clause added |
| 3 | 43 (MAP-16) | `mapcheck.py:344` | size counts match the map | the `By size` line is found by a substring test, so extra text after the counts passes | clause added |

Fixes made from the notes part of the reads (each re-read at its code line):

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1n | 43 (MAP-16) | `mapcheck.py:346-356` | table rows match the map | only the row count is compared with the story count | row says the rows are counted, not compared |
| 1n | 44 (MAP-17) | `mapcheck.py:365-372` | a repository to link | a repository the config names | row says so |
| 1n | 49 (MAP-22) | `mapcheck.py:473-475` | the generated branch-role lines are the one allowed place | any `PLAN.md` line of the shape `- ... is ... (from ...)` is exempt | row names the shape |
| 1n | 46 (MAP-19) | `mapcheck.py:419` | repeats the render test | a problem whose context holds "dash" is dropped, so only the bare-number test remains | sentence says so |
| 1n | 65 (Stops) | `workmap.py:313-316` | only a cycle fails with no code | a task id two pairs would share also fails with exit 1 and no code | sentence added |
| 2n | 44 (MAP-17) | `mapcheck.py:374` | a text the build shortened is exempt | a fenced worker text ending in `...` before its closing sign is exempt too | row says so |
| 2n | 33 (MAP-6) | `mapcheck.py:133` | people in a between-people check are the exceptions | a plain substring test over the whole start text | row says so |
| 3n | 29 (MAP-2) | `mapcheck.py:59-67` | an `include` ruling exempts the issue | the exemption is from the iteration test only | row says so |

Left after the last read (notes, or a code question for the owner): MAP-3's parenthetical copies the code's own message wording; `E-ITER-OVERWRITE-REFUSED` reaches these verbs only after an earlier stop (`state.py:179-192`); `ruling add` checks an `assignee-remove` login against `ongoing.tsv` while `build map` and MAP-12 read `issues.tsv` (code question); MAP-19 drops any problem whose 25-character context holds the word "dash" (`mapcheck.py:419`, code question); MAP-4 would flag a self-edge that `lanes_for` ignores (code question).

## refs/select.md (Task 2)

Code read: `scripts/lib/selection.py` (all of it), `rulings.py`, `writeplan.py`, `state.py`, `snapshot.py`, the `select` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.

Verification rows owned: B4 (rule 3, an include skips rules 4 to 14, `selection.py:164-165`): held, fixed (the read then showed that rule 16 leaves an owner-added issue in, so only rule 15 can put it out). B6 (the approver's quoted words are also required when the approver records an approver-or-cited kind, `rulings.py:250-259`): held, fixed; `answer` is in the same list (`vocabulary.json:39-46`). MS-D13 (rules 15 and 16 act only on issues still in, `selection.py:237-238`): held, fixed. Sibling sentence of B13 at `select.md:39` ("the other is a ruled `assignee-remove`"): held, fixed: the Iteration of a `move` ruling and a ruled `assignee-remove` login are the two writes over a set value, and the Status is also written over `Backlog`, which the code counts as not set (`writeplan.py:4-7, 409`); a first fix of this task said three writes over a set value, and the task review showed that false against `writeplan.py:4-7`, so it was corrected. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 5, by read 2: 1, by read 3: 3 (three reads, the cap). All 9 held. Fixes made after read 3 have no read after them.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 15 (rule 3) | `selection.py:251-256` | only rules 15 and 16 can still put an include out | rule 16 leaves an `owner-added` issue in; only rule 15 can put it out | row says so |
| 1 | 27 (rule 15) | `selection.py:113-119` | the stricter of the config and the live read | an unknown or missing live read leaves the config value; a repository missing from the access map counts as none | clause added |
| 1 | 33 (guarantees) | `selection.py:270-274` | accounting: in plus out is all, no closed issue in, second pass equal | also every reason is in the closed list of its side | clause added |
| 1 | 19 (rule 7) | `selection.py:59-69, 299-319` | authors of the pull requests that close or name it | only those `ongoing.tsv` lists as `closes:` or `names:`, read from the current snapshot (none without one); a branch with no slash adds no login | clause added |
| 1 | 47 (Stops) | `iterplan.py:1534`, `state.py:179-192, 716-723`, `rulings.py:55` | `E-ITER-OVERWRITE-REFUSED`, `E-ITER-RULING-INVALID`, `E-ITER-RUN-LOCKED` are stops of `select` | `select` checks no file it writes, so the overwrite code appears only with an earlier stop; the ruling code is raised by `ruling add`; a missing `facts.json` is `E-ITER-RUN-NOT-FOUND` | sentence rewritten |
| 2 | 39 (rulings) | `vocabulary.json:382-411`, `state.py:410` | a `person` ruling is read by rule 15 | the kind is listed under wave 6 only, so it marks wave 6 stale and not wave 5 | clause added |
| 3 | 5 | `selection.py:353-358, 379-383`, `rulings.py:197-221` | card dependencies and `dependency` rulings are hard prerequisites | only a card's `hard-depends-on` token or a `dependency` ruling value of the form of a story key counts; another form is ignored without a message (the other sources are not filtered by form) | clause added |
| 3 | 39 (rulings) | `writeplan.py:488-490, 492-508, 556-558` | a `move` ruling writes the Iteration at `apply` | only when the Iteration write is on and the issue is open in the live read; a `board-add` row is planned first when the `board-add` write is on as well, as a re-read row when the issue is already on the board (`writeplan.py:488-508`) | clause added |
| 3 | 47 (Stops) | `iterplan.py:192-204, 391-393` | a run without `facts.json` is `E-ITER-RUN-NOT-FOUND` | a missing or unreadable `config.lock.json` and a missing run folder give it too (exit 2); a missing `--run` is `E-ITER-USAGE` | sentence rewritten |

Fixes made from the notes part of the reads (each re-read at its code line):

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1n | 15 (rule 3) | `selection.py:167-170` | "older iteration" and a list of skipped rules without carried over and the fit rule | rule 4 is any other iteration; rules 5 and 14 are skipped too | list completed |
| 1n | 5 | `selection.py:322-401` | the facts come from the cards, themes, link tables and a few files | also `keys.tsv`, `manifest.tsv`, `board.tsv`, `issues.tsv`, `parents.tsv`, `live/plan-facts.tsv` | list completed |
| 2n | 24, 25 (rules 12, 13) | `selection.py:100-110` | a question of the card | only a line of `open-questions` with exactly three parts separated by a bar counts | clause added to rule 12 |
| 2n | 28 (rule 16) | `selection.py:244-256` | the detail says it starts after the prerequisite | with several prerequisites the detail names the last in plain string order | clause added |
| 3n | 5 | `selection.py:353-378` | the link tables | `plan/buckets.md`, `plan/link-dependencies.tsv` and `blocked-by.tsv` | files named |

Left after the last read (notes, or a code question for the owner): the verb refuses with exit 1 and no `plan/selection.tsv`, but a record line and a receipt are still written (wording of "nothing written"); `ruling add` neither requires a cited source nor limits `dependency` to the session (`rulings.py:243-259`); a `person` ruling does not mark wave 5 stale although `select` reads it (`data/vocabulary.json:382-411`, code question M-4 for the owner); rule 5 and rule 3 return at once so later rules never run for them (the text states it for rule 3 only).

## refs/assign.md (Task 3)

Code read: `scripts/lib/assignment.py` (all of it), `rulings.py`, `selection.py` (`effective_access`, `writers`, `evidence_logins`, `pull_authors`, `latest`, `load_inputs`), `snapshot.py` (how assignees and branches are written), `config.py` (light profile), `state.py`, the `assign` verb of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.

Verification rows owned: B9 (the `dependency` tag counts any state but `closed`, a prerequisite with no state included, `assignment.py:67-71`): held, fixed. AL-D2 (rule 5 depends on pair order, `assignment.py:216-226`): held, fixed. AL-D3 (rule 6 ties break by theme name and count only selected stories, `assignment.py:233-235`): held, fixed. AL-D4 (a `theme-owner` ruling needs a key and an active person, `assignment.py:238-243`): held, fixed. Sibling sentence from the review of the plan (`assign.md:26, 59` omit the approver's quoted words for a `person` ruling, `rulings.py:255-259`): held, fixed. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 6, by read 2: 3, by read 3: 4 (three reads, the cap). All 13 held. Fixes made after read 3 have no read after them.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 27 (rule 2) | `selection.py:62-64, 309-316` | the evidence is read in that order, the first candidate login wins | the authors of several pull requests come sorted by login | clause added |
| 1 | 59 | `selection.py:131-148`, `rulings.py:160-166` | `select` puts the story out as `no-writer` when the named person cannot write | also when the person is not active or lacks a capability the card needs; the light profile is not tested | sentence rewritten |
| 1 | 55 | `assignment.py:202-207, 103-117` | fix the input with a `person` ruling | candidates never read a ruling, so a `person` ruling does not make anyone a candidate | remedy rewritten |
| 1 | 18 | `config.py:446-457`, `assignment.py:124-128` | the maximum number of stories "when one is set" | the config requires both light-profile maxima as integers | wording says the config requires both |
| 1 | 67 (Stops) | `iterplan.py:1537-1579`, `rulings.py:55` | `E-ITER-RULING-INVALID` is a stop of `assign` | raised by `ruling add` only | sentence rewritten |
| 1 | 67 (Stops) | `iterplan.py:253, 401-402`, `state.py:716-723` | `E-ITER-OVERWRITE-REFUSED` is a stop of `assign` | `assign` checks no file it writes and has no `--rebuild`; the code appears only with an earlier stop; `E-ITER-RUN-NOT-FOUND` and `E-ITER-USAGE` are not listed | sentence rewritten |
| 2 | 29 (rule 4) | `snapshot.py:62-63`, `assignment.py:159-162` | the first candidate already assigned on GitHub | the assignees are kept sorted, not in GitHub's order | clause added |
| 2 | 27 (rule 2) | `snapshot.py:436, 464, 478` | order of the groups only | the assignees and the matching branches are sorted too | clause added |
| 2 | 67 (Stops) | `iterplan.py:199-204, 647-653`, `state.py:111-112` | a missing run folder or `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | a missing `state.json` and a missing `facts.json` give it too | list completed |
| 3 | 67 (Stops) | `iterplan.py:199-204`, `config.py:90-102`, `iterplan.py:61-71` | an invalid `config.lock.json` is `E-ITER-RUN-NOT-FOUND` | one that is not valid JSON is; one that parses but fails the config rules is `E-ITER-CONFIG-INVALID` (exit 2); both are checked before wave 5 | sentence rewritten |
| 3 | 30 (rule 5) | `assignment.py:216-226` | a story with two placed partners of different owners follows the first pair whose owner is a candidate | the pairs are swept in file order and a story takes the first partner already placed when its pair is met | clause rewritten |
| 3 | 29, 27 (rules 4, 2) | `snapshot.py:62-63, 434-436`, `selection.py:309-316` | alphabetical order of login | plain sorted order (upper case before lower case); branches by full branch name | clause rewritten |
| 3 | 27 (rule 2) | `selection.py:299-319` | where the authors come from not stated | read from the current snapshot (none without one); login matching ignores case | clause added |

Fixes made from the notes part of the reads (each re-read at its code line):

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1n | 55 | `iterplan.py:1556-1557` | the message names the first story | the result line gives `first` and the count; the message holds no key | wording says the result line |
| 1n | 10 | `assignment.py:298-300, 324-327` | the receipt lists such owner and repository pairs | only for the owner a story was finally given | clause added |
| 1n | 59 | `rulings.py:167-171` | a `theme-owner` ruling names a theme | the key is only checked as non-empty; a name no theme has is ignored by `assign` | sentence added |
| 2n | 16 | `selection.py:353-383` | a hard prerequisite of the story | the sources are those of `refs/select.md` | pointer added |
| 3n | 3 | `iterplan.py:1549-1562` | `assign` writes `plan/assignment.tsv` and `plan/themes.tsv` | on `E-ITER-NO-OWNER` it returns before either write | sentence says both are written only when every story has a candidate |

Left after the last read (notes, or a code question for the owner): the `permission` light tag never changes a result because any gate other than `none` already fails the light profile (`assignment.py:83-84, 96-99`); `LIGHT_TAGS` in `assignment.py:20-22` is defined and not used; `assignment.py:128` handles a null `max_stories` that the config refuses; G7 appears in `SKILL.md` and the ref with no code behind the name.

## refs/dependencies.md (Task 4)

Code read: `scripts/lib/themes.py` (`parse_dependencies`, `find_cycle`, `check_text`), `selection.py` (hard-edge loading, rule 16), `workmap.py` (`load_inputs`, `lanes_for`, `start_info`), `live.py` (`planned_keys`, `projection`, `drift`, `read`, `write`), the `check buckets`, `build map` and `live` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.

Verification rows owned: B10 (a `merge-scope` pair orders two stories only when that closes no cycle, otherwise it is skipped, `workmap.py:148-160`): held, fixed. AL-D9 (the drift compares every plan-facts column except `evidence`, not only open blockers, `live.py:32, 125-145`): held, fixed. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 6, by read 2: 0 (two reads; the last found none that matters). All 6 of read 1 held.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 35 | `themes.py:290-291, 300-304` | a line that does not parse or names an unknown key fails | a story that waits for itself also fails (`a story cannot wait for itself`) and, for a kind of the cycle check, gives `E-ITER-CYCLE` | sentence added |
| 1 | 38 | `workmap.py:619-621, 634-667, 207-209` | each edge adds a note, a wait or a start line | the map keeps one edge per story, prerequisite and kind; the first source read wins and a later copy loses its scope, condition and evidence; two `after-state` lines keep the first | sentence added |
| 1 | 38 | `workmap.py:244-259` | an edge to another owner becomes a start check "between people" | a `merge-scope` pair between two owners adds that check for the later story only | sentence added |
| 1 | 39 | `live.py:39-58` | `live` reads each planned story | it reads the stories of `plan/map.json` (or the selected rows without a map), every open issue assigned to a login whose person has left, and every key a `move` ruling sends to another iteration | list added |
| 1 | 39 | `live.py:246, 255-263`, `iterplan.py:1759-1777` | a change is reported once | an issue opened since the snapshot is reported on every `live` until a new snapshot is pulled, because a live read does not update `keys.tsv` | sentence rewritten |
| 1 | 39 | `live.py:246, 259` | an issue has opened since the snapshot | only an issue of a repository in scope | clause added |

Fixes made from the notes part of read 1: none; the notes concern wording that changes no condition, or detail that `refs/map.md` states.

Left after the last read (notes only): the spacing around the bar in a dependency line is not enforced (the code splits on a bare bar and strips); the cycle message lists every story the lane build could not place, not only the cycle members (`workmap.py:190`); `check buckets` stops at once when the Themes section has no theme block, so the dependency checks do not run then (`themes.py:212-213`); `live` also writes the full read files and fails with exit 1 when `keys.tsv` or a plan file is missing (`iterplan.py:1731-1742`), and `--require-fresh` exits 4 with `E-ITER-LIVE-STALE`.

## refs/themes.md (Task 5)

Code read: `scripts/lib/themes.py` (`check_file`, `check_text`, `parse_themes`, `parse_dependencies`, `find_cycle`, `stub_text`), `cards.py` (`batch_state`, `flip_when_quiet`), `workers.py` (the byte-for-byte flip check), `state.py` (`check_overwrite`, `quiet_status`, `ends_3`), `config.py` (feature ids and listed themes), `rulings.py` (`feature` ruling), the `prepare merge` and `check buckets` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`.

Verification rows owned: B11 (what `check buckets` refuses and the quiet and deadline rule): held, fixed. AL-D10 (the theme and dependency rules the checker applies that the ref left out): held, fixed. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 4, by read 2: 4, by read 3: 2 (three reads, the most allowed; read 3 found two Medium items, both fixed, and no Blocking one). All 10 held. The per-read split of the first eight is by change group below, because I wrote this section after the fact and did not keep each read's own numbering.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 or 2 | 5 | `iterplan.py:401-403, 1118-1131`, `state.py:640-659` | `prepare merge` refuses until wave 2 has ended, then the overwrite check | the overwrite check runs first (exit 4), and only for a worker record that is `started` or `filled` | order and exit code added |
| 1 or 2 | 6 | `themes.py:310-320`, `cards.py:356-364`, `workers.py:435-462` | `check buckets` flips after quiet time | it refuses when the file is missing, a fill marker is left, no stub was recorded, or the text outside the markers changed (the first-line flip is the one allowed change) | refusal list added |
| 1 or 2 | 6 | `state.py:754-762`, `cards.py:436-451` | flips only after quiet | it exits 1 while the file is changing (`quiet_seconds`) and when the file is unchanged since the worker started for `worker_deadline_minutes`; a foreign `Status: complete` is put back to `Status: incomplete` | quiet, deadline and reset rules added |
| 1 or 2 | 10 | `themes.py:211-213, 228-236, 117-127` | every issue in exactly one theme, as a row with a rank | at least one `### Theme:` block; a key in two themes or in none fails; the same key twice in one theme fails; rank has no leading zero; the row starts with `- ` and has exactly three parts | clauses added |
| 1 or 2 | 11 | `themes.py:111, 114, 263-266` | one `feature` and one `feature_reason` | also at most one `evidence` line (a second line of any of the three fails) | clause added |
| 1 or 2 | 12 | `themes.py:254-262, 267-270` | a listed theme is never in another feature; a theme in `other` has reason `none` | a listed theme keeps reason `listed`; `listed` is refused for an unlisted theme; a theme is in `other` exactly when its reason is `none` | sentence rewritten |
| 1 or 2 | 14 | `themes.py:174-201, 288-289, 321-329` | there is no cycle; keys of this run | keys of the form of a story key that the snapshot knows (`manifest.tsv`, `keys.tsv`, `known.tsv`); the cycle check covers `hard`, `partial`, `completion` and `planned-order` only, so a loop of `conditional` or `after-state` lines passes | two clauses added |
| 1 or 2 | 16 | `iterplan.py:1194-1199`, `state.py:500-529` | a failed check prints each problem | it prints `problems`, `first` and `code`; the full list is in the `errors` of the receipt | sentence rewritten |
| 3 | 5 | `iterplan.py:1130-1131`, `state.py:640-659` | `--rebuild` backs the file up and resets the wave 3 worker records | only the backup depends on `--rebuild`; the reset runs whenever any wave 3 worker record exists, in any state | clause rewritten |
| 3 | 6 | `cards.py:436-443`, `iterplan.py:1193-1200` | a foreign `Status: complete` is put back to `Status: incomplete` | only on a call where every content check passed; a failed content check leaves the first line alone | clause added |

Fixes made from the notes part of read 3: the garbled deadline clause ("`worker_deadline_minutes` of the same file have passed") now says the file has not changed since the worker started and the deadline has passed since the worker started.

Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the duplicate-line sentence now says a second line fails only when the first held text (`themes.py:114`), and a sentence says a waiting or reset call prints `waiting`, `why` and `file`. The QA reviewer's note that the first eight rows carry "1 or 2" instead of one read number stands: the split was not kept.

Left after the last read (notes only): an indented `- ` line in `## Dependencies` is skipped silently; an `after-state` line with an empty field reports "does not parse" (an edge line with five parts and an empty evidence field gives the evidence message); any theme name ending in `/<digits>` counts as a part and parts share one feature and reason even when no theme was split (`themes.py:271-275`); when no theme block exists the single problem is reported and the dependency checks do not run; the wait and reset failures of `check buckets` print `waiting`, `why` and `file` instead of `problems` and `first` (`iterplan.py:1202-1209`).

## refs/links.md (Task 6)

Code read: `scripts/lib/links.py` (`candidate_pairs`, `make_slices`, `title_words`, `PATH`, `IDENT`, `GATE_DECIDES`, `parse_report`, `parse_adjustment`, `check_slices`, `check_pair`, `plan_rows`, `apply_links`, `repeat_safe`), `cards.py` (`BODY_CHARS`, `COMMENT_CHARS`, `batch_state`, `flip_when_quiet`), `workers.py`, `state.py` (`check_overwrite`, `worker_started`, `ends_4`), `qa.py` (`_qa_round`, `candidate_parts`, `run_reads`), `review.py`, `intake.py` (`check_review_engine`), the `pairs`, `check links`, `apply links`, `prepare qa` and `worker` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/thresholds.json`, `data/error-codes.json`.

Verification rows owned: B8 (`E-ITER-NO-REVIEW-ENGINE` is raised only at intake, wave 0, never in wave 4): held, fixed. AL-D13 (the candidate-pair signals, their cuts and the slice rule) and AL-D14 (the report failure modes, the gate-word pattern, the no-pairs behaviour and the preflight order): held, fixed. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 5, by read 2: 5, by read 3: 0 (three reads). All 10 held.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 5 | `links.py:89-103`, `cards.py:25-26, 73, 117` | a pair is a candidate when the issues mention each other | the signal reads the body and the comments only (not the title), each cut at `BODY_CHARS` and `COMMENT_CHARS`; a key or `#<number>` past the cut is not seen; `#<number>` counts only for the same repository | signal list rewritten |
| 1 | 7 | `links.py:325-332` | a report fails when its blocks do not match | an ISSUE-block mismatch does not skip the pair judging, a PAIR-block mismatch does | parenthesis added |
| 1 | 11 | `links.py:31-35` | the gate words need a verb close to them | the verbs match as word prefixes (settle, setup and clearly count), the noun is a whole word, the stretch holds no full stop or semicolon, and a second branch takes the noun followed by a participle | sentence rewritten |
| 1 | 8 | `iterplan.py:1387-1388, 1443-1449` | `apply links` writes five files | with no pair `check links` and `apply links` write none of the five, `plan/questions.tsv` included | sentence added |
| 1 | 5 | `iterplan.py:1265-1277` | the preflight runs, then the stubs are written | with no pair the preflight is skipped; with a pair it runs before any write and its failure is `E-ITER-WORKER-STALLED` (exit 4) | order added |
| 2 | 5 | `links.py:28` | they name the same file path | the pattern needs a path not preceded by a slash, dot, hyphen or word character, so an absolute path and the path in a URL are not seen, and `./src/a.py` is not `src/a.py` | clause rewritten |
| 2 | 5 | `iterplan.py:1280-1281, 1963-1964`, `state.py:640-659` | a stub a worker started is refused unless `--rebuild` | only a worker row that is `started` or `filled` refuses; a links review round abandons the wave 4 rows, so a later `pairs` overwrites the filled reports | clause added |
| 2 | 7 | `links.py:311`, `cards.py:356-364`, `iterplan.py:1963-1965` | the recorded stub is the one the driver wrote | after a review round the wave 4 snapshot holds the filled, flipped report, so a later edit fails the check | parenthesis added |
| 2 | 7 | `links.py:219-221, 229-251` | the adjustment forms with `<text>` | a continuation line makes an adjustment fail the full-line match | clause added |
| 2 | 19 | `qa.py:567-597`, `gh.py:289-315` | the stops list | `prepare qa` also stops with `E-ITER-GH-READ` (exit 3) after three failed live reads | stop added |

Fixes made from the notes part of read 2: the title-word clause now says four or more letters or digits, not all digits; the identifier clause now names its character set; "nothing is written" after a failed preflight now says no plan file is written (a record line and a receipt are still written).

Fixes made after the QA review of this task (not one of the three independent reads; no independent read followed them): the gate sentence now says the verb comes before the noun in the first branch and that the participle branch has the same kind of short stretch (`links.py:33-34`); a sentence says `pairs` itself marks any wave 4 worker record that is `started` or `filled` abandoned whenever one exists (`iterplan.py:1282-1283`); a sentence gives the `waiting`, `why` and `file` output and the deadline rule of the flip (`iterplan.py:1410-1421`, `state.py:754-759`); the one-line adjustment sentence says an indented continuation line after text fails and that text on an indented line after the form's colon passes (`links.py:219-220, 233`); a phrase pins the dry run's "writes no plan file". The "left" note about the adjustment is therefore replaced by the text.

Left after the last read (notes only): an unindented line after the field label `adjustment:` is not joined to it (`links.py:219`); the gate-word window is 40 characters in both branches; `#<number>` is not seen after a word character, slash or another `#`; the path extension is one to six letters or digits; `pairs --new` exits 2 as not built; `apply links` first reruns the full `check links` content check; a wave 4 rerun goes stale when `cards/batch-*.md`, `plan/buckets.md` or `plan/theme-additions/*` change; worker-filled report lines are cut by the worker text cap and the gate-word test sees only the cut text; the gate label "G4 links and G5 synthesis review" is the label of `SKILL.md:94` (the `ledger_gate` docstring names G5 and G10).

## refs/review.md (Task 7)

Code read: `scripts/lib/qa.py`, `scripts/lib/review.py`, `scripts/lib/brief.py` (`parse_line`), `rulings.py`, `workers.py`, `state.py` (`ends_4`, `ends_9`, `check_overwrite`), `apply.py` (`check_approved`), `data/qa-reads.json`, `data/vocabulary.json`, `data/error-codes.json`, the `prepare qa`, `check qa`, `brief`, `ruling approve` and `worker` verbs of `scripts/iterplan.py`, and the engine commands under `src/superclaude/cli/review/` (`merge`, `ledger revise`, `defer`, `verdict`).

Verification rows owned: B7 (the `check qa` refusal list at `review.md:10`, `review.py:38-196`, `iterplan.py:2025-2052`): held, fixed. AL-D25 (a member that cannot be read back counts as unreadable), AL-D26 (`accept-findings` takes `<target>:<id>` and needs the target's state `escalate`) and AL-D27 (the cap also trips on ESCALATE and the plan cap check runs first): held, fixed.

Disagreements reported by read 1: 7, by read 2: 1, by read 3: 1 (three reads). All 9 held.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 7 | `iterplan.py:1896-1911`, `qa.py:144-180` | `prepare qa` for `links` needs every link report complete and `link-dependencies.tsv` | it also refuses (exit 1) when there are no link reports at all | clause added |
| 1 | 10 | `review.py:32, 209-222` and the `check qa` verb | `check qa` refuses a report that fails its checks | the full refusal list: no round, missing stub or candidate, changed loop hash, fill marker, heading, block, JSON, id, severity, `blocking`, category, claim, anchors, `prior` lines, hashes, first line | list added |
| 1 | 13 | `review.py:246-256` | a member whose report cannot be read back counts as unreadable | a category outside the four counts as unreadable too | clause added |
| 1 | 19 | `iterplan.py:2143-2164, 2242-2308`, `review.py:399-411` | `brief` and `ruling approve` raise `E-ITER-REVIEW-CAP` after their earlier checks | the earlier checks of `ruling approve` are the approver, relayed name, `--at` time, line format, run, plan code and token checks; after the cap check both refuse with `E-ITER-REVIEW-STALE` unless the plan review is `pass`, `accepted-at-cap` or `escalate` with open Decision rows (and, for `ruling approve`, every open row named) | refusals and order added |
| 1 | 19 | `iterplan.py:2300-2308` | every open Decision row must be named | only for a plan review in state `escalate`; a review in `pass` or `accepted-at-cap` needs no token | sentence rewritten |
| 1 | 23 | `state.py:846-847`, `review.py:323-326` | wave 9 ends on PASS, or when the wait was answered | it ends on state `pass` or `accepted-at-cap`; an answered wait alone ends nothing | sentence rewritten |
| 1 | 7 | `iterplan.py:1912-1916` | the guard preflight was not mentioned for `prepare qa` | it runs after the candidate parts exist: a failure is `E-ITER-WORKER-STALLED` (exit 4), then the overwrite check runs | clause added |
| 2 | 19 | `iterplan.py:2152-2158, 2144, 2294`, `review.py:312-315` | `E-ITER-REVIEW-STALE` also when the plan review is blocked | a blocked review always gives `E-ITER-REVIEW-CAP` first, so the case never reaches the stale refusal | clause removed, sentence added |
| 3 | 19 | `review.py:312-319`, `iterplan.py:2147-2164, 2295-2308` | the plan review "went stale" refusal covers the cap case | the staleness test runs only when the last verdict is PASS; at the cap only the plan code and `plan-writes` checks catch a later change | clause added |

Fixes made after the QA review of this task (a model review that is not one of the three independent reads): the three length numbers of the `check qa` list (id, claim and anchor length) are replaced by what `check_finding` allows, because the plan forbids a size number as a limit; the not-valid-JSON clause has its own pinned phrase; the findings heading is stated as any level and any letter case; the row-ownership sentence above was wrong and is corrected. The review engine's round cap (three rounds, `CAP` in the engine, `cap_reviews` in a ledger) is kept as written: it is a count of review rounds the user's own rule sets, not a size of the plan. This is listed in the result file as a point for Clay to confirm.

Fixes made from the notes part of read 3: the end condition of wave 4 now names the states `pass` and `accepted-at-cap`. Read 2 notes (the exact-line format check of `ruling approve`) were added to the list of earlier checks.

Fixes made after the second and third QA reviews of this task (not independent reads; no independent read followed them): the stub-hash refusal now says a missing hash fails too, the order prefix of the `prepare qa` preflight sentence has its own phrase, the defer step is its own sentence that starts once the approval is recorded, the not-valid-JSON clause has its own phrase, and the findings heading is stated as any level and any letter case. The design files (`docs/designs/sc-iteration-plan.md:615, 782`) say the cap trips on ESCALATE "with rows still blocking"; the code trips on ESCALATE alone (`qa.py:125`). That is looser than the ref and is handled with the design copies in Task 15.

Left after the last read (notes only): `refuse_while_blocking` runs in every loop state and also counts strict rows of the links review and rows whose status is `resolved_check` or `deferred`; `plan_stale` also fires when no `plan-writes` receipt with status ok exists; the `DECISION NEEDED` line of the cap lists rows in status `open`, `regressed` or `resolved_check`; `brief` also refuses with exit 1 when there is no map.

## refs/cards.md (Task 8)

Code read: `scripts/lib/cards.py` (all), `scripts/lib/workers.py` (all), `scripts/lib/state.py` (`quiet_status`, `check_overwrite`, `worker_started`, `check_install`, `refuse_if_stopped`, `hold`, `take_over`, `ends_2`), the `prepare`, `check cards` and `worker` verbs of `scripts/iterplan.py`, `data/thresholds.json`, `data/vocabulary.json`, `data/error-codes.json`, `templates/card-file.md`, `templates/prompts/prompt-card.md`.

Verification rows owned: the table U rows for this ref (the copied quiet-time number, the scope of "only other keys", the extra `check cards` refusals, the batching rule, the replacement id pattern and the extra preflight causes): all held and fixed. No table B row names this ref. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 3, by read 2: 0 (two reads; the last found none that matters). All 3 of read 1 held. The first edit pass (before read 1) made the changes of the pre-read list: the copied number `90 seconds` is gone (the text names `quiet_seconds`); the `check cards` order and every card refusal were written out; the batching rule, the overwrite order, the replacement rules and the end-check order were added.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 5, 7, 9 | `workers.py:419-429`, `iterplan.py:1030-1040, 1054-1068`, `state.py:640-659` | a stub "a worker started" is refused, and the deadline runs from "the worker started" | the row is `started` from the moment `prepare` registers the worker, so a second plain `prepare` is refused at once and the deadline clock starts at registration; a stub whose workers are all `abandoned` or `replaced` is overwritten without `--rebuild` | three sentences rewritten |
| 1 | 7 | `cards.py:303-311` | a gate other than `none` must carry its text | the word before the colon must also be a word of `card_gate_kinds` | clause added |
| 1 | 5 | `cards.py:25-26, 62-75, 117` | `prepare` reads the issue and its comments | the body and the comments are cut at fixed lengths; a worker never sees the rest and `check cards` does not check that a linked comment exists | clause added |

Fixes made from the notes part of read 1: `open-questions` may be `none` and the leading dash is optional; the machine lines only have to be present; the end check stops the wave, and only the installed-file stop marks the run stopped; a restart after `--take-over` does not use up the one replacement; a stub already replaced once is refused with `E-ITER-WORKER-STALLED` (exit 4), not exit 2. From read 2 (an observation, not a disagreement): with no open in-scope issue no `manifest.tsv` exists, so wave 2 never ends; a sentence says so.

Fixes made after the QA review of this task (a model review that is not one of the independent reads): the replacement id rule now says the id is also limited in length (by `register_worker`, no number copied); the preflight list now holds the front matter that is not wrapped by `---` lines, the missing `hooks` key and the copy that cannot be read; the deadline sentence now says the clock starts at the current worker's registration (`prepare` or a replacement) and that a stub with no `started` or `filled` row has none; four added conditions got their own phrases (the overlap item form, the question kind, the group order, the first-line flip). No independent read followed these fixes; the second QA review of the task read them and found no disagreement.

Left after the last read (notes only): the first failing worker reported by the end check is the guard-log fault when a worker has both faults; every worker line is cut by the worker text cap and the characters backtick, angle bracket and square bracket are replaced when a filled file is parsed; `why` names the reset only when the first waiting file is the reset one.

## refs/intake.md (Task 9)

Code read: `scripts/lib/intake.py` (all), `scripts/lib/config.py` (`load`, `validate`, the amend lists), `scripts/lib/branches.py`, `scripts/lib/gh.py` (`auth_status`), `scripts/lib/rulings.py` (`add`, the `branch-role` check), `scripts/lib/state.py` (`create_run`, `open_run`, `tighten`, `hold`, `refuse_if_stopped`, `ends_0`), `scripts/lib/closeout.py` (`NO_BLOCK`, `WAIT_CODES`, `prints_block`), the `intake`, `status` and `ruling add` verbs of `scripts/iterplan.py`, `data/vocabulary.json`, `data/error-codes.json`.

Verification rows owned: B14 (intake prints no result block, `status --stop <code>` does; with `--run` a `--config` on the command line wins): held, fixed. IA-D27 to D32 (the config refusals, the approver rule results, the watcher-ready conditions, a malformed identity file, umask and run folder permissions, `intake --run` re-reading everything): held, fixed. IA-D37 (a relative `run_root` is taken from the folder the command runs in): held, fixed. M10 (the default run root sentence was pinned by no test): a phrase now pins it with its neighbours. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 6 | `intake.py:53-59`, `gh.py:353-358` | `gh` is signed in "with the scopes this skill needs" | only `gh auth status` is run; no scope is read, and the same code covers `gh` missing or timing out | sentence rewritten |

Fixes made from the notes part of read 1: the per-repository order (unreadable, owner, rename, node id, then the fork parent after the loop); the `DECISION NEEDED:` line names every open repository and role; `E-ITER-OVERWRITE-REFUSED` joined the stop list (`intake --run` on a stopped run).

Fixes made after read 2, from the QA reviews of this task (not independent reads; no independent read followed them): the unique-id wording says repository key, person id or login; the amend sentence says adding or removing a repository entry is refused too; a sentence says `intake --run` reads every live fact again and rewrites `facts.json`; eleven added conditions got their own phrases (the line 5 refusals, the Status, Approved and `yes` clauses, the permission tightening, the pointer and exit-4 parentheses, the unresolved-name rule and the `--run` out clause).

Fixes made after the last QA review (not independent reads; no independent read followed them): the `yes` clause of the approver rule now says the writer account must be a user; `E-ITER-USAGE` is described as `--amend` without `--run` or any other argument the parser refuses; both have a phrase.

Left after the last read (notes only): a non-user writer account gives approver rule `no` before any list is read, even when its id is on a list; the writer's own access comes from the repository's `push` flag and a failed access read of another person is recorded as `unknown` and not as a difference; the milestones and the organization issue fields are also read (a failure is `E-ITER-GH-READ`); a failed read of the approver directory listing stops with `E-ITER-GH-READ` and is not `unknown`; an empty `branches` object beside an identity file is accepted; `E-ITER-RUN-LOCKED` also arises from another session's lock; `--run` without `--config` falls back to the install default when the run has no `facts.json`; a failing `intake --run` prints no `dir=`.

## refs/snapshot.md (Task 10)

Code read: `scripts/lib/snapshot.py` (`pull`, `write_pull`, `read_open_issues`, `read_pulls`, `live_open_count`, `read_board`, `read_blocked_by`, `board_rows`, `ongoing_rows`, `carryover_rows`, `pr_link`, `branch_matches`, `read_branches`, `closeout_note`), `scripts/iterplan.py` (`_pull`, `_carryover`, `_ongoing`, `_no_snapshot`, `_main`), `scripts/lib/state.py` (`ends_1`, `hold`, `refuse_if_stopped`), `scripts/lib/gh.py`, `scripts/lib/keys.py`, `scripts/lib/intake.py` (`pick_iteration`), `scripts/lib/tables.py`, `data/tsv-schemas.json`, `data/error-codes.json`.

Verification rows owned: none (no row of table B or U names this ref). The task asked for an independent read and for the three codes the reader needs (`E-ITER-RUN-LOCKED`, `E-ITER-RUN-NOT-FOUND`, `E-ITER-OVERWRITE-REFUSED`); the ref already lists all three.

Disagreements reported by read 1: 0 (one read; it listed six notes and counted none). The QA review of this task then found two of those notes to be disagreements that matter (the reader's own rule: a rule sentence that omits or widens an enforced condition), so they were fixed. Two further independent reads followed: read 2 reported 2 and read 3 reported 2 (three reads in all, the cap); all 6 held and were fixed. Fixes after read 3 have no read after them.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| QA after read 1 | 7 | `snapshot.py:409-424` | a pull request's head branch counts when it holds the branch pattern with the number | the same rule as for remote branches: the number is followed by `-` or the end of the name | clause and example added |
| QA after read 1 | 19 | `snapshot.py:171-192` | a board item whose field values spill onto a second page gives `E-ITER-GH-READ` | only an issue of a configured repository is checked; pull request items and items of other repositories are skipped first | sentence rewritten |
| read 2 (2 found) | 7 and 6 | `snapshot.py:449, 537-543` | a pull request of the snapshot counts for `ongoing`; `needs_route` is yes when a merged pull request names the issue | only pull requests of the issue's own repository count; `needs_route` also counts a closing word and a head-branch match | two sentences rewritten |
| read 3 (2 found) | 15 | `state.py:536-541, 782-789`, `iterplan.py:281-306` | the latest `pull` receipt decides the end check | the latest receipt that carries wave 1 decides; a pull that stopped with exit 3 or 4 carries no wave | clause added |
| read 3 | 19 | `iterplan.py:190-204, 393, 647-653`, `state.py:111-112` | `E-ITER-RUN-NOT-FOUND` means no `facts.json` | also a `--run` folder that is not a run and an unreadable `config.lock.json` | sentence rewritten |

Fixes made after the last QA review (not independent reads): the `E-ITER-GH-READ` clause names the blocked-by read as the exception (recorded as `unknown`, the run goes on), with a phrase.

Left after the last read (notes only): a blocker read that fails after three tries is recorded as `unknown` and does not stop the run; `E-ITER-RUN-NOT-FOUND` also arises from a missing run folder or `state.json` and from a missing `config.lock.json`; a key table or schema refusal in `pull` prints as `E-ITER-USAGE` with exit 1; `carryover` also gives `E-ITER-SNAPSHOT-COUNT` when `board.tsv` is missing.

## refs/approve.md (Task 12)

Code read: `scripts/iterplan.py` (`_live`, `_plan_writes`, `_brief`, `_ruling_approve`, `_approve`), `scripts/lib/live.py`, `scripts/lib/writeplan.py`, `scripts/lib/brief.py`, `scripts/lib/review.py` (`loop_state`, `blocking_rows`, `refuse_while_blocking`, `open_decision_rows`, `acceptance_problems`), `scripts/lib/qa.py` (`plan_stale`), `scripts/lib/rulings.py`, `scripts/lib/state.py` (`plan_inputs`, `ends_10`), `data/release-pieces.json`, `data/thresholds.json`, `data/error-codes.json`, `data/vocabulary.json`, `templates/build/approval-brief.md`.

Verification rows owned: B2 (the `E-ITER-REVIEW-CAP` wait also counts an unreadable row, `review.py:23-28, 233-268`): held, fixed. B15 (the `E-ITER-LIVE-DRIFT` line carries the count and the first difference only; the full list is in the receipt and `live/<stamp>.json`, `iterplan.py:1770-1780`): held, fixed. IA-D40, the part for `approve.md:10` (links review rows also count at the cap): held, fixed (the `handoffs.md` part is in Task 13).

Disagreements reported by read 1: 0 (one read; it found none that matters). The first edit pass (before read 1) made the changes of the rows above, as the rows of this table (the text line is the line of the ref before the fix):

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| before read 1 (B2) | 10 | `review.py:23-28, 233-268` | the cap wait needs an unresolved `safety`, `data-loss` or `missing-requirement` row | an unreadable row counts too (the strictest kind) | `unreadable` added |
| before read 1 (B15) | 7 | `iterplan.py:1770-1780` | the message lists each difference | the printed line carries the count and the first one; the full list is in the receipt and `live/<stamp>.json` | sentence rewritten |
| before read 1 (IA-D40) | 10 | `review.py:390-411` | the plan review rows | the links review rows count too, in any status but `resolved` | clause added |

Fixes made after the QA review of this task (not an independent read): step 4 now says the first refusal is a stale live read or a stale write plan and lists the four causes of the second (`qa.py:62-81`).

Fixes made from the notes part of read 1: the comparison of `apply-plan.tsv` with a fresh plan is stated after the review checks (it comes last in `brief`); a changed map also changes the plan code, so an old line gets `E-ITER-APPROVAL-STALE` first.

Left after the last read (notes only): a story that is already approved, or whose approval cannot be read, is never counted or deferred by the trigger-label cap although it lacks the label (the next bullet says such a story gets no label row).

## refs/handoffs.md (Task 13)

Code read: `scripts/iterplan.py` (`not_built`, `_loose`, `_main`, `_finish`, `_prepare_qa`, `_check_qa`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `has_unbuilt_line`, `ends_8`, `plan_inputs`, `_files_under`, `_fenced_body`, `next_wave`), `scripts/lib/closeout.py` (`escalations`, `unbuilt_waves`, `outcome_of`, `close`), `scripts/lib/intake.py` (`record_stub`, `ensure_unbuilt_lines`), `scripts/lib/qa.py` (`unbuilt_message`), `scripts/lib/brief.py` (the launch route lines), `data/vocabulary.json`, `data/qa-reads.json`.

Verification rows owned: IA-D40, the part for `handoffs.md:9` (any file already under `handoff/` joins the plan hash): held, fixed.

Disagreements reported by read 1: 1, by read 2: 0 (the one read of the earlier session that covered the three refs together, so it was not a per-ref read), by read 3: 2 (a new agent that read this file alone). Three reads, the cap. All 3 held. Text lines are the lines of the ref before the fix of that read.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| before read 1 (IA-D40) | 9 | `state.py:334-368` | the fenced bodies of its files join the hash when this wave is built | they join it now: any file under `handoff/` changes the plan code, and no verb makes one | sentence rewritten |
| 1 | 7 | `iterplan.py:1876-1879, 2013-2016, 390-400` | `prepare qa --target handoffs` and `check qa --target handoffs` "also" print the not-built line and exit 2 | only with a `--run` this session holds (no `--run`: `E-ITER-USAGE`; another session's run: `E-ITER-RUN-LOCKED`); they add a record line and a receipt and never the wave 8 line | clause added |
| 3 | 7 | `state.py:179-192, 716-723`, `iterplan.py:330-336, 399` | a run "this session holds" gets the line or the not-built line | a stopped run is refused too: `build handoffs` and `check handoffs` skip it with no line; `prepare qa` and `check qa` give the code of the stop with exit 4 and no not-built line, record line or receipt | clause added |
| 3 | 7 | `state.py:109-112, 181-185`, `iterplan.py:388, 1855-1859` | the refusals of `prepare qa` and `check qa` are no `--run` and another session's run | also a `--run` that is not a run (`E-ITER-RUN-NOT-FOUND`, exit 2), a run with no lock (`E-ITER-RUN-LOCKED`, exit 4) and no `--target` (`E-ITER-USAGE`) | list widened |

Fixes made after the QA review of this task (a model review that is not one of the independent reads; no independent read followed them): the fence rule of line 9 now says the hashed lines run from after a `BUILT-START` line to the next `BUILT-END` line or to the end of the file when none follows (`state.py:238-247`); the one combined ledger section for the three refs was split into three, as the task asks.

Left after the last read (notes only): `build handoffs` and `check handoffs` change permission bits under the run folder (`open_run` calls `tighten`) although the text says they write nothing; the plan files named on line 9 do not list `plan/map.json`; a `.tmp-` name is tested on the file's own name only; whether every story always has an `apply-plan.tsv` row, which the launch route list depends on, was not traced.

## refs/publish.md (Task 13)

Code read: `scripts/iterplan.py` (`not_built`, `_main`, `_finish`, `_status`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `has_unbuilt_line`, `ends_12`, `ends_13`, `plan_inputs`, `next_wave`), `scripts/lib/closeout.py` (`escalations`, `unbuilt_waves`, `outcome_of`, `values_for`, `close`, `published`), `scripts/lib/intake.py` (`record_stub`, `ensure_unbuilt_lines`), `scripts/lib/config.py` (`publish_skill`, `publish_monitor`), `scripts/lib/brief.py` (the `no-publish` word), `data/vocabulary.json`.

Verification rows owned: none (no row of table B or U names this ref).

Disagreements reported by read 1: 1, by read 2: 0 (the combined read of the three refs), by read 3: 3 (a new agent that read this file alone). Three reads, the cap. All 4 held (the one of read 1 held in part). Text lines are the lines of the ref before the fix of that read.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 11 | `closeout.py:102-103, 250-261`, `iterplan.py:320-338` | wave 13 reports `partial` with the sentence `wave 12 is not built` | held in part: the reader's case (no `publish-prep` call, no record line) does not arise, because `intake` writes the line into every run; two sentences now say so, and that a stopped run reports `stopped` with no escalation | two clauses added |
| 3 | 7 | `iterplan.py:332-335`, `state.py:179-192` | `publish-prep` appends the line to a run this session holds | a stopped run is refused and no line is added | clause added |
| 3 | 11 | `closeout.py:227, 250-261`, `state.py:596-604` | wave 13 reports `partial` with `wave 12 is not built` while the run is not stopped | only once `record.md` holds the wave 12 line; without it no escalation is listed and a run with nothing else pending reports `complete` | sentence begins "Once `record.md` holds the wave 12 line" |
| 3 | 10 | `brief.py:478, 496-497`, `iterplan.py:2336` | the publish step runs only after the person answers that the session should publish | the approval line may end with `no-publish`, recorded as `no_publish` (`yes`, else `no`); nothing reads it in this version; no answer step is in the code | sentence replaced by what the code shows and "not stated in this version" |

Left after the last read (notes only): `publish-prep` changes permission bits under the run folder; `intake --run` adds the line only for the session that holds the lock and after the live reads pass, and also adds the wave 8 line; a skill name starts with a lower-case letter and holds lower-case letters, digits and hyphens, with a length limit, and its default is `pr-submit`; nothing in the code counts waits, so "the fourth wait" cannot be checked. A run whose `record.md` lacks the wave 12 line can report `complete` while wave 12 never ended; this is listed as an open question for the design owner in the result file.

## refs/refresh.md (Task 13)

Code read: `scripts/iterplan.py` (`not_built`, `_main`, `_finish`, `_prepare_qa`, `_check_qa`, `_live`, `_status`, the `pull` verb with `--refresh`, the `pairs` verb with `--new`, `worker --take-over`, the `register` calls), `scripts/lib/state.py` (`hold`, `refuse_if_stopped`, `take_over`, `open_run`, `has_unbuilt_line`, `next_wave`, `stale_waves`, `ends_1`), `scripts/lib/live.py` (`read`, `drift`, `previous_projection`, `missing_plan_files`), `scripts/lib/snapshot.py` (the keys `pull` writes), `scripts/lib/workers.py` (`take_over`), `scripts/lib/qa.py`, `data/vocabulary.json`.

Verification rows owned: none (no row of table B or U names this ref).

Disagreements reported by read 1: 2, by read 2: 0 (the combined read of the three refs), by read 3: 4 (a new agent that read this file alone). Three reads, the cap. All 6 held. Text lines are the lines of the ref before the fix of that read.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 8 | `live.py:250-263`, `iterplan.py:1772-1779` | `live` compares with the previous `live` read | an issue opened since the snapshot is compared with the wave 1 `keys.tsv` every time and is reported on every `live` until `pull` runs again | sentence added |
| 1 | 8 | `state.py:179-192, 687-705` | an unclosed run is resumed | a run an installed-file change stopped is not resumed, and another session's run needs `worker --take-over` first | clause added |
| 3 | 8 | `state.py:578-604` | changed inputs make the waves they feed stale and the run resumes from the first stale one | every later wave that has a receipt is stale with the first one, and the run resumes at the first stale or unfinished wave | sentence rewritten |
| 3 | 8 | `iterplan.py:1730-1742`, `live.py:149-158` | `live` needs "the plan built" | it needs the wave 1 `keys.tsv` and the files of waves 2 to 6, not the map; without them it exits 1 with a message and no error code | sentence rewritten |
| 3 | 8 | `live.py:383-399`, `iterplan.py:1758-1779` | `live` compares with the previous `live` read | the baseline is `live/plan-facts.tsv`, rewritten on every call also when it exits 1, so a second `live` does not report the same difference again | sentence rewritten |
| 3 | 8 | `iterplan.py:839-847`, `workers.py:599-616` | a run another session holds needs `worker --take-over` first | the take-over also abandons every job still started and puts its stubs back; a run with no lock cannot be taken over | clause added |

Fixes made after the reads, from the notes part of read 3: the installed-file stop names its code and exit; `status --final` is refused while another session holds the lock; the refusals of `prepare qa` and `check qa` match the list of `handoffs.md`. No independent read followed them.

Fixes made after the QA re-reviews (not independent reads; no independent read followed them): the stop of `status --final` is not raised for a stopped run; a missing wave 1 `keys.tsv` is `E-ITER-SNAPSHOT-COUNT` (exit 1, "run pull first") and only a missing file of waves 2 to 6 gives exit 1 with no code; the baseline of `live` "holds the newest values" (it is written only when its bytes change).

Left after the last read (notes only): the stop is set only when a worker verb sees a changed hash, not when the file changes, and the code's own advice is to reinstall the skill first; the flag `--refresh` is answered by the session, which the driver files cannot show (`SKILL.md` has the form).

## refs/return-contract.md (Task 14)

Code read: `scripts/lib/closeout.py` (all), `scripts/lib/state.py` (lock functions, `next_wave`, `ends_*`), `scripts/lib/journal.py`, `scripts/lib/review.py` (`blocking_rows`, `loop_state`, `TARGETS`), `scripts/lib/readycheck.py` (the two section headings), `scripts/lib/intake.py` (the unbuilt lines), `scripts/iterplan.py` (`_status`, `_write_status`, `_main`, `emit`), `data/error-codes.json`, `data/vocabulary.json`, `templates/build/result.md`, `templates/build/status.md`.

Verification rows owned: B1 (the escalation list names only the first unended wave and the unbuilt waves; the code also lists the approval wait, unresolved blocking review rows, each failed, interrupted, drifted or restricted write, each story the watcher would skip and the board counts when any is not clean, `closeout.py:222-257`): held, fixed. IA-D25 (the `board` count mapping: `drift` and `failed` both count as `mismatches`, `left-alone` and `intent` count nowhere): held, fixed. IA-D26 (the exit codes and fixed `next` texts of `status --stop`): held, fixed. M15 (the "wait codes print no block" sentence was pinned by no test): a phrase now pins it with its neighbours.

Disagreements reported by read 1: 1, by read 2: 0 (two reads; the last found none that matters). The one of read 1 held. The first edit pass (before read 1) made the changes of the rows above.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 8 | `closeout.py:478-490` | the record gets the ClickUp line when `clickup_skill` is not `none` and the skill is installed | `close` never reads the config field or looks for the skill: the line is written once, whenever the run lock exists | clause added |

Fixes made after the QA review of this task (not an independent read): the result-line sentence now says the full set is for a call with a run and `status --stop` without a run carries only `outcome` and `stop`; the review rows are stated as one sentence naming every row; step 3 says the record flip, lock release and ClickUp line happen only when the run lock exists; "stale or unended" for waves 8, 10 and 12; the order prefix of the escalation list has a phrase.

Left after the last read (notes only): `check_lock` tests the stop recorded in the run's state, not one passed as `--stop`; `wave` counts only end checks, so a wave listed as stale can still count as ended; `next` is null only when there is no stop and no escalation (every run of this version has the two unbuilt-wave escalations, so it is not null unless a stop supplies it or a later version builds them). The second QA review of this task found no disagreement and asked for two more phrases (the wave 8 and 12 exemption, the `--stop` without `--final` clause); both were added.

## refs/apply.md (Task 11)

Code read: `scripts/lib/apply.py` (all), `scripts/lib/gh.py` (`approved_refusals`, `set_approved`, `write`), `scripts/lib/journal.py`, `scripts/lib/writeplan.py` (`piece`, `classify`, the `Backlog` rule), `scripts/lib/live.py`, `scripts/lib/readycheck.py`, `scripts/lib/review.py`, `scripts/lib/qa.py`, `scripts/lib/intake.py`, `scripts/lib/state.py` (`ends_11`), `scripts/lib/closeout.py`, the `apply` and `ready-check` verbs of `scripts/iterplan.py`, `data/error-codes.json`, `data/release-pieces.json`.

Verification rows owned: B3 (a row an earlier run verified is read again and a settled row is never written again): held, fixed. B13, the part for `apply.md:9` (the Status is written over `Backlog` too, and the sentence then repeated "two rulings are the only exceptions"): held, fixed. IA-D33 to D35 (the `approved` guard needs the label's event time and GitHub's clock; a 403 or 404 on a write reads as `restricted`; a timed-out write is re-read, never repeated; four failed-before-call cases; the target iteration of the count rule; `E-ITER-WRITE-FAILED` wins over `-DRIFT`): held, fixed. Text lines are the lines of the ref before the fix of that read.

Disagreements reported by read 1: 1, by read 2: 1, by read 3: 1 (three reads). All 3 held. The first edit pass (before read 1) made the changes of the rows above.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | 10 and 8 | `apply.py:478, 693-719` | a repeat of `apply --approved` reads settled rows again and gives `already-correct` | the first repeat only: the second run's `approved` row is `already-correct`, not `verified`, so on a third run the story's watcher rows and its `approved` row read as `drift`, exit 1, and wave 11 does not end | sentence added |
| 2 | 30 | `readycheck.py:344-357` | `ready-check` lists each approved story the watcher would skip | it judges only a story whose `approved` row last ended `verified`; one that ended `already-correct` goes to the left-to-a-person list and is not checked | sentence added |
| 3 | 10 | `apply.py:477-499, 500-558` | a settled row is never written again | the `approved` row whose earlier state was `already-correct` has no read-only branch: with the Approved field cleared since, the guarded write runs and can approve again | sentence added |

Fixes made from the notes part of the reads: the journal values keep their text with whitespace runs folded to one space (not their real text); an issue already approved, or whose approval cannot be read, is journaled `drift` before the guard runs.

Fixes made after the last QA review (not independent reads): the "four cases" of the failed-before-call list is now "besides a required row that did not end well, a guard refusal and a failed read, four cases"; the timeout sentence names exit 124 and 125 and the transport errors the code reads as a timeout (`apply.py:298-301`); the wait for the next whole second is said to be made by `apply` before the guard runs; a dropped row that an earlier run journaled settled does not stop the guard; the reason string of the repeat-run `ready-check` line has a phrase.

Left after the last read (notes only): a dropped row that an earlier run journaled as settled does not stop the guard; `refuse_while_blocking` still refuses a deferred strict row and not an open Decision row; the count rule checks one way only; other rows also end `failed` before a call (a required row that did not end well, a guard refusal, a failed read); `decide` returns `left-alone` from the plan's `blocks approved` flag before it reads the value; a missing `apply-plan.tsv` gives exit 1 with no error code; the dry run does not read the rows of closed issues or switched-off kinds; `E-ITER-GH-READ` (exit 3) can come from the board reads and skip the verdict and `restricted-writes.md`; `assignee-add` is `verified` only when the login is in GitHub's answer, unless the call timed out.

## SKILL.md, data/error-codes.json, the command and the user guide (Task 15)

Code read: every raise site of each of the 38 codes in `scripts/iterplan.py` and `scripts/lib/*.py` (the whole function around each raise site and the callers that catch it), and for the sentences `scripts/iterplan.py` (`_main`, the argument parser and every verb the text names), `scripts/lib/state.py`, `config.py`, `intake.py`, `closeout.py`, `review.py`, `qa.py`, `apply.py`, `writeplan.py`, `live.py`, `rulings.py`, `workers.py`, `gh.py`, `themes.py`, `snapshot.py`, `brief.py`, `data/*.json`.

Verification rows owned: B12 (the waves and causes of `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-GH-AUTH`, `E-ITER-USAGE`): held, fixed. B13 (`SKILL.md:15, 50, 179` and the command: "a value already set is never overwritten" and the Status over `Backlog`): held, fixed. B16 (`status --run` stdout carries `wave=` and `next=`, the resume sentence is in `status/<stamp>.md`, the block is printed for a plain `status --run`): held, fixed. The user guide Output line names the default run root: fixed. IA-D2 (the two skill defaults come from `config.py`): held, fixed. IA-D4 and IA-D7 (`--status` writes `status/<stamp>.md` and tightens permissions, so not read-only): held, fixed. IA-D11 to IA-D23 (the wave and when cells of ten error rows, the review cap bullet naming `apply --approved`, the `ruling approve` bullet's refusals): held, fixed. IA-D36 (the preflight refusals, `--take-over` putting jobs back to stubs): held, fixed. Text lines are the lines of the file before the fix of that read.

The text was read by four independent readers in each round (a new agent each time): the error table rows 1 to 17, the error table rows 18 to 38, the other `SKILL.md` sentences and cells, and the command with the user guide section. Four readers because the file holds 38 table rows and about 60 sentences; each part was read by one agent.

Disagreements reported by read 1: table 1 to 17: 6, table 18 to 38: 9, sentences: 4, command and guide: 12 (31 in all). By read 2: 6, 7, 6 and 5 (24 in all). By read 3: 7, 4, 3 and 7 (21 in all). Three reads, the cap. Every disagreement was re-read at its code line by me; all held except the ones listed below as not changed.

| read | text line | code | what the text said | what the code does | what changed |
|---|---|---|---|---|---|
| 1 | `E-ITER-CONFIG-INVALID` wave | `iterplan.py:190-204`, `config.py:90` | wave 0 only | the saved copy `config.lock.json` is validated by every verb after intake, and `ConfigError` is not caught there | wave `any`, cause added |
| 1 | `E-ITER-GH-READ` when, exit | `gh.py:380-382`, `snapshot.py:184-192`, `iterplan.py:685-694, 1750-1756`, `apply.py:395-402`, `closeout.py:382-401` | a read failed three times, exit 3 | also a missing Date header and a board item cut off after one page; `pull` and `live` turn the cut-off case into exit 1, `status` writes the failure into its report and exits 0, an `apply` row journals `failed` | causes and the caller conversions added |
| 1 | `E-ITER-WRITER`, `E-ITER-REPO-REFUSED` | `gh.py:671-672`, `apply.py:395-402, 509-513` | stop | also the writer who is not the approver; inside an `apply` row both are journaled `failed` and the verb exits 1 | clauses added |
| 1 | `E-ITER-RUN-NOT-FOUND`, `E-ITER-USAGE` | `workers.py:323-326`, `iterplan.py:515-522, 365-374` | worker and `quiet` refusals listed in part; usage cases in part | no `--stub`, a `quiet` path that is not a file, no verb or a first word that starts with a dash | causes added |
| 1 | `E-ITER-SNAPSHOT-COUNT`, `OVERWRITE-REFUSED` | `snapshot.py:245-256`, `workers.py:511-536`, `state.py:695-705` | only the per-repository count; "a verb touches a run such a stop marked stopped" | also the board total; also a new file in a worker wave; only the installed-file stop marks the run stopped | causes added, scope of the stop made exact |
| 1 | `E-ITER-CYCLE`, `REVIEW-CAP`, `LIVE-DRIFT` | `themes.py:34-39, 174-178`, `qa.py:120-139`, `live.py:125-145` | any cycle; waves 4, 9, R, 10-12; waves 10 and 11 | only four edge kinds in `check buckets`; no raise site in R or 12; `live` only, against the previous live read, and a key missing from the earlier read | rows rewritten |
| 1 | `E-ITER-LIVE-STALE`, `APPROVAL-STALE`, `WRITE-FAILED`, `WRITE-DRIFT`, `WATCH-NOT-READY` | `qa.py:62-81`, `iterplan.py:2167-2175, 2274-2280`, `apply.py:1037-1056`, `readycheck.py:192-193` | older than the last build; two stale causes; failed or drift causes in part | a missing live read, a missing or hand-edited `apply-plan.tsv`, an old plan code on `ruling approve`; failed wins over drift and an unsettled action counts as failed; a story with an open blocker is not ready | rows rewritten |
| 1 | line 36, 49, 99, 101 | `iterplan.py:320-338, 2262`, `qa.py:89-103`, `state.py:869-911` | not-built verbs print only `message=`; `--at` is ISO 8601; wave 9 ends on a PASS; wave 11 ends on the newest `apply` | five verbs only; the check is `fromisoformat`; the ledger is named by a hash of the config slice, `plan-facts.tsv` and `keys.tsv`; a refused attempt does not count and the journal test applies only when a journal exists | sentences rewritten |
| 1 | command and guide A1 to A11 | `apply.py:60-95`, `intake.py:204-224`, `brief.py:449-520`, `workers.py:256-262`, `state.py:44-48` | `Approved` is never set; "the next iteration"; one fixed approval line; links review after the map; installed-file stop; run folder only; the block on every stop | the skill sets `Approved` through `apply --approved`; the first iteration that starts after today; optional `without`, `no-publish`, `accept-findings` parts and a relay; links review before the selection; the team file is in the stop; pointer files outside the run folder; no block after a usage stop, a start as a worker or a wait | sentences rewritten in the command, the guide and `SKILL.md` |
| 1 | not changed | `gh.py:137-144` | "Run ... a pull request command" (1d A12) | the wrapper allows `gh pr list` and `gh pr view` as reads, and nothing calls them | recorded, text kept: the sentence is about running one |
| 2 | `E-ITER-RUN-NOT-FOUND` effect, `E-ITER-REPO-RENAMED`, `E-ITER-GH-READ`, `E-ITER-CONFIG-INVALID` | `closeout.py:42, 65-72`, `intake.py:95-103, 333-352, 395-396, 437-438`, `snapshot.py:132-133`, `live.py:197-198` | "usage stop" read as no block; names "differ"; read failure always stops; identity file rules for every repository | `RUN-NOT-FOUND` prints a block through `status --stop`; names are compared without regard to letter case; four reads are recorded as `unknown`; identity file rules only for an in-scope repository; `status` raises neither missing-file cause | cells rewritten |
| 2 | `E-ITER-WORKER-STALLED`, `OVERWRITE-REFUSED`, `SNAPSHOT-COUNT`, `LIVE-DRIFT`, `WRITE-DRIFT`, `WRITE-FAILED`, `NOT-APPROVED`, `KIND-NOT-APPROVED`, `APPROVAL-REFUSED`, `REVIEW-CAP` | `workers.py:51-57, 330, 481, 604`, `state.py:716-723`, `closeout.py:378-401`, `live.py:135-138`, `apply.py:392, 489-499, 763-794`, `brief.py:482-519` | wave cell with R; "a later verb that touches a stopped run"; `status` absent; drift and failed causes in part; guard cases absent | wave 2-4, 9 and take-over; `status` takes no lock; `status` hits the count failure and exits 0; a planned key missing from the earlier read is drift; an unreadable approval is drift; six more causes end a row `failed`; the guard can give two more codes inside a row; three more approval line refusals; a strict row is fixed by a new round | cells rewritten |
| 2 | lines 49, 50, 90, 91, 93, 101 | `iterplan.py:2262`, `workers.py:60-68`, `intake.py:454-473`, `snapshot.py:245-246`, `themes.py:224-299`, `state.py:895-911` | `--at` passes; run folder only; wave 0, 1, 3 and 11 end cells | an offset-less time passes and then ends `apply --approved` with an uncaught error; pointer files and the run root folder are written; wave 0 also needs the writer login, owner, name, fork parent, Project and Iteration; wave 1 also the board total; wave 3 also the size limit, edge rules and the quiet file; wave 11 also accepts rows switched off in the config | cells and sentences rewritten |
| 2 | command and guide | `workers.py:256-262`, `state.py:663-678`, `apply.py:60-95`, `iterplan.py:929-934` | installed-file stop "during a worker wave"; two conditions of `apply --approved`; one card per issue; guide: no block after usage stop or wait | a change between two waves also stops the run, and the skill folder means `scripts/`, `data/` and `templates/`; four more refusals; cards only for open issues of an in-scope repository; also a start as a worker | sentences rewritten |
| 3 | `E-ITER-RUN-LOCKED`, `GH-READ`, `ROLE-UNRESOLVED`, `WRITER`, `RUN-NOT-FOUND` | `iterplan.py:2551`, `closeout.py:463-475`, `intake.py:89-94, 355-363, 374`, `branches.py:87-111`, `workers.py:347-348`, `iterplan.py:2525` | the lock refusal for every verb; read failure stops; roles for every repository; stop 4 for the approver case; "starting with"; `status --stop` prints a block | `status` takes no lock; the caller conversions; only the roles the plan needs; the approver case is only journaled; the first line must be exactly the text; `status --stop` with a missing `--run` prints no block | cells rewritten |
| 3 | `E-ITER-WORKER-STALLED`, `NOT-APPROVED`, `KIND-NOT-APPROVED`, `WRITE-FAILED`, `LIVE-STALE` | `workers.py:51-57`, `brief.py:99-123`, `apply.py:295-296, 384-393, 509-524`, `live.py:416-428`, `qa.py:62-81` | no `HOME` only for take-over; guard case without the exit; a required row that failed or never ran; "older than the last build" | `brief` at wave 10 and every worker verb raise it; the verb exits 1 with `E-ITER-WRITE-FAILED`; also a required row that ended in drift; hashes are compared, not times, and a rebuild with the same bytes is not stale | cells rewritten |
| 3 | lines 44, 93, 173 | `iterplan.py:494-503`, `themes.py:285-299`, `review.py:399-411` | one `ITERPLAN` line; every edge needs scope or condition; three review row kinds | `ruling list` prints one row per ruling first; a scope only for a `partial` edge and a condition only for a `conditional` edge; the unreadable row blocks too | sentences rewritten |
| 3 | command and guide | `review.py:267-309`, `intake.py:681-705`, `iterplan.py:576-585, 839-841`, `gh.py:667-682`, `brief.py:499-513` | three review row kinds; `--amend-config` moves the baseline; the edited file without the flag; take-over; `accept-findings`; the guard checks the approval first | the unreadable row too; an edit that changes no value loads nothing and moves no baseline; `intake --run` refuses an edited file without the flag; with no `HOME` the lock moves and then the call stops; only an open Decision row of a review at its cap, and the line must name every one; the account and the writer's role come first | sentences rewritten |

Fixes made after read 3 have no read after them (the cap of three reads).

Fixes made after the first QA review of this task (a model review that is not one of the independent reads; no independent read followed them): the wave cell of ten rows (`RUN-NOT-FOUND`, `REPO-REFUSED`, `REPO-RENAMED`, `PROJECT-FIELD`, `OVERWRITE-REFUSED`, `LIVE-STALE`, `APPROVAL-STALE`, `WRITER`, `GH-READ`, `RUN-LOCKED`) is now pinned by its own phrase, because a wave cell put back to its old value passed every test; the by-wave error list of both design copies (`docs/designs/sc-iteration-plan.md` and `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, section 12) was patched for the rows whose waves or causes it stated differently (`RUN-NOT-FOUND`, `CONFIG-INVALID`, `WRITER`, `REPO-REFUSED`, `PROJECT-FIELD`, `USAGE`, `SNAPSHOT-COUNT`, `OVERWRITE-REFUSED`, `WORKER-STALLED`, `LIVE-STALE`); the default run root of the guide Output line is pinned; this line was written.

Fixes made after the second QA review (not independent reads; no independent read followed them): the design by-wave list says `E-ITER-CYCLE` is raised by `check buckets` only and names the `worker --take-over` cause of `E-ITER-WORKER-STALLED`; the command and the guide say the take-over restores a stub when the wave backup holds it; the Files table calls `ready-check` a reader of GitHub only, not read-only (it writes `ready-check.md`).

Fixes made after the third QA review (not independent reads; no independent read followed them): the `E-ITER-GH-READ` cell says a failed listing of the approver folder still stops wave 0; the review cap effect says a strict row is fixed by a new round or by a new loop once the ledger is at its cap; the lists of what `apply --approved` also refuses (Will Do, command, guide) name an approval id with no row and a blocked-by write kind; the take-over row of the Inputs table names the wave backup condition and the stop with no `HOME`.

Left after the last read (notes only, not changed): the gate labels G1 to G14 of the Waves table have no code to compare with; `-h` prints help and exits 0 with no `ITERPLAN` line; the `E-ITER-GH-AUTH` message in `intake.py:57` says "or lacks a scope this skill needs" while only `gh auth status` runs (the table says so); `E-ITER-CONFIG-INVALID` is also raised for an empty or non-text `gh` call (`gh.py:107-108`), which no user input reaches; `status` writes only the message of a count failure, not the code; "finds none" of `E-ITER-SNAPSHOT-COUNT` is looser than the code (a missing `board.tsv` or `keys.tsv`); the review cap is the ledger's `cap_reviews`, default 3; an `ongoing` count failure prints the code in the result line but not in its error list; `apply --approved` takes an approval id and its read-back count rule can end the run with exit 1 (the text does not name the id); the `--resume`, `--take-over` and `--amend-config` rules of the command file are enforced by the session, not by the driver; the reviewer of a round is itself an `iterplan-worker` agent, so "one fresh reviewer" is a role, not an agent type.
