#!/usr/bin/env bash
# Issue 900, plan Task 1: test two ways to make the code owner's review mandatory for one folder.
#
#   Form A  a branch ruleset whose pull_request rule sets require_code_owner_review to true
#           (tried with required_approving_review_count 0, then 1) plus a CODEOWNERS line;
#   Form B  a separate push ruleset with the file_path_restriction rule on the folder.
#
# OWNER-RUN. This script writes to GitHub, but only to the one SCRATCH repository you name:
# it creates and deletes rulesets there, creates branches, files and pull requests there, and
# merges some of those pull requests. It refuses to run against anything that looks like the
# IronClaude or Coder repositories, and against a repository that is not public.
#
# The repository must be public, on the same GitHub plan as IronbellyOrg/IronClaude, and yours
# to throw away (create it empty with a README, default branch `main`, for example
# `gh repo create <owner>/ironclaude-t1-scratch --public --add-readme`).
#
# Usage (from any folder):
#   SCRATCH=<owner>/<name> bash t1-ruleset-test.sh --dry-run          # prints every command, runs none
#   SCRATCH=<owner>/<name> bash t1-ruleset-test.sh | tee t1-ruleset-test-output.txt
#
# Then give the output file to the session that asked for it. When done, delete the scratch
# repository (`gh repo delete <owner>/<name> --yes`).

set -u
SCRATCH="${SCRATCH:-}"
DRY=0
[ "${1:-}" = "--dry-run" ] && DRY=1

die() { echo "REFUSED: $*" >&2; exit 2; }

[[ $SCRATCH =~ ^[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+$ ]] || die "set SCRATCH=<owner>/<name>"
lower=$(printf '%s' "$SCRATCH" | tr 'A-Z' 'a-z')
case "$lower" in
  */ironclaude | */coder | */ironclaude-* | */coder-*) die "$SCRATCH looks like a real repository";;
esac
[ "$lower" != "superclaude-org/superclaude_framework" ] || die "never the upstream repository"

say() { printf '\n=== %s\n' "$*"; }
run() {
  printf '+ %s\n' "$*"
  [ "$DRY" = 1 ] && return 0
  "$@"
}

ME=$(gh api user --jq .login 2>/dev/null) || ME="<your-login>"
ORG=${SCRATCH%%/*}
say "preflight"
echo "scratch: $SCRATCH   acting as: $ME   dry-run: $DRY"
if [ "$DRY" = 0 ]; then
  vis=$(gh repo view "$SCRATCH" --json visibility,defaultBranchRef --jq '.visibility + " " + .defaultBranchRef.name') || die "cannot read $SCRATCH"
  [ "$vis" = "PUBLIC main" ] || die "the repository must be PUBLIC with default branch main (got: $vis)"
  echo "plan of the owner (compare with IronbellyOrg): $(gh api "orgs/$ORG" --jq '.plan.name' 2>/dev/null || echo 'not an organization or not readable')"
fi

b64() { printf '%s' "$1" | base64 -w0; }

# put_file <path> <content> <branch> <message>: create or replace one file on a branch
put_file() {
  local path=$1 content=$2 branch=$3 msg=$4 sha
  sha=$(gh api "repos/$SCRATCH/contents/$path?ref=$branch" --jq .sha 2>/dev/null || true)
  echo "+ PUT contents/$path on $branch"
  [ "$DRY" = 1 ] && return 0
  if [ -n "$sha" ]; then
    gh api --method PUT "repos/$SCRATCH/contents/$path" -f message="$msg" -f content="$(b64 "$content")" -f branch="$branch" -f sha="$sha" --jq '.commit.sha' 2>&1
  else
    gh api --method PUT "repos/$SCRATCH/contents/$path" -f message="$msg" -f content="$(b64 "$content")" -f branch="$branch" --jq '.commit.sha' 2>&1
  fi
}

current() { gh api "repos/$SCRATCH/contents/$1?ref=main" --jq .content 2>/dev/null | base64 -d 2>/dev/null; }

new_branch() {
  local base
  echo "+ create branch $1 from main"
  [ "$DRY" = 1 ] && return 0
  base=$(gh api "repos/$SCRATCH/git/ref/heads/main" --jq .object.sha)
  gh api --method POST "repos/$SCRATCH/git/refs" -f ref="refs/heads/$1" -f sha="$base" --jq .ref 2>&1
}

say "seed the repository (main, no ruleset yet)"
put_file "README.md" "scratch repository for issue 900 task 1" main "t1: seed readme"
put_file "approvers/list.txt" "1" main "t1: seed list"
put_file "other/file.txt" "x" main "t1: seed other"
put_file ".github/CODEOWNERS" "# t1 scratch
/approvers/ @$ME
/.github/CODEOWNERS @$ME
" main "t1: seed codeowners"

# try_pr <round> <label> <path>: one pull request that changes only <path>
try_pr() {
  local round=$1 label=$2 path=$3 branch url n
  branch="t1-$round-$label-$(date +%s)"
  say "[$round] pull request that changes only $path"
  new_branch "$branch"
  put_file "$path" "$(current "$path")
t1 $round $label $(date +%s)" "$branch" "t1 $round: change $path"
  if [ "$DRY" = 1 ]; then echo "+ gh pr create ... ; gh pr view ... ; gh pr merge ..."; return 0; fi
  url=$(gh pr create --repo "$SCRATCH" --base main --head "$branch" --title "t1 $round $label" --body "scratch test" 2>&1 | tail -1)
  echo "pr: $url"
  n=${url##*/}
  [[ $n =~ ^[0-9]+$ ]] || { echo "could not open the pull request"; return 0; }
  sleep 10
  echo "-- state before any merge attempt:"
  gh pr view "$n" --repo "$SCRATCH" --json mergeStateStatus,reviewDecision,mergeable 2>&1
  echo "-- plain merge attempt (no admin flag):"
  if gh pr merge "$n" --repo "$SCRATCH" --merge 2>&1; then echo "RESULT[$round/$label] plain merge: MERGED"; return 0; fi
  echo "RESULT[$round/$label] plain merge: REFUSED"
  if [ "$label" != other ]; then
    echo "-- admin bypass attempt (--admin):"
    if gh pr merge "$n" --repo "$SCRATCH" --merge --admin 2>&1; then echo "RESULT[$round/$label] admin merge: MERGED"; else echo "RESULT[$round/$label] admin merge: REFUSED"; fi
  fi
}

# form_a <count>: a branch ruleset with require_code_owner_review true
form_a() {
  local count=$1 id round="A$1" body
  say "FORM A, required_approving_review_count=$count: create the ruleset"
  body=$(cat <<JSON
{"name":"t1-form-a-$count","target":"branch","enforcement":"active",
 "conditions":{"ref_name":{"include":["refs/heads/main"],"exclude":[]}},
 "bypass_actors":[{"actor_id":5,"actor_type":"RepositoryRole","bypass_mode":"pull_request"}],
 "rules":[{"type":"pull_request","parameters":{"required_approving_review_count":$count,
   "dismiss_stale_reviews_on_push":false,"require_code_owner_review":true,
   "require_last_push_approval":false,"required_review_thread_resolution":false}}]}
JSON
)
  echo "+ POST rulesets (Form A, count $count)"
  if [ "$DRY" = 0 ]; then
    reply=$(printf '%s' "$body" | gh api --method POST "repos/$SCRATCH/rulesets" --input - 2>&1)
    echo "API reply: $reply"
    id=$(printf '%s' "$reply" | sed -n 's/.*"id":\([0-9][0-9]*\).*/\1/p' | head -1)
    if [ -z "$id" ]; then echo "RESULT[$round] ruleset: NOT ACCEPTED"; return 0; fi
    echo "RESULT[$round] ruleset: ACCEPTED (id $id)"
    sleep 5
  fi
  try_pr "$round" list approvers/list.txt
  try_pr "$round" other other/file.txt
  try_pr "$round" codeowners .github/CODEOWNERS
  [ "$DRY" = 0 ] && run gh api --method DELETE "repos/$SCRATCH/rulesets/$id"
}

# form_b: a push ruleset with the file_path_restriction rule
form_b() {
  local id reply body round=B
  say "FORM B: create the push ruleset with file_path_restriction"
  body=$(cat <<JSON
{"name":"t1-form-b","target":"push","enforcement":"active",
 "bypass_actors":[{"actor_id":5,"actor_type":"RepositoryRole","bypass_mode":"always"}],
 "rules":[{"type":"file_path_restriction","parameters":{"restricted_file_paths":["approvers/",".github/CODEOWNERS"]}}]}
JSON
)
  echo "+ POST rulesets (Form B)"
  if [ "$DRY" = 0 ]; then
    reply=$(printf '%s' "$body" | gh api --method POST "repos/$SCRATCH/rulesets" --input - 2>&1)
    echo "API reply: $reply"
    id=$(printf '%s' "$reply" | sed -n 's/.*"id":\([0-9][0-9]*\).*/\1/p' | head -1)
    if [ -z "$id" ]; then echo "RESULT[$round] ruleset: NOT ACCEPTED"; return 0; fi
    echo "RESULT[$round] ruleset: ACCEPTED (id $id)"
    sleep 5
  fi
  try_pr "$round" list approvers/list.txt
  try_pr "$round" other other/file.txt
  try_pr "$round" codeowners .github/CODEOWNERS
  [ "$DRY" = 0 ] && run gh api --method DELETE "repos/$SCRATCH/rulesets/$id"
}

form_a 0
form_a 1
form_b

say "done"
echo "Delete the scratch repository when you have handed over this output:"
echo "  gh repo delete $SCRATCH --yes"
