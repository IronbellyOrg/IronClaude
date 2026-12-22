5f29ce932de0908eaced0b5c5a7355774e9fffb8
family=probe12-ls-tree-claim
defect form: the artifact states git ls-tree exits 128 with or without the flag
command: grep -n -F ls-tree .dev/tasks/to-do/TASK-WF-designSpec-20261222-070855/artifacts/t4-probe-decisions.md
coupled sites: line 40 (fixed), line 44 (the equivalent-but-not-chosen paragraph, numbers removed)
after: line 40 now says exit 128 without the flag and exit 0 with an empty list under the flag
