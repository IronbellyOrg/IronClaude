# Candidate fixes (Wave 3 step 4)

Written by the parent, 2026-12-18T08:04:30Z. All four cards (Tier 1 plus three Tier 2 lenses) calibrated at 0.67 (`tier1-calibration.md`, `tier2-<lens>-calibration.md`); all four verdicts `ESCALATE` / `low_confidence`. No structural rule fired on any card.

Shared diagnosis (all four cards): the prep skill has no declared read-back for pr-submit's result and no designated sentence for a held draft; the existing bans (`SKILL.md:75`, `:118`) did not stop the relay. They differ on the fix mechanism and where it sits.

| # | Fix | Supporting card | Files edited | Verdict |
|---|---|---|---|---|
| T1 | Return contract paragraph for a held draft, plus a new Will Not Do bullet in the skill and the same bullet in the command (output-end prohibitions) | Tier 1 (root-cause-analyst), 0.67 | SKILL.md, release-prep.md | `outlier` (the same kind of text already failed twice; kept as an alternative) |
| F1 | One new Wave 3 sub-bullet: read back only `status`, `pr_url`, `merge_guard` from pr-submit's result; repeat or rebuild no command; for `held`, say in plain words that the owner makes it ready for review in GitHub, then merges by hand | Tier 2 root-cause-analyst, 0.67 | SKILL.md only | `competing` |
| F2 | Wave 3 sub-bullet reading back only `merge_guard` and `merge_guard_live` with one fixed command-free sentence for the held case, plus a short Return contract clause pointing at that sentence | Tier 2 system-architect, 0.67 | SKILL.md only | `competing` |
| F3 | Return contract paragraph: read-back limit (`status`, `merge_guard`, `merge_guard_live`), fixed plain words for each of `released`, `held`, `off`, `user_override`, `unavailable`; new Will Not Do bullet in both files; one Outputs sentence in the command; three-part text test | Tier 2 quality-engineer, 0.67 | SKILL.md, release-prep.md, test file | `competing` |

Cluster state: `competing` (F1, F2, F3 differ on mechanism placement and scope; same diagnosis). No `split-pending` cluster: the cards do not cite the same `file:line` with different mechanisms. Wave 4 debate: eligible (3 competing proposals; depth `quick` because all share the diagnosis and differ only in the fix mechanism).

Consensus points to carry into the debate (all cards): add text only; never reword the verbatim-pinned sentences (`SKILL.md:75` stop sentence, `:118`, `PREP_PR_OPEN` row); no `gh pr`, `integration`, `master`, new backticked `/sc:` command in Waves, no E- code in the Return contract, no dashes; the live re-run is the only observation of model behaviour and is pending (about 18 US dollars).

Corrections from calibration to carry: the QE card's third test ("nothing copyable") already passes on today's text and is a regression pin, not a failing-first test; its cite for the pinned `git add` line is `tests/docs/test_release_procedure.py:280-281`, not `test_release_prep_recovery.py:78-81`.
