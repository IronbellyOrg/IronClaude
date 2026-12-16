# Reader report: src/superclaude/skills/sc-iteration-plan-protocol/refs/apply.md
Status: complete
## Findings
none
## Checked
The file is 12 lines of body text (a heading, an intro line, a four-step list, and one closing paragraph). I compared each claim with the code and data:

- Heading "Wave 11: Apply to the board": matches `register("apply", ..., 11, ...)` and `register("ready-check", ..., 11, ...)` (iterplan.py:2448-2461) and the wave table in SKILL.md:91.
- "each verb with `--run <run dir>`": `--run` is added to every verb's parser (iterplan.py:247-251).
- Step 1, "newest live read must be later than the approval and `apply-plan.tsv` current, else `E-ITER-LIVE-STALE`": apply.py:69-84 (`live.stale_reason` or `qa.plan_stale`, then `read_at > approval time`) raises E-ITER-LIVE-STALE with exit 4. error-codes.json:200-205 says the same. It also says a plain `apply` makes none of these checks. The doc does not claim the dry run makes them.
- Step 2, "`apply` with no flag is the dry run": `if not ctx.args.approved:` runs `applymod.dry_run` (iterplan.py:2381-2389). The dry run only reads from GitHub.
- Step 3, "writes the approved rows in plan order and reads each back": `approved_run` loops `keep` in plan order. `_write` and `_approve` each read back, and `--approved` takes an approval id (iterplan.py:2359-2365).
- Step 3, "A strict review row that is still unresolved raises the review cap wait (`refs/review.md`)": `check_approved` calls `review.refuse_while_blocking` (apply.py:85). That raises `QaRefused` E-ITER-REVIEW-CAP with exit 5 and a DECISION NEEDED line (review.py:399-411). `_apply` catches it and `_refusal` turns exit 5 into a wait. refs/review.md exists and its "cap wait" section says the same.
- Step 4, "`ready-check`: reads only; it lists the stories the watcher would skip and the stories left to a person": `ReadOnly` holds only the read methods (readycheck.py:93-99). The two lists match `HEAD_SKIPPED` and `HEAD_LEFT`. It writes only ready-check.md in the run folder and changes nothing on GitHub.
- Intro, "for each story whose `approved` row ended `verified`": readycheck.py:344-365 judges a story only when its approved action's final journal state is `verified`. error-codes.json:265 says the same.
- The state list: the journal's closed state set (tsv-schemas.json:627-636) is intent, verified, already-correct, skipped-closed, restricted, drift, failed and left-alone. The doc lists the seven that settle a row ("once it is settled"), so `intent` is rightly left out. The parentheticals match the code:
  - `left-alone` is a row with `blocks approved` set (apply.py:210-211, writeplan.py:6).
  - `already-correct` makes no call (apply.py:432-433).
  - `drift` covers a third value or a value changed since planning (apply.py:459-466).
  - `restricted` covers a plan-marked or GitHub-refused write (apply.py:855-880).
  - `skipped-closed` is a closed issue (apply.py:407-415).
- "A repeat of `apply --approved` needs no new `live`": a first apply changes none of the inputs checked by `stale_reason` and `plan_stale` (plan/map.json, rulings.tsv, the newest live read, apply-plan.tsv). The repeat passes both checks and the "later than the approval" test (apply.py:60-84, qa.py:62-81).

Files read: scripts/iterplan.py (verb registry, parser, live, plan-writes, apply, ready-check, `_refusal`), scripts/lib/apply.py (whole), scripts/lib/readycheck.py (whole), scripts/lib/journal.py (whole), scripts/lib/live.py (stale_reason, reads_in_order), scripts/lib/qa.py (plan_stale), scripts/lib/review.py (refuse_while_blocking), scripts/lib/state.py (plan_inputs), scripts/lib/writeplan.py (header, classify), data/error-codes.json (live-stale to watch-not-ready), data/tsv-schemas.json (apply-journal.tsv), SKILL.md (wave table), refs/review.md.

Every sentence is either confirmed by these files or too vague to disagree with them. I report nothing for omissions. One example is that `ready-check` also reports a story with an open blocker, under the skill's own word `blocked`. That is missing detail, not a false statement.
## Counts
blocking=0 medium=0 note=0
