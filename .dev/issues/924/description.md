# Description given to /sc:issue --create

Automated Eval pipeline when new models drop
- Re-use the Review Panel to start as all of the multi-model testing framework has been established and used extensively there.
- Review lal of the task-review and spec-panel experimentaiton that was done around multi-model review panels and testing their output
Objective:
 - To create a github workflow that runs daily and monitors all models available via our Litellm proxy passthrough
  -- When new model(s) are detected, an issue is created with the details of the new models and the instructions on how to run the Evals against them.
  --- Issues need a specific label
  -- Our current Watcher is updated to watch for issues with the specific label on them
  --  Once detected, watcher initiates the eval run of the new model(s) on a specified workspace and the results are generated and added to a persistent table for all to see
 -- If more than one new model is added to the list then parallel eval runs in separate worktrees would be initiated

# Sub-issue #1
## CLI Pipeline:
- Check if CLI Eval pipeline used for Review Panel is easily customizable via command line options to specify number of runs, number of models to use if we wanted 2 agents of the same model for one eval, combinations of the new model with other models in multi-agent panels, target of the review and other variations to test the new models effectivness in all relevant situations, in all relevant combinations and run a sufficient number of times to ensure accuracy through the averages
-- Ideally the watcher would simply initiate a command with a fixed set of variables and then the names of the new model
-- Output of the report would need to be such that it can be added to a database that is used to track all historic results and display them via an easy to use front end and/or update an .md file that would be pushed to the github repo.
- Ensure the pipeline is composable and extendible.  Currently our review targets are documentation, future would be to validate and agents decisions and recommendations as per the new /sc:decide command and most importantly to eval models against code reviews.
- Finally an option to run all evals against groups of per-eval'd models on a schedule so we can monitor changes in existing model quality ove rtime

Code Reviews
 - Code Review Evals are critical and warrant their own sub-issue.
  -- Objective is to do a full analysis of https://github.com/IronbellyOrg/Evals/tree/main/code-review-evaluation and propose a multi-phase porting of this framework to or Eval Framework here
  -- spawn a sub-agent to invoke /sc:recommend to Generate the prompt to be used and put in the sub-issue body with the prompt to give the agent to initiate the multiphase analysis and evaluation with the goal of first validating it's legitimacy and quality incase there are redflags that would indicate it is not a reliable framework to use and that we would be much better off ignoring it and starting over.
  --- If validated then then the next step would be  brainstorming of the process to update/extend our eval framework on this project to incorporate as much as possible from https://github.com/IronbellyOrg/Evals/tree/main/code-review-evaluation.  If not validated then the issue should instruct the claiming agent to first invoke /sc:recommend --plugin to find other suitable research targets 

# Sub-issue #2
## Evals based on existing skills/Agents
 - Objective is to measure the output quality of specific skills being run by specific agents as well as multi-agent pipelines
 -- ie: Matching prompts to invoke /sc:design using different models and then having the Review Panel or sc:adversarial debate and score the output from each model
 - Review Swarm Cli to determine it's potential use as a wrapper here
 - Review changes to Review Panal needed to be used to accurately grade the output of 5 new skills of high use and value
 - An additional layer of Evals to compare Review Panel vs sc:adversarial as a mechanism of scoring, with opus used to compare the quality, cost and time of the scoring from Review Panel vs sc:adversarial on a per skill basis.  
 -- Where sc:adversarial objectively beats review panel, a root cause analysis is triggered to determine changes needed to review panel in order to match the quality at a lower cost/ime
 - Single identical prompt given to a swarm of agents, the output of which is then fed into the scoring engine and a matrix is produced showing the scoring metrics and final ROI of each against or group of agents, per skill/command/agent

(Flags as passed: --mode feature; no --depth and no --type, so depth is the default quick.)
