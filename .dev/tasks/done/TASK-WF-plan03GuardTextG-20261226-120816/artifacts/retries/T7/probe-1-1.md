71565a9fdefd79721bf004b521dfb692adc2ef4e
family: extra-files-not-in-part-text
defect form: a file changed with the coordinator's word that the part text does not name under "Extra files"
command: grep -n -e 'developer-guide' -e 'user-guide' .dev/issues/1775/sub-issues/03-guard-text-gaps.md
before:
(no line)
coupled sites: the Part 03 text on issue 1775 on GitHub (only the coordinator may write there; reported to the coordinator in the status message of this part and in ./artifacts/t7-pr-notes.md part 5); no other file changed by this plan is outside the list of Constraints
after:
23:  - `docs/developer-guide/branch-protection.md`: one sentence names the guard version (named by the coordinator's approval message msg_c3a60a3a7dd3, 2026-12-26 12:21Z: "one version sentence each and nothing else in them").
24:  - `docs/developer-guide/release-pipeline.md`: one sentence names the guard version (same message).
25:  - `docs/user-guide/freshness-hooks.md`: one sentence names the guard version (same message).
