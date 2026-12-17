- Added the "Updated 2026-12-03" block at the top | review of issue 808
- Replaced "local files, not pushed" for the plan files and section analyses with "on integration" | git ls-tree origin/integration lists .dev/brainstorms/20261120-pr686-unify/{DECISIONS.md,spec/SPEC.md,spec/FOLLOW-UPS.md,debates/*/VERDICT.md} and 35 files under .dev/implement/reference-our-research-a-3463b8ef/
- Removed the Pick-up note line "plan files are local, not pushed"; replaced with "on integration" and a note that issue 795 (closed not planned) is not a dependency | issue 795 CLOSED NOT_PLANNED
- Reworded What to build: trigger is no longer `escalate`/AU4a but whatever escalation or needs-a-person event exists on integration; Orca unread mark is the channel, ClickUp only if a credential path is agreed later | git grep on origin/integration: no AU4a; only src/superclaude/cli/audit/escalation.py:137 (unrelated escalate()) and src/superclaude/cli/review/ledger.py:122,706 (ESCALATE decisions); WC-20 terminal ask at src/superclaude/cli/sweep/asks.py:4 and classify.py:252
- Reworded Done when: "an AU4a finding" became "a qualifying escalation event"; kept the cap test (sixth in 24 hours no notice, no cap recorded no notice) | same grep
- Noted the Orca unread helper (FR-13, SPEC:203) is in the plan, not in src on integration | SPEC.md line 203 on origin/integration; git grep -w unread in src finds only unrelated "unread" hits (repos.py:98, sweep/probes.py:122,728,1121,1252)
- Added the owner answer of 2 Dec 2026 (slot S6): one notice, decided with #727; proposed (marked not agreed) split: this issue owns the sender and cap, #727 owns the trigger | comment by clayphi 2026-12-02 on #808; gap-coverage-761.md line 337 (merged by PRs 1079 and 1106)
- Reworded the Watch out line: "owner must say a push is wanted" is answered "ok" for S6; kept DEC:829 reference and the open parts (first channel, ClickUp credential and path under ruling 17) | DECISIONS.md:829 on origin/integration says no push notice in the first build
- Added a Related issues line for #727, #781, #716 (coordinate, no merge decided) | issues 727 and 781 OPEN
- Added related merged work PR 1111 (asks relay, marker line, sweep rule terminal_ask) and PR 1031 (status exit 1 after three bad cycles), stating they are not this notice | review of issue 808; src/superclaude/cli/sweep/classify.py:252
- Added "Open decisions for the owner" (trigger, first channel, ClickUp scope, ownership split)
not applied:
- "Drop the pointers to local plan files that are not pushed": not applied; the files are on origin/integration (checked with git ls-tree), so the pointers were kept and the "not pushed" wording was corrected instead. Exception: the sections analysis is also on integration, so it was kept too.
- "State that this issue owns the sender and #727 owns the trigger": applied only as a proposal marked "not yet agreed", because the S6 comment says only "one notice and not two" and does not assign ownership.
- "Make the Orca unread mark the first and only required channel": applied in the text of What to build, but listed as open decision 2, because whether the S6 "ok" approves that channel is unverified.
- Template marker comment: the current body has no `<!-- sc:issue:create template=... -->` marker, so none was kept or added.
open decisions:
- Which event triggers the notice (same as #727, an escalation entry, or a terminal ask or sweep row).
- Whether "ok" on S6 approves the Orca unread mark as the first channel.
- Whether the ClickUp message stays out of scope until a credential path is agreed.
- Whether the split (this issue owns the sender and cap, #727 owns the trigger) is agreed.
title: keep
