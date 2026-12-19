4dcad4c00d24c485d2b602e58314593a97f65eb4
family=ac2-no-newer-version
defect form: the update paragraph does not say that no newer template version existed, or implies one was blocked
command: grep -n -i -E "newer version|admin rights|UNVERIFIED" .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t7-load-update.md
coupled sites: the update paragraph and the heading of the restart paragraph
before:
29:Nothing was stopped or rebuilt. The workspace stays on `stg-35c13f457b94-49969847578-1`, the only
family=new-script
defect form: a script or process is presented as delivered work, or without saying it is outside the repository
command: grep -n -i -E "script|run.sh|setsid|loop" .dev/tasks/to-do/TASK-WF-issue1478Release-20261219-004623/artifacts/t7-load-update.md
coupled sites: the keeper paragraph and its code block, the tested paragraph, the closing A5 paragraph
before:
41:The forward is kept up by a small loop (plain bash, run with `setsid nohup`, so it outlives the s
57:Tested with a second `coder restart`: the restart command returned after 13 seconds, and the pair
repair applied: loop and file removed, plain forward running, keeper paragraph rewritten as text only (outside the tree: ~/.local/state/rt-forward/run.sh deleted)
after: probe re-run: new-script family hits at lines 41 43 59 
