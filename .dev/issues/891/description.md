# Description given to /sc:issue --create

Add Implement Status to Trigger/Claim pipeline and Ensure issues are moved according to the pipeline
- I have added an Implement Status column.  
Objective: For approved, assigned and correctly labelled issues placed in this Status to invoke the sc:implement on the tasklist created for the issue
 - Only issues moved from Backlog, Ready or To Review should initiate the trigger
 - analyze the issue claim and execution pipeline and determine if issue status is automatically updated at every step of the pipeline
 - Full Pipeline
  -- If first stage is research, issue moved to In Review once complete
  -- If first stage is Spec then issue moved to Plan once complete, then implement, then in-review
  -- If first stage is plan then issue moved to implement once complete, then in-review
  -- If first stage is implement then issue moved to in-review once complete

Full Pipeline + Submit
  -- All of the above for full pipeline except the issue ends in In-review after the PR has been filed.

For the Worktree pipeline, issue will always be moved to in-review after steps are complete
- When user moves that issue out of in-review to new state will trigger coordinator to instruct agent in worktree to invoke the appropriate command and context as per the issue comments or description.
- If user instructs agent in session to proceed with next steps then issue must be moved into the state that corresponds with the next step that the user is proceeding with.
