#!/bin/bash
# The whole local rehearsal in order, one driver step per process (a stop is the end of a process, a resume a new one).
# Usage (from the repository root): bash .dev/issues/1476/local-rehearsal/chain.sh <new empty root>
# The root must not exist; the driver refuses an existing path and never deletes one.
set -u
ROOT="${1:?usage: chain.sh <new empty root>}"
D=.dev/issues/1476/local-rehearsal/run.py
step() {
    uv run python "$D" "$ROOT" "$@" >"$ROOT.out.$1" 2>&1 || {
        echo "FAILED step $1 (see $ROOT.out.$1)"
        tail -8 "$ROOT.out.$1"
        exit 1
    }
    echo "ok $*"
}
uv run python "$D" "$ROOT" setup >"$ROOT.out.setup" 2>&1 || { echo "FAILED setup"; tail -5 "$ROOT.out.setup"; exit 1; }
echo "ok setup"
step transport-proof
step prep            # real version pick, simulated prep commit and request, W1 stop (bounded wait)
step resume-w1       # W1 resume: table row, nothing done twice
step person-approve  # simulated person
step person-merge    # simulated person; real wait ends approved then merged
step testing-setup
step preflight
step promote-check   # real promote.sh check (CHECK_OK) and an expected refusal (negative test)
step fileopen
step promote-open    # real promote.sh to NEXT open_pr, simulated pr-submit, real promote.sh to WAITING needs_approval (W2 stop)
step resume-w2       # W2 resume: successful record lookup, table row, counts unchanged
step w2-failed-lookup  # negative test: a failed comments read stops the W2 resume before it chooses a row
step person-approve-promotion
step promote-finish  # real promote.sh merges pinned to the head, PROMOTED
step promote-check-after   # expected refusal after the promotion (negative test)
step rows
step run-plans       # run-test.sh plan for C1, U1-U3, A1-A6 and the group example G04, and the expected refusal without a baseline
step run-row C1
step judge-and-record C1
step negative-record # expected refusals of record.sh result (nothing posted)
step build-record
step checkout-origin
step real-checkout-rows   # A6 and the offline Tier B of G04, in the real checkout, offline (not posted to the stand-in record)
step install-rows-dry     # U1-U3, A1-A4: dry-run plan only; the real run needs the package index
echo "chain finished: $ROOT/log.md"
