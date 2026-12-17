VERDICT: PASS

815: PASS
816: PASS
817: PASS

## Blocking defects

None.

## Notes (what I checked)

- Defect 1 (816, S12 as a gate) is fixed everywhere. The only S12/S11/S17 mentions in 816 are in Contradictions bullet 2 and Suggested action (4). Both now say these are plan references, not build gates. They cite the 2026-11-24 #717 review: "S11/S12/S17 are references in #717's older text, not verified current build gates after PR #729". The kept rule is only "land the new status key together with any other status change (#814, #820, #811) so the schema changes once". Priority P2 and size M are unchanged and still fit.
- Defect 2 (817, #813/#814 as blockers) is fixed everywhere. Conflicts bullet 2 says "no blocking link". Suggested action (3) says the blocker is the measurement, "not behind #813 or #814". This matches the review text (live comment, next step 5: "W4/W9 still need captured throttle/call-budget evidence"; Dependencies: "W4/W9 after measured evidence"; #450's closure "changes the earlier recommendation that they block this rollout"). The S12 wording in 817 Contradictions is also softened and cites the review.
- grep of all three files for "S12", "S11", "S17", "#813", "#814", "blocked by", "blocker", "gate" shows no leftover wrong wording. The remaining hits are:
  - 815: "blocked by" #722, which stays correct. The review lists W7 token migration as trigger-bound, and #722 is the shared-login thread.
  - 816: #813 and #814 appear only as related items or overlaps.
  - 817: the S12 mention in Contradictions bullet 2, which now says the review calls S12 unconfirmed.
- No new inconsistency found.
  - 816 Value says #813/#814 are "related evidence, not hard gates after #450's closure". This agrees with 817.
  - 816 says #450 is closed as completed and reports live operation. The review confirms "CLOSED COMPLETED" and "Its November 24 closure reports live operation". The finding marks the host as unchecked.
  - 816 action (5) names the open question about skipped issues and the 100-issue stop. That question is in the live #717 comment.
  - 816's alert-sink point matches the review: "choose the alert destination with the failure-streak behavior".
- Spot checks against code and docs:
  - `HEALTH_AGE_S = 900` is at `cycle.py:45`. `set_last_completed` at `cycle.py:1234` is guarded by exit 0 and no stop reason. `healthy` uses the age at `cycle.py:1465`.
  - `docs/designs/issue-watcher-setup.md:557` carries the "not built" and FU-4 text. `:670` is the FU-3 row and `:672` is the FU-5 row.
  - The #813 body says "`issue-watch status` does not exit 6" after a restart. This backs 816's "a new exit must not reuse 6".
  - The #817 body says "Do not build before the live capture shows real numbers". This supports the measured-trigger reading.
- Headings in all three files are exactly: Relevancy, Value, Contradictions, Conflicts with other open issues, Recommended priority, Recommended complexity and size, Suggested action. UNVERIFIED items are marked.
- Non-blocking: some cited line numbers are a line or two off, as the first review noted. 815 and 816 do not mention PR #729. I did not re-read #818, #823, #774, #777 or #722 bodies. I used 3 GitHub read calls.
