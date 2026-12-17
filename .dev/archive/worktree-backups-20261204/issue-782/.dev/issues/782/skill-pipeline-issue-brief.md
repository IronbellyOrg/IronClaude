# Owner's text for the issue "Modular Skill Creation and Testing Pipeline" (verbatim)

Phase 1 - Review the process and brainstorming that happened to create the skeleton we have for the coordinator skill and create the brief for this Phase in the issue as Phase 1

Phase 2 (Phase 1 is the Skeleton)
- Next step is to take the skeleton and complete each wave as a V.0 placeholder.  V.0 means that what would be a detailed command/ref/skill is first created as a single line that encompasses everything that wave intends to do.  
- The goal is to be able to run the full pipeline relying 100% on the reasoning and inference of the model before we layer on complexity through refs, scripts, templates or commands
- Once done we create a scoring framework and evals and run it 10-15 times and score the quality and consistency results against time/tokens consumed
 -- A standardized scoring framework to evaluate and score the runs must be brainstormed and designed as a critical component before any evaluations take place
- Next we fan out with parallel agents to invoke sc:analyze and evaluate the skeleton and its components against all available skills/commands/agents/primitives in the Ironclaude and determine where we can insert other skills or primitives directly in lieu of building anything else.   Not copy and modify but call the other primitives directly, with the option of modifying them slightly with options/flags to make them more relevant in this pipeline.  This can include other skills/commands/agents or engines like Review Panel that might warrant re-architecting this skill if it is deemed valuable enough of a component that meets a threshold of overlap and compatibility in terms of functoinality and intent 
- If there are candidates, a quick brainstorm is invoked to propose 2 implementation strategiees to replace a component of the skeleton that are speced, designed and then implemented
 -- Explore if shadow run, as a tool, can be used to test the 2 proposals in a single eval run, if not then a duplicate skeleton is created and run in parallel to eval both proposed pipelines with the re-used component and compared against the base run and the best proposed implementation wins. 
 -- If the re-used component delivers better consistent results at a positive ROI against additional token/time, then it is kept, if not then it is discarded
- This is repeated for all components where an existing primitive is deemed a candidate for re-use
- If no re-use candidates are found then the v.0 version is considered complete and is used as a baseline for all future evals.

Phase 3 
- sub-issues are created for the design and implementation of v.1 versions of all of the waves/components.  These are the actual intended full designs
-- One a time, each v.0 component(excluding accepted re-used components from Phase 2), is replaced wiht it's v.1 version and the eval suite is run on the whole pipeline to determine the impact and cost of that v.1 .
- If the ROI is negligable or negative then the design is refactored and tested again, up to 3 times, until a threshhold of improvement is met along the KPI's most important to the skill/pipeline
 -- If the ROI does not improve then the design is discarded, the findings and evals are kept, summarized and given to a new brainstorm agent, running --depth deep this time and the process repeats
- If on the 2nd brainstorm there is no improvement to the ROI then the v.0 is kept as the accepted component/wave


- This should be the default process for all new skill creation where the complexity is above a threshold that warrants multiple components or primitives working together in a pipeline.  
- This can also be the process to evaluate existing skills that we port over to IronbellyOrg/Ironflow
