# Field map: the variant ledger state against `review-ledger/1`

Read-only comparison made by reading both modules. `[var]` is `.dev/experiments/346-validation/phase5/final-bundle/builds/ledger/repo-files/src/superclaude/skills/sc-review-ledger/scripts/review_ledger.py` (2,668 lines). `[shared]` is `src/superclaude/cli/review/ledger.py` at the baseline commit. A line cited below was read in the file named; "counterpart" means a field of `review-ledger/1` that holds the same kind of fact, found by reading; "no counterpart" means none was found in `merge_round`, `new_ledger` and the constants of `[shared]` (lines 17-38 and 107-300).

## Constants, profile and rules

| Item | Variant (`[var]`) | `review-ledger/1` (`[shared]`) | Counterpart |
|---|---|---|---|
| schema value | `SCHEMA = 1` (line 34, an integer) | `SCHEMA = "review-ledger/1"` (line 17, a string) | same field name `schema`; the values differ in type and meaning |
| profile | `profile` `spec-panel`, the only entry of `PROFILES` (line 53) | none; the module has one fixed vocabulary | no counterpart |
| grades | `GRADES_SPEC_PANEL = ("CRITICAL", "MAJOR", "MINOR")` (line 38) | `_SEV_RANK = {"MINOR": 0, "MAJOR": 1, "CRITICAL": 2}` (line 20) | same three words; the shared field is `severity_max` |
| blocking rule | `_blocking_spec_panel` (line 41): blocking when the grade is CRITICAL, or the rule is FR-8 or FR-9, or the grade is MAJOR and `wrong_outcome` is not empty | `blocking` is any reviewer's `blocking` flag over a cluster (`any(m["blocking"] for m in group)`, `[shared]`:187 and :213 in `merge_round`) | same field name `blocking`; computed differently (by the script from grade, rule and outcome, against the reviewers' own flags) |
| review cap | `CAP_REVIEWS = 3` (line 35), stored as `cap_reviews` | `new_ledger(doc, cap=3)` stores `cap_reviews` (lines 37-38); `_decision` escalates when `n >= cap_reviews` (lines 93-96) | counterpart (same name, same default 3) |
| row statuses | `open`, `fixed`, `verified`, `reopened`, `deferred` (counted at line 508); `LIVE_STATUSES = {"open", "fixed", "reopened"}` (line 66) | `STATUSES = ("open", "resolved_check", "resolved", "regressed", "deferred")` (line 19) | `open` and `deferred` are the same words; `fixed`, `verified` and `reopened` look like `resolved_check`, `resolved` and `regressed` by their use, but that fit is UNDECIDABLE-BY-EVIDENCE without running both |
| phases | `PHASES = ("find", "revise", "verify", "terminal", "swept")` (line 61) | none | no counterpart |
| unattended | the command refuses `--unattended` (`spec-panel-ledger.md`:256) | not applicable | not a ledger field; recorded in the ledger record |

## Top-level fields of the variant state (`new_state`, `[var]`:443-458, 13 fields)

No later command adds a top-level field: a search of every `state["..."]` and `state.get("...")` in `[var]` finds only these 13 keys.

| Variant field | What it holds | Counterpart in `review-ledger/1` |
|---|---|---|
| `schema` | `SCHEMA` (1) | `schema` (string `review-ledger/1`, `[shared]`:38) |
| `profile` | the profile name, `spec-panel` | no counterpart |
| `doc` | the document path, relative | `doc` (`[shared]`:38) |
| `cap_reviews` | the cap, 3 | `cap_reviews` (`[shared]`:38) |
| `round` | the current review number, starting at 1 | derived: the shared ledger stores a `rounds` list and expects round `len(rounds) + 1` (`[shared]`:114); no stored counter |
| `fix_cycles` | fix cycles run so far | no counterpart (the shared decision uses `n < cap_reviews`, `[shared]`:93-96) |
| `phase` | one of the five phases | no counterpart |
| `seq` | an operation counter, raised by each committed command (`[var]`:624, :679) | no counterpart |
| `snapshots` | saved document copies `r1`, `r2`... with `sha256` and `bytes` (`[var]`:767, :1519) | partial: each shared round entry holds `doc_sha256` (`[shared]`:279), but no saved copy |
| `decisions` | review and sweep decisions with `loop_decision` and `delivery_outcome` (`[var]`:466-470, 513-520) | partial: each shared round entry holds `verdict`, `decision` and `brief_ids` |
| `ops` | the log of committed commands, with `cmd`, `round` and `x_items` (`[var]`:466, 494, 626) | no counterpart (the shared ledger keeps a per-row `history`) |
| `rows` | the finding rows | `rows` |
| `body_sha256` | a digest of the whole state without this field (`body_digest`, `[var]`:104-108) | no counterpart (the shared module has a `sha256_text` helper only, `[shared]`:33) |

## Row fields (`make_row`, `[var]`:884-909, 18 fields) against the shared row (`merge_round`, `[shared]`:185-201, 15 fields)

| Variant row field | Counterpart in the shared row |
|---|---|
| `id` (`R1`, `R2`...) | `lid` (`L1`...) |
| `label` (the reviewer's own label) | no counterpart |
| `round_found` | partial: the first entry of `history` and of `members` carries `round` |
| `grade` | `severity_max` |
| `rule` (`FR-8`, `FR-9` or none) | no counterpart |
| `wrong_outcome` | no counterpart |
| `blocking` | `blocking` |
| `anchor` | `anchor` (and `anchor2`) |
| `at` (a span in the snapshot) | `span` (and `span2`) |
| `at_snapshot` | no counterpart |
| `origin` | no counterpart |
| `scope` (`in` or outside; `u_count` counts only `in`, `[var]`:474-479) | no counterpart |
| `caused_by` | no counterpart |
| `finding` | `claim` |
| `status` | `status` (the value sets differ, see above) |
| `mappings` | partial: `refs` |
| `claims` | partial: `members` (one entry per reviewer, round and finding id) |
| `history` | `history` |
| (none) | shared-only fields: `fp` (fingerprint), `category`, `confidence` |

## What the map shows

The two ledgers share the model's skeleton (schema, document, cap, rows, status, anchor, span, history) and the three grade words. They differ in who decides `blocking` (the variant script from grade, rule and wrong outcome; the shared module from the reviewers' flags) and in the status words. The variant adds the fields `profile`, `phase`, `seq`, `ops`, `snapshots` and `body_sha256`, which the shared ledger does not have. Whether the shared module can carry the variant's contracts without a second review loop is the question of the ledger record.
