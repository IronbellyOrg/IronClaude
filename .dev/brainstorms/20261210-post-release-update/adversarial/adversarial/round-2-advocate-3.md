# Round 2, advocate 3 (qa lens): rebuttals on the open items only

Roles: daily, staging, release. SK = `src/superclaude/skills/sc-post-release-protocol/SKILL.md`; AD = `refs/additive-diff.md`; A1, A2 = advocates 1 and 2. Round 1 convergences are not re-argued. Read this round: A1 and A2 round 2 files; SK:59, :74, :272-273, :294-295, :304; AD Step 5. PR 1258 manifest values are the lead's facts, not re-read by me.

## 1. C-002 untagged route
**I concede: delete the route.** The check I ran in round 1 already shows why the route cannot work: SK:91 opens "Anchor the scan to the tagged commit. Once the tag is resolved, read the release's code surface at that tag". A confirmed pre-tag run has no tag to read, so my formal route had to patch SK:91 or pretend a commit is a tag, and my own `tag: none` manifest broke my baseline rule (round 1 concession 2). Both costs vanish with deletion.
- Concrete run the deletion stops: documenting a staging or release commit before the tag exists (what PR 1258 did). Tags are permanent, so nobody can tag early to try it. The owner loses an early docs draft, not a correct run; the release step tags last, and a docs PR after the tag is the designed order.
- No NEW argument for formalizing that survives: the only reason left was "Q1 is still open", and A1 and A2 both name the trigger (add the route back if the owner answers Q1 no).
FINAL POSITION C-002: delete the route; STOP message as the lead wrote it. Confidence 78. Remaining disagreement: none, apart from the Q1-no follow-up.

## 2. C-003 and the two STOP messages
**Accept** `git ls-remote --tags origin refs/tags/<version>` plus `git tag --list <version>`, name equality after dropping a trailing `^{}`, glob characters `* ? [` a STOP, no Wave 0 fetch. It is better than my fetch: it keeps Wave 0 read-only (my round 1 concession 5 disappears) and SK:91's `--tags` fetch (pinned at `test_post_release_base_branch.py:40`) brings the tag local in Wave 1.
Amendments (small):
- STOP message 1 may only be used after a successful ls-remote. Add "tags are matched by exact name, including any leading `v`" so a typed `6.1.0` for `v6.1.0` is not a mystery.
- STOP message 2 (remote unreachable and tag not local) keeps its own words: "tag not found locally and origin could not be reached; nothing was written".
- `test_tag_resolution_is_exact` should assert the glob STOP sentence and both commands, so the `* ? [` rule cannot be dropped silently.
- Acceptance check for A-003 (PR body, needs a remote): (a) in a clone with no local copy of the tag, Wave 0 finds it via ls-remote and the report does not say "not tagged"; (b) with the remote unreachable and the tag not local, the run prints message 2, not message 1; (c) after Wave 1, `git tag --list <version>` prints it.
- Known and accepted: SK:76 lists local tags in Wave 0 before the Wave 1 fetch, so a stale clone may pick a baseline that is too old. That only over-scopes the delta, which SK:101 calls safe.
FINAL POSITION C-003: accept with those four amendments. Confidence 82. Remaining disagreement: none.

## 3. C-005 no edit at SK:74
**Accept.** I checked: "tree" is in SK:59 ("when the tree and tag diverge, that divergence is itself a finding"), :74, :91 and the :304 row. Editing :74 alone makes it contradict :91 (pinned) and :304, and moving all four means changing pinned text for a WARN that is advisory and continues anchored to the tag, which :59 asks for. My round 1 70 percent assumed one phrase; it is four places.
FINAL POSITION C-005: no edit. Confidence 78. Remaining disagreement: none.

## 4. C-009 the five tests
**Accept the five tests.** Where my T1 to T6 and the six acceptance checks land:
| Mine | Place |
|---|---|
| T1 exact tag | test 1 (plus the glob sentence and both commands) |
| T2 untagged text | test 2 (now "no untagged route") |
| T3 baseline | test 3 |
| T4 sweep | test 4, A1's case-sensitive regex with A2's `\([DE]\)` and `while D`, en dash and arrow as escapes (the round 1 `(?i)` version hit "are" 25 times) |
| T5 manifest parses, only A, B, C | test 5 |
| T6 RESULT and contract keys | covered by test 4: SK:272 holds `"D":{...}` (matches `"[DE]":\{`) and SK:294 holds an A to E range with an en dash (matches the A-to-E alternative) |
| Acceptance 1 (clone without tag) | PR body, as in section 2 |
| Acceptance 2 (header sha) | dropped with C-006 |
| Acceptance 3 (ancestry line) | PR body |
| Acceptance 4 (diff starts at the baseline tag) | PR body; concrete on the first run: baseline is v6.0.0 if v6.1.0 has no run and PR 1258's manifest has a null tag |
| Acceptance 5 and 6 (no `user/` or `sysop/` folder, no `D_` or `E_` key) | PR body; test 5 already covers the template |
No-tag manifest case: test 3 covers it only in text ("not null", no "newest first"). It does not cover the empty-chain fallback in section 5, so add one `in` assertion to test 3, not a sixth test.
FINAL POSITION C-009: five tests, two extra assertions (glob sentence in test 1, fallback sentence in test 3), six acceptance checks reduced to five and moved to the PR body. Confidence 72. Remaining disagreement: none.

## 5. QA question: no manifest in the chain has a tag
When it happens: a repo whose only prior manifest is tagless (a run from before this change, like PR 1258's). IronClaude itself has tagged v5.0.0 and v6.0.0 manifests, so it never hits this; a generic repo can. The fallback "highest git tag below" gives a baseline commit but no manifest whose entries match it, and AD Step 5 says "evolve the prior one": carrying forward entries of a manifest taken at an unknown commit would stamp them as verified against the baseline tag. That is the "stale carry-forward" AD:61 warns about.
Smallest safe rule: no commit to diff from means no delta. A manifest without a tag does not make the run additive.
Proposed sentence (end of SK:76, and AD Step 5 gets one pointer to it): "If no prior manifest has a tag, run in full mode, say in the report that the earlier manifests name no commit to diff from, and do not carry their entries forward as verified."
Consequence: A1's text at SK:95 ("a manifest without a tag still proves the mode is additive") must change to "counts toward additive mode only if it has a tag". A2's "read that manifest as the baseline state" then applies to the chosen tagged manifest only. Full mode is safe (SK:101), and costs one rewrite on a first run in a repo with no tagged manifest.
FINAL POSITION on the empty-chain rule: add the sentence. Confidence 70. Remaining disagreement: A1 may prefer additive mode with the git-tag baseline; that needs a rule for unverified carried entries, which is longer.

## Remaining disagreement (all)
None on C-002, C-003, C-005, C-009. Open: the empty-chain rule in section 5 (A1 and A2 have not seen it); the Q1-no follow-up (add the formal route back) stays the owner's call.

## Not checked
PR 1258 manifest values (lead's facts). The new tests and the sweep regex with my amendments were not run (they do not exist yet). `git ls-remote` behaviour against an unreachable origin is A2's run, not mine.
