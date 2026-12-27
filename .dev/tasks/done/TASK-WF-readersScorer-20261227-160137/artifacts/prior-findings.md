review: 2 of 4

Pre-execution review of TASK-WF-readersScorer-20261227-155711 by one reflect-reviewer (Sonnet). Verdict: FAIL. No calibrator or citation re-read pass was run. The five blocking findings of review 1 are addressed in the text.
finding_counts: blocking 7, label_high 0, medium 5, note 4

Paths: "plan" is the reviewed plan TASK-WF-readersScorer-20261227-155711.md, "spec" its source.md.

B1 Blocking (Missing): the reader prompt's two questions are never stated (spec:20, plan:29-37). Fix: add to Task 1: "`prompts/reader.md` asks two questions for each item. `real`: is this a real problem, judged against the item's `meaning`? `caught`: was this problem named in the item's `history` (pull request text, commit messages, review comments) before the merge? A yes copies the naming words exactly into `quote`. It asks for the JSON reply only." Add the criterion: "`prompts/reader.md` holds both questions and the reply shape."

B2 Blocking (Decision): secret removal is checked for `history` only (plan:35, plan:48). Fix: replace that criterion with: "A made-up token-shaped secret in each of `shown`, `description`, `meaning` and `history` appears in no packet text and not in `out` when the fake reader does not repeat it. A quote copied from the redacted history, its redaction marker included, counts as found."

B3 Blocking (Decision): no check that "not real" is a false alarm or that a third reader's quote is ignored (spec:24, plan:44-50). Fix: add: "Two `real` no answers give `false_alarm` with `unread` false. A found quote from the third reader alone does not give `caught`."

B4 Blocking (Decision): Opus refusal unchecked and `read` never said to call `seats` (spec:21, plan:39, plan:49). Fix: add to Task 1 text: "`read` calls `seats(rule)` before its first call." Criterion: "`seats` refuses two large models, a GLM id and an Opus id, and accepts the four ids of `rules/shared.json`; `read` with a refused seat raises and makes no call."

B5 Blocking (Decision): a control row that is not ok, the unread share, the replacement limit and the shortfall note have no check (plan:64, plan:74, plan:78). Fix: add to plan:74: "A control row that is not `ok` gives `incomplete`. 2 unread of 19 locations gives `incomplete` and 2 of 20 does not. 3 replacements in check 2 gives `incomplete`." End plan:78 with "and its notes name the shortfall".

B6 Blocking (Decision): the pass lines of checks 1 and 2 are never shown to fail (spec:26, plan:71). Fix: add the criterion: "For each check and each of its lines, a result set that misses only that line reads `FAIL`, and a figure exactly at its limit passes (the time-per-case line is `below`, so exactly at the limit fails)."

B7 Blocking (Decision): in check 2 two replaced bugs force `incomplete` although two replacements are allowed (plan:64, plan:87; merged requirements line 186; `cases.json` is frozen). Fix: add to Words: "For `repro_first`, `figures["replaced"]` maps each replaced scored id to its replacement, and the scorer swaps them in `scored_ids` before counting left-out and missing rows." Criterion: "A check 2 result with 2 replaced bugs and all lines met reads `PASS`."

M1 Medium: it is not said whether the early-stop FAIL overrides a failed control or too many replacements (plan:64). Say the exception only lifts the missing-row shortfall.
M2 Medium: the control-only packet's content is not said (plan:39). One real and one harmless control, the first of each pool in hash order.
M3 Medium: a missed plant in check 1 means the plant line is not met (merged requirements line 357), not `incomplete`. Say check 1 plants are not control rows.
M4 Medium: the unread limit is not a required value of check 2 (plan:60, plan:64). The unread test applies to checks with locations.
M5 Medium: no check for ignoring rows of another freeze, the second verify at the end of `report`, or an absent figure raising (plan:62, plan:87). One assertion each.

N1 Note: "description" contains "script"; match whole words (plan:44).
N2 Note: made-up rule files are `{}`; `score` looks for input files before validating rules (plan:92).
N3 Note: 750 lines is tight.
N4 Note: re-scoring works from the saved locations file (spec:23).
