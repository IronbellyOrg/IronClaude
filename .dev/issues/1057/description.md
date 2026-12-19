# Description given to /sc:issue --create

/sc:issue --create "Add Ready status to Watcher trigger list"
- if an issue is approved assigned and has the necessary label and pipeline, then being in the ready status you should complete all the necessary requirements for a claim 
- an issue in ready with be claimed with no stage flag and if pipeline set to full or full + submit then the agent worker should execute the next steps after the work tree and all set up has been completed, and continuing forward until either of the work is done or the pr has been pushed depending on the pipeline.

Once this issue is created once this issue is created climate with a full pipeline + submit
