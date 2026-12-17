#!/usr/bin/env bash
# Read-only stage check for the 6.4.0 release chain (owner order, 2026-12-14 22:37 UTC).
# Prints one STAGE line plus facts. Makes no write to GitHub, git or Orca.
set -u -o pipefail
R=IronbellyOrg/IronClaude
pr_by_head() { # head branch -> "number state mergedAt draft checks"
  gh pr list --repo "$R" --head "$1" --state all --limit 5 \
    --json number,state,mergedAt,isDraft,statusCheckRollup \
    -q 'sort_by(.number)|last|if .==null then "none" else "\(.number) \(.state) \(.mergedAt // "-") draft=\(.isDraft) ci=\([.statusCheckRollup[]?|(.conclusion // .state // "PENDING")]|if length==0 then "none" elif all(.=="SUCCESS" or .=="SKIPPED" or .=="NEUTRAL") then "green" elif any(.=="FAILURE" or .=="ERROR" or .=="CANCELLED" or .=="TIMED_OUT") then "red" else "pending" end)" end'
}
pr_by_title() { # base, title text -> same shape
  gh pr list --repo "$R" --base "$1" --state all --limit 20 --search "\"$2\" in:title" \
    --json number,state,mergedAt,isDraft,author,headRefName,statusCheckRollup \
    -q 'sort_by(.number)|last|if .==null then "none" else "\(.number) \(.state) \(.mergedAt // "-") draft=\(.isDraft) by=\(.author.login) head=\(.headRefName) ci=\([.statusCheckRollup[]?|(.conclusion // .state // "PENDING")]|if length==0 then "none" elif all(.=="SUCCESS" or .=="SKIPPED" or .=="NEUTRAL") then "green" elif any(.=="FAILURE" or .=="ERROR" or .=="CANCELLED" or .=="TIMED_OUT") then "red" else "pending" end)" end'
}
A=$(pr_by_head ironbelly/issue-733-fu); B=$(pr_by_head ironbelly/issue-1347-live); C=$(pr_by_head ironbelly/issue-1366)
D=$(pr_by_head ironbelly/issue-733-cap2)  # the owner's "change the cap eveyrwhere in one commit" (733 follow-up, second PR)
E=$(pr_by_head ironbelly/issue-1347-scope)  # owner in the 1347 session, 22:20 UTC: "yes,  build all three, with their tests and docs, and open a PR."
echo "S1 733-fu: $A"; echo "S1 733-cap: $D"; echo "S1 1347:   $B"; echo "S1 1347-fix: $E"; echo "S1 1366:   $C"
FOLD=$(pr_by_head ironbelly/fold-6-3-0); echo "S2a fold 6.3.0: $FOLD"  # owner 2026-12-15: "Fold 6.3.0 into 6.4.0"
PREP=$(pr_by_title integration "prepare 6.4.0"); echo "S2 release-prep: $PREP"
PROMO=$(gh pr list --repo "$R" --base master --head integration --state all --limit 5 --search "6.4.0 in:title" \
  --json number,state,mergedAt,headRefOid,statusCheckRollup,reviewDecision,mergeStateStatus \
  -q 'sort_by(.number)|last|if .==null then "none" else "\(.number) \(.state) \(.mergedAt // "-") head=\(.headRefOid[0:9]) review=\(.reviewDecision) merge=\(.mergeStateStatus) ci=\([.statusCheckRollup[]?|(.conclusion // .state // "PENDING")]|if length==0 then "none" elif all(.=="SUCCESS" or .=="SKIPPED" or .=="NEUTRAL") then "green" elif any(.=="FAILURE" or .=="ERROR" or .=="CANCELLED" or .=="TIMED_OUT") then "red" else "pending" end)" end')
echo "S4 promotion: $PROMO"
TAG=$(git ls-remote --tags https://github.com/$R "refs/tags/v6.4.0" 2>/dev/null | awk '{print $1}' | head -1); echo "S5 tag v6.4.0: ${TAG:-none}"
POST=$(pr_by_title integration "6.4.0 post-release"); echo "S6 post-release: $POST"
merged() { [[ "$1" == *" MERGED "* ]]; }
if ! { merged "$A" && merged "$D" && merged "$B" && merged "$E" && merged "$C"; }; then echo "STAGE S1 waiting for the 733-fu, 733-cap, 1347, 1347-fix and 1366 pull requests to merge"
elif [[ "$PREP" == none ]] && ! merged "$FOLD"; then echo "STAGE S2a fold pull request ${FOLD%% *}: merge when ci=green"
elif [[ "$PREP" == none ]]; then echo "STAGE S2 fold merged: tell the prep-6-4-0 session (once) to fast-forward to origin/integration and rerun /sc:release-prep 6.4.0, then wait for its pull request"
elif ! merged "$PREP"; then echo "STAGE S3 release-prep open: merge when ci=green"
elif [[ "$PROMO" == none ]]; then echo "STAGE S4 start the promotion worktree/session (if not started) and wait for its pull request"
elif ! merged "$PROMO"; then echo "STAGE S5 promotion open: merge when ci=green and the gates pass"
elif [[ -z "${TAG:-}" ]]; then echo "STAGE S5b promotion merged: tag and GitHub release (owner decision pending)"
elif [[ "$POST" == none ]] || ! merged "$POST"; then echo "STAGE S6 post-release branch and pull request into integration"
else echo "STAGE S7 merge integration into master, then done"; fi
