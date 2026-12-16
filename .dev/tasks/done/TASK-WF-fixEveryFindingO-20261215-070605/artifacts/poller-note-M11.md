# Note for the owner of the pr-submit CI poller (review finding M11, OWNER-GATED)

Who must act: the owner of `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh`. This unit changes nothing in that script.

What the poller does: lines 94 to 96 of `poll-ci-checks.sh` build `CHECKS_JSON` from the required checks only when any required check exists, and from all checks otherwise (`if ($req | length) > 0 then $req else $all end`).

What `/sc:release` needs: the function `checks` in `src/superclaude/skills/sc-release-protocol/scripts/release.sh` (read through the poller) needs every check on the head to be green, not only the required ones.

Why it is latent today: the release ruleset `.github/rulesets/protect-master.json` lists no required status check (its rules are `deletion`, `non_fast_forward` and `pull_request`), so the poller reads all checks and the two agree.

The case that would differ (the distinction to keep in mind): a ruleset that lists one required check, with a second, non-required check red on the head. The poller then reports `clean` from the required check alone, and `release.sh` would let the merge or the tag go on. Whether the shared reader or its contract should change, for example by a flag that asks for every check, is the poller owner's decision. Until then, add a required check to the release ruleset only together with that decision.
