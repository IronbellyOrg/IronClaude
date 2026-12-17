# Existing production discovery evidence
## Provenance
Coordinator-owned source directory, read-only planning input:
/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/coordinator/run_3eacfb6e76ca/issue878-folder-check-20261201/
Actual normal-discovery/before and after result.json first21lines and manifest.json complete41lines Read by planner. Findings.md and review.md Read; no new client/model/session run.
## Observed comparison
- before/result.json3-20: initialize_response, exit0, control_response success; sc:agent description `name: sc:agent (project)`; sc:probe-control description `Isolated discovery control (project)`.
- after/result.json3-20: same success/name/control; sc:agent description `SC Agent — session controller that orchestrates investigation, implementation, and review (project)`.
- Both manifests show same actual production binary /opt/nvm/versions/node/v24.22.2/bin/claude, project setting sources, tools empty, strict empty MCP, hooks disabled, no inherited credentials/user messages; only disposable cwd/command origin/hash differs. os_sandbox=false: configuration-separated, not OS-sandboxed.
- Original hash ffd1abefd3d24b0ba09884ea6330f92d217ffdcb8a01891cf1cc3bb997c9384e; after1d9f72076330f43c34de8b45dfcdf10bfb56669046209b3a3bd3c792b312b3fa. Version2.1.333 is reported by coordinator command evidence/findings and actual result records, not a planning execution.
## Review state and limits
Saved review.md reports PASS,15verified/0dropped/3commands not reexecuted; reviewed both descriptors/manifests/control inputs. Notes section still has a placeholder at64; do not infer missing minor-note contents. Actual findings header still says pending review, but saved review provides the independently observed PASS, not a fabricated status rewrite.
This establishes command discovery/name and description parsing only. It does not execute /sc:agent controller, Skill, a model prompt or every metadata field; plugin-installed namespace behavior not tested. Prior namespace failure and combined bare/restricted comparison remain failed/inconclusive historical observations, not evidence supporting this fix. No repeat authorized.
## Planning consequence
Preserve existing command name/body and prepend only missing delimiter to source and actual defective plugin copy. Permanent folder guard red-before/green-after is still implementation work, not claimed done here.
