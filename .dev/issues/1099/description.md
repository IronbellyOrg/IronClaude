# Description given to /sc:issue --create

Worktree and Project  Progress Bars and KPI's
- First destination will be TUI Dashboard
- The active work assiged in a worktree needs to be quantified and updated.
 -- If it is an issue wiht a spec, then we know specs go to workflows, go to implement.
  --- At spec stage we don't know the scope of the others so the worktrees meta progress would be a progress of 1/3
   ---- The Spec stage has individual stages within it, and the progress for the WIP would be measured and displayed there
  --- Once tasklist was created, the number of tasks outstanding divided by completed would represent % complete
   ---- this would be updated as part of the implement phase, at the end of every task completion, a status report could be updated that would be ingested into the dashboard at regular intervals unless a more elegant way was produced 

- Local project progress takes all of the worktree reports and adds them up to deliver a progress bar showing total active worktrees, the total known open vs completed items in each.

- These should be visual progress bars so UI/UX brainstorming with /bmad is recommended to determine the best way to display these and on which exisitng dashboard
- Data storage, updating and centralization strategies should also be brainstormed as well as the value of updating a central postgres database that the dashboard would pull from in order to start centralizing all workspace data
Brainstorm additional written kpi metrics to display under the graphs/progress bars to add more depth and context in the most compact efficient use of screenspace possible.
All data generated and updated should be done in a way that is future proof for other dashboards to easily ingest
