#!/usr/bin/env bash
#
# check-pr-body.sh — check that a pull request description keeps every "## " heading
# of the repository's pull request template (sc:pr-submit Wave 0, issue #1576).
#
# Usage  : check-pr-body.sh --template <file> --body-file <file>
# Output : "pr_body_template: ok"; "pr_body_template: no template" when the template
#          file does not exist; else one "missing: <heading>" line per absent heading,
#          in template order. Reads the two files only: no network, no repository state.
# Exit   : 0 ok or no template; 1 a heading is missing; 2 usage error or unreadable file.
# shortcut: checks heading lines only, not section content; upgrade when a filled-section rule is agreed

set -euo pipefail

die() { printf 'check-pr-body: %s\n' "$1" >&2; exit 2; }

TEMPLATE=""
BODY=""
while [ $# -gt 0 ]; do
    case "$1" in
        --template) [ $# -ge 2 ] || die "missing value for --template <file>"; TEMPLATE="$2"; shift 2 ;;
        --body-file) [ $# -ge 2 ] || die "missing value for --body-file <file>"; BODY="$2"; shift 2 ;;
        *) die "unknown argument: $1" ;;
    esac
done
[ -n "$TEMPLATE" ] || die "missing required --template <file>"
[ -n "$BODY" ] || die "missing required --body-file <file>"
[ -f "$BODY" ] && [ -r "$BODY" ] || die "cannot read the body file: $BODY"
# A linked file or folder could point outside the checkout and publish what it holds.
if [ -L "$TEMPLATE" ] || [ -L "$(dirname -- "$TEMPLATE")" ]; then
    die "the template or its folder is a symbolic link; not read: $TEMPLATE"
fi
if [ ! -e "$TEMPLATE" ]; then
    printf 'pr_body_template: no template\n'
    exit 0
fi
[ -f "$TEMPLATE" ] && [ -r "$TEMPLATE" ] || die "cannot read the template file: $TEMPLATE"

# Trailing spaces, tabs and carriage returns are dropped on both sides before comparing.
strip() { sed -e 's/[[:space:]]*$//' "$1"; }
body_lines="$(strip "$BODY")"
missing=0
while IFS= read -r heading; do
    # -x whole line, -F fixed text: a heading is never read as a pattern.
    if ! grep -qxF -e "$heading" <<<"$body_lines"; then
        printf 'missing: %s\n' "$heading"
        missing=1
    fi
done < <(strip "$TEMPLATE" | grep '^## ' || true)
[ "$missing" -eq 0 ] || exit 1
printf 'pr_body_template: ok\n'
