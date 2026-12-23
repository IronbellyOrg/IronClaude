<!-- stub: written by scripts/precedent_lookup.py find, never by hand; every key stays, none is added; a value holds only numbers, closed words and safe repository paths, never a title, body, comment or summary -->
match: <named | kind | derived | candidate | none | unavailable | unusable>
issue: <number or none>
pr: <number or none>
kind: <kind slug or none>
mode: <bug | feature | unknown | none>
area: <area word or none>
kept-files: <safe paths, each tagged (PR #<n>), or none>
kept-tests: <safe paths, each tagged (PR #<n>), or none>
dropped: <path (missing | not_regular) each, then unsafe <count>, or none>
changed-since: <safe paths changed after the merge, none, or unavailable>
other-prs: <pull request numbers whose files are not recorded, or none>
files-truncated: <yes | no>
derived: <yes | no>
