84b8eb6698886bd09ed7779447986dd96de6e1d8
# probe for review r1-1 (written after the fix was drafted)

## family depth-not-passed
defect form: a spawn line names a per-depth budget but not the depth
command: grep -n -E "the depth" src/superclaude/skills/sc-issue-protocol/refs/create.md
coupled sites: Wave 1 spawn and Wave 1b spawn (both fixed); worker jobs read the depth in Tasks 11 to 13
after:
20:Spawn `issue-worker-t3` with the job "create lookup", `<R>`, the description's keywords, the depth (`quick`, `standard` or `deep`, which sets the search coun
22:Related-issue lookup. The worker runs the depth's number of searches (quick 3, standard 5, deep 8). They are built from the description's keywords, its disti
28:The check runs at every depth: quick does not skip it. The judging worker follows the depth (`quick`: `issue-worker-t3`, `standard`: `issue-worker-t2`, `deep
