# Description given to /sc:issue --create

sc:handoff v2

Owner's request, verbatim (2026-12-15):
" - Create the full version of this command to replace the temporary one that is in place.
 - This command should be an entry point into the Review Panel and hte Review Panel engine should be the core of the handoff document generation process
 - The Review Engine is responsible for reviewing the session log being analyzed and used as the source of informaiton for hte handoff document
 - The handoff pipeline should account for and assume that the session logs are going to be VERY large and should be analyzed and summarized in chunks by parallel agents
 - sc:recomemnd --plugin should be invoked ot research other handoff plugins and extract best practices or reference code/prose used in the most popular and actively developed ones
 - sc:brainstorm should be invoked to determine the best way to use the review engine for this purpose
  -- How multiple agents with different models can work in parallel, what roles do they server, how is the work batched up? All to achieve maximum quality output at minimum time and cost
 - Re-useable evals need to be created, utilizing existing eval stacks so they can be re-run wiht future model releases
 - Just like previous review panel work, extensive evals need to be run to test at least 15 model combinations.  Review the past runs and determine what the most likely best 15 combinations would be that use Tier 2 and Below models only"

Context: "the temporary one" is the v0 `/sc:handoff` command the owner ordered on 2026-12-15 as part of issue #1399 (a simple 1-3 line prompt that analyzes a session log and extracts what the next agent needs to resume the work). The v0 ships with #1399's branch; this issue replaces it. The coordinator uses the handoff when it respawns a worker inside its Run after a workspace restart (#1399, owner decision of 2026-12-15).
