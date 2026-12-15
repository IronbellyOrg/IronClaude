<!-- Lane 3 findings: Coder repository history 2026-01-01 to 2026-12-08 -->
<!-- STUB: sections are filled in one at a time as evidence is gathered. -->
<!-- Status markers: {{RF_PLACEHOLDER:*}} = not yet researched; UNVERIFIED = no source found. -->

# Lane 3: Coder workspace history, 2026-01-01 to 2026-12-08

## 1. Header

**Lane:** 3 of 5 (Coder repository).
**Period:** 2026-01-01 to 2026-12-08.
**Written:** 2026-12-08.
**Kind of work:** read-only history analysis. Nothing in the Coder repository was changed.

**What this file establishes.** How the machine an agent or a person logs into (the Coder workspace) changed across 2026: what it was in January, what was built, what was merged, what was tagged, what was actually pushed for use, and what could still go wrong. Every claim carries a link or a command that an engineer can rerun.

**Sources used**

- Local clone `/home/coder/workspaces/Coder`, read through `git ... origin/main` at tip `e875a05ea` (committed 2026-12-08). The working tree is checked out on an old branch (`feat/494-release-b`), so no file was read from the working tree.
- `CHANGELOG.md`, `README.md`, `docs/architecture.md`, `docs/deployment-guide.md`, the operator runbook, the route inventory `.github/coder-automation-routes.yaml`, and the workflows `coder-template-main.yml`, `coder-ci-push.yml`, `ironclaude-upstream-monitor.yml` at `origin/main`.
- GitHub, read only: 384 merged pull requests in 2026 (list saved and counted locally), individual pull request and issue text, the Actions workflow list and release run logs.
- Tagged trees `aidev02-v1.0` and `aidev02-v2-m2`, read with `git grep` and `git ls-tree`.

**Sources not used (see section 13):** the long workflow files `coder-ci-validate.yml` (1,234 lines), `coder-ci-aidev02-contract.yml` (1,548 lines), `coder-ci-orca-proof.yml` (1,014 lines) and `coder-ci-orca-boot.yml` (391 lines) were read only through the route inventory and the pull requests that introduced them. The operator runbook (3,980 lines) and the template `README.md` (665 lines) were searched, not read through.

**How to read the status words.** PROPOSED means an issue or plan exists. MERGED means the change is on `main`. TAGGED means a git tag points at it. PROMOTED means the template version was pushed to the Coder server for use, shown by an Actions log line or a release record. TESTED ON REAL WORK and BROADLY ADOPTED need evidence from real use, which this repository holds very little of. A merge is never treated as a rollout.

## 2. January baseline: what the workspace was

**What the workspace was.** Two template folders existed, both built in mid-2025 and neither changed between 2025-07-17 and 2026-03-13:

- **AIDev01** (folder `templates/VSCode-AIDev01`): first commit 2025-07-14 ("Adding new tempalte for next step"), 18 commits that month, last content change 2025-07-17. This is the one the 2026 work replaced.
- **VSCode-Advanced** (folder `templates/VSCode-Advanced`): the older template, from 2025-06-17, with 95 commits. It was deleted as obsolete on 2026-05-21 (commit `c647f58b`, "delete obsolete VSCode-Advanced template").

One trap: the AIDev01 README says "Select the **VSCode-Advanced** template". That sentence is copied from the older template and is wrong for AIDev01. This file describes AIDev01.

Source: [templates/VSCode-AIDev01 at main](https://github.com/IronbellyOrg/Coder/tree/main/templates/VSCode-AIDev01), [README](https://github.com/IronbellyOrg/Coder/blob/main/templates/VSCode-AIDev01/README.md), [main.tf](https://github.com/IronbellyOrg/Coder/blob/main/templates/VSCode-AIDev01/main.tf), [scripts/startup.sh](https://github.com/IronbellyOrg/Coder/blob/main/templates/VSCode-AIDev01/scripts/startup.sh). Commands: `git -C /home/coder/workspaces/Coder log origin/main --reverse --date=format-local:%Y-%m-%d --format='%h %ad %an | %s' -- templates/VSCode-AIDev01` and the same for `-- templates/VSCode-Advanced`.

**What a person had to do by hand before work could start**

1. **Create a private GitHub repository to hold their keys.** The README calls it a hard prerequisite: "Before you can use this template, you **must** have a personal Git repository". They put a file named `.env` in it with their API keys and GitHub token in plain `KEY=VALUE` lines.
2. **Create a GitHub personal access token** with read access to their repositories.
3. **Type three values into the create form every time:** the dotfiles repository address, the token, and a workspace password. The template read all three as form fields (`dotfiles.tf`, `main.tf`).
4. **Wait while the machine fetched tools from the internet at every boot.** Startup ran as a list of small boot services (`coder_s6_services/`): start Docker, merge the environment file, set git name and email, install SuperClaude (the forerunner of IronClaude), install OpenCode, install the editor extensions. The base image was `lscr.io/linuxserver/code-server:latest` with no version lock, so two workspaces built on different days could differ.
5. **Check by hand that it worked.** The README tells the user to run `~/validate-setup.sh` and to read logs named `/tmp/s6_*.log` when something failed.

**What it already did well.** It kept the home folder and Docker images on persistent volumes, so files survived a restart (README, "Persistent Environment", "Persistent Storage"). It set the git name and email from the Coder account. Tools were "installed by default" from 2025-07-15 (commit "Superclaude installed by default").

**Known weaknesses, each fixed later in 2026, so present in January**

- The token was printed into a plain log file at every boot. The startup script cloned with the token inside the address while command tracing was on (PR [180](https://github.com/IronbellyOrg/Coder/pull/180), merged 2026-09-19).
- A failed dotfiles checkout left a half-finished folder (commit `d2358274`, 2026-09-19: "retry partial checkouts").
- The agent CLI was installed at boot as the unprivileged user, which failed with a permissions error that then showed in the Coder banner (PR 180: "Boot-time global npm install (EACCES) is gone").
- Creating a workspace failed with TLS timeouts until the Coder provider version was pinned (commit `00c5672f`, 2026-03-13).

**Limit of this baseline.** It is read from the template files and their commit messages. No January 2026 document in this repository describes a person's actual day. The IronClaude memory notes mention "hand-set-up machines", but this repository holds no record of how often a person installed things by hand on top of AIDev01. That is UNVERIFIED here.

## 3. Month by month

Counts per month are in section 12. Each month below lists what was PROPOSED, MERGED, TAGGED and (where a receipt exists) PROMOTED. Status words are defined in section 1.

### January 2026: no commits, the first planning document

- No commits on `main` (0), no merged pull requests (0).
- The legacy analysis of AIDev01 is dated **2026-01-28** in its own metadata ("Analysis Date: 2026-01-28"). It lists AIDev01's problems: a privileged container, the GitHub token stored in the container environment, "network-dependent initialization", "no retry logic for failed installations", and a boot built from many small services with "difficult debugging of initialization". Source: [docs/generated/LEGACY_TEMPLATE_ANALYSIS.md](https://github.com/IronbellyOrg/Coder/blob/main/docs/generated/LEGACY_TEMPLATE_ANALYSIS.md), section "Known Limitations".
- That document first reached `main` on 2026-04-18, so it was written in January and committed in April. PROPOSED only.

### February 2026: nothing

- No commits on `main` (0), no merged pull requests (0). The workspace was still AIDev01 as described in section 2.

### March 2026: one fix, pushed straight to main

- **2026-03-13, MERGED (direct push, no pull request):** commit [`00c5672f`](https://github.com/IronbellyOrg/Coder/commit/00c5672f) "pin coder/coder provider version to ~> 2.0 to prevent TLS timeout failures". Without a version lock, every workspace start, stop and rebuild downloaded the provider from GitHub, and the download timed out when GitHub was slow. This is the only change to the workspace between July 2025 and May 2026.
- A release workflow run on `main` exists for that day ([run 23058933152](https://github.com/IronbellyOrg/Coder/actions/runs/23058933152), 2026-03-13T15:52Z, success) and its release job concluded "success". So the fix was **PROMOTED**, by a direct push. The run's log can no longer be downloaded (HTTP 410), so the evidence is the job conclusion, not a printed line, and which templates that run pushed is not shown.

### April 2026: planning, pushed straight to main

- Two direct commits, no pull requests:
  - **2026-04-18**, `14ba682b` "Open Spec install and initial eval". This commit added both planning documents: the legacy analysis above and [NEW_TEMPLATE_SPECIFICATION.md](https://github.com/IronbellyOrg/Coder/blob/main/docs/generated/NEW_TEMPLATE_SPECIFICATION.md).
  - **2026-04-20**, `d17093b0` "Install BMad framework and complete AIDev02 template PRD (v1 scope)".
- The new specification sets the goal: the same features as AIDev01 with "reducing architectural complexity" and "improving maintainability and reliability". Its modernization table is the design brief for AIDev02: replace the boot service chain with a Coder startup script, replace the privileged container for nested Docker with Sysbox or a sidecar, replace the unlocked base image. It also says what would not carry over: OpenCode ("low adoption") and the boot service design ("unnecessary complexity"). PROPOSED.
- One limit worth knowing: the same specification proposed replacing build-time installs with "runtime installation or pre-built images" and listed the Coder base image as `codercom/code-server:latest` without a lock. The work in May went further than the brief and locked the image to a digest and built tools into the image.

### May 2026: AIDev02 is built in three weeks (149 commits, 31 merged pull requests)

The month has three phases.

**Phase 1 (May 16 to 20): one large commit brings the work into git.** After planning commits on May 16 and 17, commit [`ca18d658`](https://github.com/IronbellyOrg/Coder/commit/ca18d658) on **2026-05-20** ("consolidate v1.3-2026Upgrade working tree to v3") added 1,197 files and 118,299 lines. Its message says the template, tests, workflows and catalogue "existed only as untracked/uncommitted changes in the working tree". This is the **first commit of AIDev02 on main**: `git log origin/main --reverse -- templates/VSCode-AIDev02` starts there. A second commit the same day has an identical tree (the July root cause record calls this out as a recurring pattern).

**Phase 2 (May 21 to 31): reviewed pull requests, first checks, and many repairs.** The first pull request of 2026 merged on **2026-05-21** (PR [25](https://github.com/IronbellyOrg/Coder/pull/25)). Then, in order:

- PR [27](https://github.com/IronbellyOrg/Coder/pull/27) (2026-05-25): IronClaude becomes a catalogue item (V2-M1). PR [31](https://github.com/IronbellyOrg/Coder/pull/31) (2026-05-26): IronClaude is built into the image, locked to one commit of IronClaude's `master` branch. The changelog says this "resolves V2-M1 OQ #1 (workspace boot FAIL on missing `superclaude` binary)".
- PR [30](https://github.com/IronbellyOrg/Coder/pull/30) (2026-05-25): the contract test workflow lands on `main`. PR [50](https://github.com/IronbellyOrg/Coder/pull/50) (2026-05-29): nightly schedule plus run on every push to `main`.
- PR [44](https://github.com/IronbellyOrg/Coder/pull/44) (2026-05-28): every workflow moves to self-hosted runners.
- **Repairs found when the image was first built (2026-05-30 and 31).** Known from their titles only: PR 67 "bump AIDev02 Dockerfile SHA to force image rebuild (docker CLI restore)"; PR 73 "add docker-cli to AIDev02 APT layer (REAL docker CLI restore)"; PR 66 "dotfiles startup noise cleanup"; PR 71 "tune timeout-minutes 30 to 10 from empirical run data". So the first built image was missing the Docker command line, and it took two attempts to restore.
- **A secret leak incident on pull request 57 (2026-05-30).** Known from titles only: PR 59 "untrack PR #57's top-level dev-artifact dirs + gitignore them"; PR 61 "Secrets discipline section after PR #57 leak incident". What leaked, and whether the token was rotated, is UNVERIFIED here.
- **Release housekeeping (2026-05-30).** Known from titles only: PR 62 "drop adoption-rate and calendar gating from v1.3 release criteria + AIDev01 retirement runbook"; PR 56 "close v1.3-2026Upgrade CI gate remediation, N=27, obs gate PASS".
- **2026-05-21:** the older `VSCode-Advanced` template folder is deleted as obsolete (commit `c647f58b`). From then on AIDev01 and AIDev02 are the two templates.

The changelog section `[1.3.0] 2026-05-19 "2026 Upgrade"` describes what this work delivered (see section 5). The date 2026-05-19 is one day before the first commit on `main`, so the date names the end of the planning and build work, not the day it merged.

**What the tests did not catch.** The 1.3.0 acceptance is recorded as "FR10/NFR13 PASS-WITH-NOTES": the live evidence for process survival was "referenced rather than embedded". On 2026-07-06 a report found that the startup script, the thing that sets up a person's home folder at boot, had been written but never connected ([report](https://github.com/IronbellyOrg/Coder/blob/main/.dev/troubleshoot/readme-vs-actual-20260706-050000/REPORT.md)). I confirmed this against the tagged trees: at both tags, `templates/VSCode-AIDev02/scripts/` does not exist and the Dockerfile mentions `scripts/startup.sh` only in comments.

**PROMOTED in May?** Yes, seven times, by direct push. The release job concluded "success" on 7 of the 26 release runs on `main` in May. The first was [run 26468229370](https://github.com/IronbellyOrg/Coder/actions/runs/26468229370) on 2026-05-26T18:47Z, for the merge of PR 31. GitHub no longer serves the logs of these runs (HTTP 410), so the evidence is the job conclusion, not the printed line. Each push made the merged AIDev02 code the active version with no workspace start test in between.

### June 2026: stability, the v1.0 tag, and the pin drift (104 commits, 33 merged pull requests)

- **2026-06-02:** the Docker-in-Docker sidecar is changed to plain text on port 2375 "so docker client connects" (PR [78](https://github.com/IronbellyOrg/Coder/pull/78)). PR [81](https://github.com/IronbellyOrg/Coder/pull/81) adds a weekly workflow that checks Debian package versions for drift.
- **2026-06-16:** IronClaude was 93 commits out of date in the image. The daily monitor that should have opened an update pull request had failed on every run, but exited green, so nobody saw it. The pin was bumped by hand (PR [83](https://github.com/IronbellyOrg/Coder/pull/83)) and the monitor was changed to print a loud warning on failure (PR [85](https://github.com/IronbellyOrg/Coder/pull/85)). PR 83 says: "it has been silently neutral-exiting every daily run".
- **2026-06-18:** the first automated IronClaude update pull requests merge (PR [91](https://github.com/IronbellyOrg/Coder/pull/91), then 92, 93, 94 through June 24).
- **2026-06-22, TAGGED:** `aidev02-v1.0`. Its message reads "AIDev02 v1.0 GA" followed by "contract gates + NFR13/T-17 green on main". PR [95](https://github.com/IronbellyOrg/Coder/pull/95) (2026-06-23) records the basis: "27 contract gates 8+ consecutive green on main" and "branch protection infeasible on current GH plan (403)". PR [98](https://github.com/IronbellyOrg/Coder/pull/98) (2026-06-24) archives the release folder as complete.
- **2026-06-25 to 30:** the catalogue grows. BMad (PR [100](https://github.com/IronbellyOrg/Coder/pull/100)), a test that each catalogue tool is really in the image (PR 101), the core MCP server bundle (PR [113](https://github.com/IronbellyOrg/Coder/pull/113)).
- **2026-06-28:** the monitor learns to prove a new IronClaude version before opening a mergeable pull request (PR [108](https://github.com/IronbellyOrg/Coder/pull/108)). Reason, in its own words: "bot PRs get action_required-gated CI ... so a checklist-only PR merged the unproven segfaulting a97dfb2 pin". The install method also changed from pipx to uv because pipx "crashed intermittently".

**The honest reading of the v1.0 tag.** It marks that the automated checks were green for a week. It does not mark a workspace that people used. Two weeks later the July 6 report showed the tagged template did not run its own startup script, so a fresh workspace came up without its configured home folder.

### July 2026: the tag is found incomplete, the startup script is connected (73 commits, 18 merged pull requests)

- **2026-07-01 and 02:** SpecStory (PR [115](https://github.com/IronbellyOrg/Coder/pull/115)) and Vibe Kanban (PR [116](https://github.com/IronbellyOrg/Coder/pull/116)) join the catalogue. PR [117](https://github.com/IronbellyOrg/Coder/pull/117) adds `refresh-all-workspaces`, a script that updates every workspace at once.
- **2026-07-05, MERGED:** the "convergent hybrid" distribution (PR [121](https://github.com/IronbellyOrg/Coder/pull/121)), integrated by PR [122](https://github.com/IronbellyOrg/Coder/pull/122).
- **2026-07-06:** the "README versus actual behaviour" investigation finds the startup script unconnected. Five of six reported symptoms trace to that one cause. A second investigation asks why the checks passed it ([PIPELINE-ESCAPE-ROOT-CAUSE.md](https://github.com/IronbellyOrg/Coder/blob/main/.dev/troubleshoot/ironclaude-pipeline-escape-20260706/PIPELINE-ESCAPE-ROOT-CAUSE.md)). Its finding: the deviation check had flagged the missing wiring on 2026-05-17, and the release sign-off on 2026-06-22 "silently dropped the finding instead of carrying it forward", then certified zero drift.
- **2026-07-08, MERGED:** the fix. PR [125](https://github.com/IronbellyOrg/Coder/pull/125) moves the startup script into the image build folder, bakes it in as `/usr/local/bin/aidev-startup` and connects it. PR [127](https://github.com/IronbellyOrg/Coder/pull/127) completes the copy of default files into the home folder at first boot, proven on a fresh workspace (run [28966040332](https://github.com/IronbellyOrg/Coder/actions/runs/28966040332)).
- **2026-07-09, TAGGED:** `aidev02-v2-m2`. Its message reads "V2-M2" followed by "convergent hybrid AI-environment distribution".
- **This second tag also does not contain the startup fix.** The fix merged on 2026-07-07 (commit `16d3aa28`). The tag was cut on 2026-07-09 but points at the 2026-07-05 merge of the v2-m2 branch, which branched before the fix. Checked with `git merge-base --is-ancestor 16d3aa28 aidev02-v2-m2` (answer: not an ancestor) and `git ls-tree -r aidev02-v2-m2 -- templates/VSCode-AIDev02/scripts` (answer: empty). So both 2026 tags mark versions that could not set up a home folder at boot. The tags name milestones of the build, not versions anyone should run.
- **2026-07-09, MERGED:** PR [128](https://github.com/IronbellyOrg/Coder/pull/128) "make the catalogue real". Its text says the catalogue "was authored but never mounted", so "the Claude Code launcher tile, the Vibe Kanban board, and the C-10 affordance never rendered on boot". The same escape class as the startup script, found and fixed one day later.

### August 2026: the release gate moves before the merge (16 commits, 9 merged pull requests)

- All nine merged pull requests were merged on one day, August 3.
- **2026-08-03, MERGED:** PR [139](https://github.com/IronbellyOrg/Coder/pull/139) "run the live boot gate at PR time". Before this, the only test that started a real workspace ran **after** merge, where it could not block anything, and a test at merge time would have started the already-live version, not the proposed one. PR 139 pushes a short-lived template version for the pull request and boots that. Its stated cost: "Every PR touching a template now boots a real workspace against production Coder (~15 min, real resources)".
- **2026-08-03, MERGED:** PR [141](https://github.com/IronbellyOrg/Coder/pull/141) "trusted PR-scoped candidate boot". Same-repository pull requests publish one inactive candidate version and fork pull requests are rejected before any secret is loaded. This is the start of the candidate lifecycle that September's promotion reuses.
- Both pull requests record that **branch protection was not available**: "Infeasible on the current plan" because the repository is private on a plan without that feature. Until that changes, a failing check is the only thing that stops a merge.
- Automated pull requests: four Debian package refreshes and two IronClaude bumps.

### September 2026: the biggest month, mostly CI and Orca (423 commits, 91 merged pull requests)

**The gap.** No pull request merged between 2026-08-03 and 2026-09-11 (39 days). Only 26 commits landed on `main` in the first ten days of September, most of them on a feature branch later merged as one pull request.

**What drove the volume.** Of the 313 non-merge commits in September, 76 change only planning and record folders (`.dev/`, `_bmad-output/` and similar). Many pull requests are titled "docs: preserve ..." or "docs: add ..." (PRs 225, 226, 227, 235, 274 and others): agents save their plans, debates and reviews into the repository. The commit count measures how much was written down, not how much the workspace changed.

The real work falls into five groups.

**Group 1: evidence that cannot lie (September 11 to 23).**
- PR [151](https://github.com/IronbellyOrg/Coder/pull/151) (2026-09-11) starts a "reliability" track: every candidate and build result gets a record that says which exact code it came from, and a route inventory lists every workflow route.
- PR [173](https://github.com/IronbellyOrg/Coder/pull/173) (2026-09-18) removes 5,200 lines of workflow and test code, described as behaviour-preserving.
- PRs 175, 183 (2026-09-19 and 22): CI timing history. PRs 219, 224, 229, 230, 257, 260 (September 25 to 30): make CI faster (build cache, parallel cells, small and big runner pools).
- PRs 210 to 212 (2026-09-25): CI evidence moves from GitHub to an in-house store ("Artifact Keeper"). Reason, from its document: "GitHub `CreateArtifact` is quota-blocked for this org".

**Group 2: Orca comes into the workspace (September 16 to 30).** Orca is the tool that runs and watches several agent sessions in one workspace.
- PRs 160 and 168 (2026-09-18): Orca is "re-landed with verified package and pinned image layer", as an opt-in profile.
- PR 169 (2026-09-18): a real failure. Workspaces could not be created on the Sysbox runtime ("setting up ID-mapped mount ... no such file or directory"). The image had 78 layers and a 76-layer image started. The fix removed 14 layers by grouping copy steps. The pull request says plainly: "This does not fix the upstream runtime bug."
- PR 176 (2026-09-19): "orca web app 404 + restore code-server button". The code-server button had disappeared and was restored.
- PR 203 (2026-09-25): two-click pairing with the Orca phone app. PR 206: each workspace gets its own Orca web address.
- PR [207](https://github.com/IronbellyOrg/Coder/pull/207) (2026-09-25): IronClaude, BMad and SpecStory are set up on boot in the Orca profile. Before it, the three tools "were installed in every profile but never configured".
- PRs 199, 215, 253 (September 24 to 28): phone enrollment for new Orca workspaces, and fail-closed pairing when it is not enrolled.

**Group 3: how a person brings their keys (September 24).** PR [196](https://github.com/IronbellyOrg/Coder/pull/196) removes the dotfiles repository, the dotfiles token and the GitHub token form fields from AIDev02. Secrets come from Coder user secrets instead. The whole change is 2,888 lines smaller. See section 9 for the before and after.

**Group 4: sessions that can be named and resumed (September 23 to 25).** PR [222](https://github.com/IronbellyOrg/Coder/pull/222) (2026-09-25) activates ccsession (IronClaude's tool that names, lists and resumes Claude sessions) by moving the IronClaude pin to a version that installs it. Two days earlier, PR 189 (2026-09-23, title only) moved the shell hooks out of the AI environment file: "LLM-only .aienv, move shell hooks to bashrc".

**Group 5: test the exact thing you will release (September 27 to 29).**
- PR [243](https://github.com/IronbellyOrg/Coder/pull/243) (2026-09-27): start an Orca-profile workspace on every AIDev02 pull request.
- PR [248](https://github.com/IronbellyOrg/Coder/pull/248) (2026-09-28): the in-session proof. One real `claude -p` call runs inside a candidate workspace and must show three things: IronClaude's `/sc:help` works, the session record shows history, and the workspace defaults are present.
- PR [249](https://github.com/IronbellyOrg/Coder/pull/249) (2026-09-28): a release from `main` may only promote the candidate that was proven for exactly the merged code. See section 7.
- PR 250 (2026-09-28): model and telemetry settings are carried into Orca sessions.

**PROMOTED in September?** Yes, by direct push. I read the logs of the release runs on 2026-09-18 and 2026-09-19: they print "Attempting to push template 'VSCode-AIDev02'". At that commit the push workflow ran `coder templates push "$TEMPLATE_NAME" --directory ... -y`, which uploads whatever is in the folder and makes it the active version. That is the old blind push. The promotion change merged on September 28 and its own text says every release would be blocked "until a proof passes". The first promotion by name is in section 7.

**Also in September: AIDev01 gets its last two fixes (2026-09-19).** Commit `d2358274` and PR [180](https://github.com/IronbellyOrg/Coder/pull/180) stop the token leak into the boot log, retry partial checkouts, and install Claude Code in the image instead of at boot.

### October 2026: Orca becomes usable, restarts become survivable (310 commits, 108 merged pull requests)

28 of the 191 non-merge commits change only planning and record folders. 14 of the 108 merged pull requests are automated. A second author (account `clayphi`) starts merging on October 2 and accounts for 45 of the month's pull requests.

- **October 1 to 3: a standard place for agent work.** PR 266 creates `/home/coder/workspaces` on every start. PR 285: Orca's Create and Clone default to `~/workspaces`. PR 292: worktrees default to `~/workspaces/worktrees`.
- **October 2: settings reach running workspaces without a rebuild.** PR [282](https://github.com/IronbellyOrg/Coder/pull/282): "Today `defaults.sh` is baked into the image, so an env change only reaches new or rebuilt workspaces". After it, a merge to `main` installs the new defaults in every running workspace, and a stopped one catches up within an hour of starting. PR 284 makes sure the restore at start cannot outwait its 30 second limit.
- **October 2 and 23: one key for every provider.** PR 279 (October 2): the gateway key is exported under one name only, `ANTHROPIC_API_KEY`. PR 365 (October 23) goes further: "derive every provider key from LITELLM_API_KEY via a root-owned claude wrapper", so one variable sets the Anthropic, OpenAI, Gemini and Google keys. PR 293 (October 3): model names follow tier aliases.
- **October 5 and 6: sessions at the terminal.** PR 299: Claude Code 2.1.133 to 2.1.289 for per-tier context windows. PR 300: a new terminal asks for a session name. October 20, PR 349: the terminal prompt lists this folder's saved sessions.
- **October 8: two defaults change.** PR [311](https://github.com/IronbellyOrg/Coder/pull/311) makes Sysbox the default runtime for new workspaces (no change to existing ones). PR [322](https://github.com/IronbellyOrg/Coder/pull/322) reduces the tooling choice to two: Default (Claude Code, Orca, IronClaude, BMad, SpecStory) and Minimal (Claude Code only).
- **October 8 and 9: phone enrollment and cleanup.** PRs 307, 312, 313, 315, 316, 319: enrollment every ten minutes, gated cleanup of network devices for deleted workspaces. The route inventory records honestly that "automated live enrollment NOT validated" and that an actual device delete was never demonstrated (issue 251 stayed open).
- **October 12 to 26: Orca is rebuilt from the team's own fork.** PR 331 (October 12): Orca is published from CI behind an approval. PRs 335, 337, 341 (October 13), 379 (October 25) and 387 (October 26): a series of pins, each one a fix (floating workspace, floating note save, editor save button, phone keeping saved tab names). PR 372 (2026-10-24): a weekly monitor for new upstream Orca releases.
- **October 20: the image rebuilds when any copied file changes** (PR 351). Before, some edits did not trigger a rebuild.
- **October 23: the `claude` wrapper** (PR 365). Every `claude` call gets its credentials from one variable, set by a root-owned wrapper.
- **October 25: a restart no longer breaks the editor or Orca.** PR [381](https://github.com/IronbellyOrg/Coder/pull/381). See section 8.
- **October 26 and 27: code search moves to codegraph.** PR 396 bakes `codebase-memory-mcp` (October 27). Three days later PR [420](https://github.com/IronbellyOrg/Coder/pull/420) bakes codegraph 1.6.2 and PR 422 retires Serena from the core bundle.
- **October 27: every Orca Claude launch goes through ccsession** (PR [400](https://github.com/IronbellyOrg/Coder/pull/400)). PR 401: ccsession tiers per user. PR 410 (October 28): tiers by Coder role.
- **October 28: `gh` and `docker buildx`** (PR 403). The Debian `gh` 2.46.0 lacked `gh pr checks --json`; it is replaced by the upstream release 2.102.1.

**Carried into November.** The create failures described under November first appear in the record on 2026-11-03 (issue [450](https://github.com/IronbellyOrg/Coder/issues/450)). Issue 450 also notes that the create steps "send `coder create` output to `/dev/null`", so an earlier failure of the same kind would not have been visible in CI logs. Whether it happened in October is UNVERIFIED.

### November 2026: clean stops, longer memory, and the create failure (193 commits, 78 merged pull requests)

22 of the 133 non-merge commits change only planning and record folders. 27 of the 78 merged pull requests are automated.

- **November 2 and 3: what the workspace remembers.** PR [441](https://github.com/IronbellyOrg/Coder/pull/441) (2026-11-03): Claude Code keeps session transcripts 90 days instead of 30, by a managed setting that no user or project can override. PR [434](https://github.com/IronbellyOrg/Coder/pull/434) (2026-11-02): SpecStory (a session capture tool) is removed, with a one-time cleanup. PR 435: code search, web search and library docs go through one gateway.
- **November 3: a workspace stops cleanly.** Issue [437](https://github.com/IronbellyOrg/Coder/issues/437) opened at 13:06 and closed at 21:22 the same day. PR [442](https://github.com/IronbellyOrg/Coder/pull/442) "stop Orca cleanly when the workspace stops". See section 8.
- **November 3: the codegraph migration ends.** PR [436](https://github.com/IronbellyOrg/Coder/pull/436) removes `codebase-memory-mcp` and adds a sweep that gives every checkout a codegraph index.
- **November 2 to 8: Orca built from the team's fork.** PR 429: the Orca package is built from IronOrca (the team's fork of Orca). PR 465 and 466: session history on by default, with a 15 day window. PRs 481, 482, 488, 489: nested workers allowed two levels deep.
- **November 4: all CI jobs on own runners** (PR 449), except four that must not be.
- **November 4 to 6: the create failure.** Issue [450](https://github.com/IronbellyOrg/Coder/issues/450) opened on 2026-11-04: "CI workspace builds fail ~30% with 'failed to read dockerfile: unexpected EOF'". All 45 failed CI starts since 2026-11-03 carried the same error. The cause was not known. PR 467 (November 6) makes the failure print itself; PR 470 (November 6) moves the 78 image inputs into a clean `image/` folder to test one guess. The changelog says of that guess: "an inference, not proven". Issue 450 was still open at the period end. **This is the open reliability problem of the year.**
- **November 5: tools people asked for.** PR 454: `make` and `pipx` on new workspaces (this is the last change to AIDev01). PR 456: `ruff` and Python `requests` in the image.
- **November 5: `claude` always goes through ccsession** (PR [458](https://github.com/IronbellyOrg/Coder/pull/458)). The New Terminal question is removed because "ccsession-orca now owns the session-name question".
- **November 5: one monitor for every pinned component** (PR 462). The first of its pull requests merge on December 2.
- **November 7: `strace` in every image** (PRs 475, 476), for tracing a hanging process.
- **November 8: BMad on first use.** PR 486 adds a `setup-bmad` skill. The changelog says: "its live behaviour is not yet verified".
- **November 11 to 27: agents that watch and coordinate.** PR 495 and 502: ccsession tiers 2b and 3. PR 523 (November 23): `cron` in the image and an issue-watcher entry at every boot. PR 526: the watcher runs every minute. PR 525: every Orca project gets a Coordinator branch, worktree and session. PR 549 (November 27): the Run ledger, a record of what sessions did, rebuilt every 30 minutes. PR 553: a restart starts no duplicate coordinator session.
- **November 26: Orca agent sleep is on by default** (PR 541, pin; PR 533 was the Orca change). An idle agent goes to sleep; a coordinator stays awake while a worker names it as parent.

### December 1 to 8, 2026: the monitors take over (17 commits, 16 merged pull requests)

- 11 of the 16 merged pull requests are automated, and 10 of those come from the new single upstream monitor (branches `auto/upstream/...` and `auto/release-verifier/...`). The first merged on 2026-12-02 (PRs 556, 557).
- PR 593 (2026-12-08): "gated Coder retirement and apt/IronClaude shadow coverage". The monitor gains a path to retire the older monitors.
- PR 562 (2026-12-03): the minimum Coder version becomes "a reviewed-release marker at 2.38.11".
- PR 595 (2026-12-08): a contract test fix for early-exit pipes.
- Last commit of the period: `e875a05ea`, 2026-12-08T12:42-06:00, the merge of PR 593.
- The release run for that commit (run `48133510543`) is a receipt I read myself: "Successfully promoted version ... to active for template VSCode-AIDev02" on 2026-12-08.

**Promotion by month.** Which of these merges reached the active template version, with receipts, is in section 7 (subsection "The cutover, from run records" and "Promotions by month"). Section 12 has the per-month counts of release runs.

## 4. AIDev01 to AIDev02

### Before: what AIDev01 was

Built 2025-07-14 to 2025-07-17 (18 commits in four days). A browser editor (code-server) on an unlocked `linuxserver/code-server:latest` image, with a boot chain of eight small services that fetched tools from the internet, a privileged container for nested Docker, and keys brought in through a personal dotfiles repository and a GitHub token typed into the create form. Its last content change was 2025-07-17. In 2026 its folder received five commits (one in March, one in May, two in September, one in November), of which four were fixes.

### Why it was replaced

The reasons were written down on 2026-01-28 in the legacy analysis and committed on 2026-04-18. Quoted from its "Known Limitations" section:

- "Privileged container mode required" and "PAT stored in container environment" (security).
- "External package availability (pip, npm)", "Network-dependent initialization", "No retry logic for failed installations" (reliability).
- "Complex S6 service orchestration", "Multiple marker file dependencies", "Difficult debugging of initialization" (maintenance).

The replacement specification set four goals: "reducing architectural complexity", "improving maintainability and reliability", "enhancing security posture", and adopting current Coder practice. Source: [LEGACY_TEMPLATE_ANALYSIS.md](https://github.com/IronbellyOrg/Coder/blob/main/docs/generated/LEGACY_TEMPLATE_ANALYSIS.md), [NEW_TEMPLATE_SPECIFICATION.md](https://github.com/IronbellyOrg/Coder/blob/main/docs/generated/NEW_TEMPLATE_SPECIFICATION.md).

One limit: these documents record the maintainers' view. No user survey or count of failed boots is in the repository.

### First appearance

- **Planned:** 2026-04-18 and 2026-04-20 (direct commits).
- **First commit on `main`:** 2026-05-20, `ca18d658`, which brought 1,197 files into git in one commit. Before that the template "existed only as untracked/uncommitted changes in the working tree" (its own commit message).
- **First pull request merged:** 2026-05-21 (PR 25).
- **First publication to the Coder server that I can show:** the release job succeeded on [run 26468229370](https://github.com/IronbellyOrg/Coder/actions/runs/26468229370), created **2026-05-26T18:47Z**, for the merge of PR 31. The job pushed with `-y`, so the AIDev02 version became active for anyone creating a workspace from that template. AIDev01 stayed available as a separate template.

### Tags

| Tag | Cut (UTC) | Points at | What it marks | What it does not mark |
|---|---|---|---|---|
| `aidev02-v1.0` | 2026-06-22T02:55Z | `6bce08f5` (merge of PR 92, 2026-06-19) | "contract gates + NFR13/T-17 green on main" | A workspace with a working home folder. The tagged tree has no startup script. |
| `aidev02-v2-m2` | 2026-07-09T18:28Z | `d1a1076c` (merge of PR 122, 2026-07-05) | "convergent hybrid AI-environment distribution" | Same gap. The startup fix (merged 2026-07-07) is not an ancestor of this tag. |

Both tags are signed. Both trees were checked with `git ls-tree -r <tag> -- templates/VSCode-AIDev02/scripts` (empty for both) and `git merge-base --is-ancestor 16d3aa28 aidev02-v2-m2` (not an ancestor).

### Rollout: when AIDev02 became the version people use

This is the weakest part of the record, and I separate what is shown from what is not.

**Shown by sources**

- AIDev02 was published and made active by a straight push on at least 27 occasions between 2026-05-26 and 2026-08-03 (release job successes: 7 in May, 14 in June, 5 in July, 1 in August), and on 40 more from 2026-09-11 to 2026-09-28. So from 2026-05-26 a new AIDev02 workspace used the latest merged code.
- Existing workspaces do not change until a person clicks Update. The changelog repeats this for each change: "Existing workspaces get it after the user clicks Update".
- AIDev01 was not retired during the period. It still exists on `main`, and it received a fix as late as 2026-11-05 (PR 454). A retirement runbook was written on 2026-05-30 (PR 62), and `scripts/aidev01-retire/` exists on `main`. Its README says "There is **no calendar deadline**: retirement is gated entirely on the active-workspace count reaching zero". The daily count is an operator log kept outside git, so this repository cannot say how many AIDev01 workspaces were still running.
- The create form today offers AIDev02 with two profiles (Default and Minimal) and Sysbox as the default runtime (PR 311 and PR 322, October 8 and 9).

**Not shown by sources**

- When people stopped using AIDev01. There is no adoption count anywhere in the repository.
- How many people use AIDev02. UNVERIFIED.
- That anyone other than the maintainers used it before October. UNVERIFIED.

**Honest summary.** AIDev02 was merged in May 2026, tagged in June and July, and pushed as the active template from May 26. The version a person would want to use, with a working home folder, a place for agent work, sessions that resume, and a clean stop, was assembled from July to November 2026. "BROADLY ADOPTED" cannot be claimed from this repository.

## 5. Repeatable setup

**What "repeatable setup" means here.** A workspace that comes out the same every time, built from files in git by a workflow anyone can inspect, instead of a machine that depends on what was installed by hand and what the internet served that morning.

### What preceded it

Before May 2026 the repository's workflow list held, by GitHub's own record of when each workflow file first appeared: the release orchestrator and its push, validate and detect helpers (all 2025-06-27) and a Tailscale connection test (2025-05-17). The legacy analysis of AIDev01, written in January 2026, describes the template as relying on "External package availability (pip, npm)" and "Network-dependent initialization", which means the workspace itself was not rebuilt to the same bytes. I did not read the 2025 workflow files, so what they tested is UNVERIFIED; what is shown is that the contract test workflow and the IronClaude monitor first appeared on 2026-05-25 and 2026-05-26.

### The `[1.3.0] 2026-05-19 "2026 Upgrade"` section, in plain words

The changelog says the 1.3 release "lands the M4 documentation contract": the operator runbook, a written contract for catalogue items, the security policy and the changelog itself. It also lands three technical things, each of which is a repeatability gain:

1. **The base image is locked to a digest.** "pins the workspace base image to the digest verified at 2026-05-17". Re-pinning is allowed only through a recorded procedure: "Do not float the tag."
2. **Processes survive a closed browser.** "FR10 acceptance: process survival across browser close, network loss, and laptop sleep, anchored by zellij PTY persistence". In plain words: the terminal multiplexer keeps commands running when the browser tab goes away.
3. **A notify-only check for configuration drift.** The `aidev-env-poll` daemon notices when the dotfiles repository moved on and "surfaces it via MOTD without auto-applying".

The section also states its own limits. The acceptance is "PASS-WITH-NOTES": the live evidence is "referenced rather than embedded". And the changelog says of earlier versions: "Versions prior to 1.3.0 predate the rolling-changelog discipline."

Source: [CHANGELOG.md](https://github.com/IronbellyOrg/Coder/blob/main/CHANGELOG.md), section `[1.3.0]`.

### How the record describes the build-up

The release folder holds 1,160 files: eight phase tasklists, a product requirements document dated 2026-04-29, a test design, and evidence folders. The reconciliation written on 2026-06-22 says the earlier status documents were stale and that a heavier release ceremony (signed identity tags, 24 hour observation windows, live onboarding sessions) was "effectively abandoned in favour of continuous CI hardening on `main`". Source: [RECONCILIATION-2026-06-22.md](https://github.com/IronbellyOrg/Coder/blob/main/.dev/releases/complete/v1.3-2026Upgrade/RECONCILIATION-2026-06-22.md).

### What "built by reviewed GitHub Actions" looks like at the end of the period

Read from [Dockerfile.coder](https://github.com/IronbellyOrg/Coder/blob/main/templates/VSCode-AIDev02/image/Dockerfile.coder) and the workflows at `origin/main`:

| Part of the build | How it is locked |
|---|---|
| Base image | `codercom/code-server:4.121.0-trixie@sha256:...` (tag and digest) |
| Debian packages | Each at an exact version (`curl=8.14.1-2+deb13u7` and so on). A weekly monitor opens a pull request when versions drift. |
| Claude Code | Exact version `@anthropic-ai/claude-code@2.1.335` |
| IronClaude | One commit, `IRONCLAUDE_GIT_SHA`, written to a provenance file and checked at build |
| uv | `ghcr.io/astral-sh/uv:0.11.8` |
| GitHub CLI | Upstream release tarball, checked against a SHA-256 value |
| Orca | A package built from the team's own fork, pinned by version and checksum |
| The image itself | Rebuilt when any file it copies in changes (PR 351, 2026-10-20) |

**Three corrections the record makes to a tidy story**

- Exact Debian pins were **relaxed** in May (changelog, FU-7): "Debian point-release rollover removes superseded versions from the active mirror, causing `apt-get install pkg=oldver` to fail". Then **restored** on 2026-06-02 (PR 76, "restore =version pins"), and a drift monitor was added the same day (PR 81). Pinning is a continuous job, not a one-time achievement.
- Building the image is slow and was worked on all autumn: cache (PR 229), parallel cells (PR 230), small and big runner pools (PR 257, PR 260).
- About 30% of CI workspace starts failed in early November 2026 with "failed to read dockerfile: unexpected EOF" (issue [450](https://github.com/IronbellyOrg/Coder/issues/450)). The cause was not found in the period. Repeats (3 in the validation workflow, 2 in the proof) hid most of it.

**Is it "repeatable" now?** The image is. Two workspaces built from the same template version get the same tools. What is not repeatable is the workspace **start**. Three failures in the year show a start depending on something outside the template: the provider download that timed out (March), the Sysbox layer limit that blocked creation until the image was made smaller (September), and the intermittent "unexpected EOF" of November, where the same template started a workspace one time and not the next.

## 6. Tools built into the workspace image

"Built into the image" means the tool is in the Docker image that every new workspace starts from, so it is there before anyone logs in and it does not depend on the network that morning. "Startup script" means it is put in place when the workspace boots.

**The baseline is stark.** On `main` today, the AIDev01 folder contains no mention at all of uv, ccsession, Orca, codegraph, Serena, zellij or starship (checked with `git grep -l -i -F <tool> origin/main -- templates/VSCode-AIDev01`: 0 files for each). AIDev01 installed SuperClaude (the public forerunner of IronClaude) at every first boot, by pip from the Python package index, after a loop that waited up to 30 seconds for the network. None of the tools below existed in the workspace in January 2026.

| Tool | In January 2026 | Moved in | How | Source |
|---|---|---|---|---|
| IronClaude (then SuperClaude) | Installed at boot from the Python package index, unpinned | Pin added 2026-05-25 and merged 2026-05-26 (PR 31); switched from pipx to uv 2026-06-28 (PR 110) | Built into the image, locked to one commit (`IRONCLAUDE_GIT_SHA`), installed with `uv tool install`. A provenance file in the image records which commit. The pin line has changed in 70 commits on `main` through 2026-12-08. | [PR 27](https://github.com/IronbellyOrg/Coder/pull/27), [PR 31](https://github.com/IronbellyOrg/Coder/pull/31), [PR 110](https://github.com/IronbellyOrg/Coder/pull/110) |
| Claude Code | Installed at boot as the unprivileged user, which failed with a permissions error | 2026-09-19 for AIDev01 (installed in the image as root); in AIDev02 from the first commit, exact version | `npm install -g @anthropic-ai/claude-code@<version>`. Since 2026-10-23 a root-owned wrapper sets credentials; since 2026-11-05 every call goes through ccsession. | [PR 180](https://github.com/IronbellyOrg/Coder/pull/180), [PR 365](https://github.com/IronbellyOrg/Coder/pull/365), [PR 458](https://github.com/IronbellyOrg/Coder/pull/458) |
| uv | Not present | 2026-06-28 | Copied from `ghcr.io/astral-sh/uv:0.11.8` | [PR 110](https://github.com/IronbellyOrg/Coder/pull/110) |
| ccsession (names, lists and resumes Claude sessions; made by IronClaude) | Not present | Activated 2026-09-25; new terminals use it from 2026-10-06; all `claude` calls from 2026-11-05 | Not a separate install: it arrives inside IronClaude, and the template routes launches through it (`ccsession-orca`). | [PR 222](https://github.com/IronbellyOrg/Coder/pull/222), [PR 300](https://github.com/IronbellyOrg/Coder/pull/300), [PR 400](https://github.com/IronbellyOrg/Coder/pull/400), [PR 458](https://github.com/IronbellyOrg/Coder/pull/458) |
| Orca (runs and watches several agent sessions) | Not present | First template commit 2026-09-16; re-landed with a pinned package 2026-09-18; default profile 2026-10-09 | Built into the image as a pinned package. Since 2026-11-02 built from the team's own fork (IronOrca). | [PR 168](https://github.com/IronbellyOrg/Coder/pull/168), [PR 322](https://github.com/IronbellyOrg/Coder/pull/322), [PR 429](https://github.com/IronbellyOrg/Coder/pull/429) |
| codegraph (code index for agents) | Not present | 2026-10-30 | Built into the image from a verified release tarball, telemetry and update checks off. A start-up sweep gives every checkout an index. | [PR 420](https://github.com/IronbellyOrg/Coder/pull/420), [PR 436](https://github.com/IronbellyOrg/Coder/pull/436) |
| Serena and codebase-memory-mcp (older code memory tools) | Not present | Added 2026-07-04 and 2026-10-27; removed 2026-10-30 and 2026-11-03 | Came and went: both were replaced by codegraph. | [PR 422](https://github.com/IronbellyOrg/Coder/pull/422), [PR 436](https://github.com/IronbellyOrg/Coder/pull/436) |
| MCP servers (code search, web search, library docs) | Not present | Bundle added 2026-06-30; replaced by one gateway entry 2026-11-03 | Registered at boot. Since November one entry (`litellm`) serves all three, with each person's own key filled in at connect time. | [PR 113](https://github.com/IronbellyOrg/Coder/pull/113), [PR 435](https://github.com/IronbellyOrg/Coder/pull/435) |
| GitHub CLI | Not installed by AIDev01 (no mention in its build file or boot scripts); the Debian 2.46.0 package in AIDev02 until October | 2026-10-28 | Upstream release tarball, SHA-256 checked. Reason: the Debian 2.46.0 "has no `gh pr checks --json`". | [PR 403](https://github.com/IronbellyOrg/Coder/pull/403) |
| Dotfiles (personal settings repository) | Required: the only way to bring keys | Removed from AIDev02 on 2026-09-24 | Replaced by Coder user secrets. Central non-secret defaults are pushed to running workspaces from 2026-10-02. | [PR 196](https://github.com/IronbellyOrg/Coder/pull/196), [PR 282](https://github.com/IronbellyOrg/Coder/pull/282) |
| `make`, `pipx` | `pipx` on AIDev01; neither pinned in the AIDev02 image before November | 2026-11-05 | Debian packages at exact versions. `make` also added to AIDev01. | [PR 454](https://github.com/IronbellyOrg/Coder/pull/454) |
| `ruff`, Python `requests` | Not present | 2026-11-05 | `ruff` by uv at an exact pin; `requests` as a Debian package. | [PR 456](https://github.com/IronbellyOrg/Coder/pull/456) |
| `strace` | Not present | 2026-11-07 | Debian package at an exact pin, for tracing a hanging process. | [PR 475](https://github.com/IronbellyOrg/Coder/pull/475) |
| `cron` | Not present | 2026-11-23 | Debian package. The issue watcher runs from it every minute. | [PR 523](https://github.com/IronbellyOrg/Coder/pull/523), [PR 526](https://github.com/IronbellyOrg/Coder/pull/526) |
| `docker buildx` | Not present | 2026-10-28 | Debian package at an exact pin. | [PR 403](https://github.com/IronbellyOrg/Coder/pull/403) |

Dates are the first commit on `main` that contains the install step, found with `git log origin/main --reverse -S'<text>' -- templates/VSCode-AIDev02/Dockerfile.coder templates/VSCode-AIDev02/image/Dockerfile.coder`. Where that landed in a named pull request, the pull request is linked.

### The `auto/ironclaude-bump-*` mechanism

**What it is.** IronClaude is installed in the workspace image from one commit of IronClaude's `master` branch. When IronClaude changes, the image must be rebuilt with the new commit. A daily workflow does the first step of that by opening a pull request.

**How it works**, read from [ironclaude-upstream-monitor.yml](https://github.com/IronbellyOrg/Coder/blob/main/.github/workflows/ironclaude-upstream-monitor.yml):

1. Every day at 06:00 UTC it asks GitHub for the latest commit on IronClaude's `master`.
2. It reads the pinned commit from one line in the image build file (`ARG IRONCLAUDE_GIT_SHA=`).
3. If they differ, it creates a branch named `auto/ironclaude-bump-<first 7 characters of the new commit>`, changes that one line, and also refreshes IronClaude's codegraph block in the seed `CLAUDE.md`.
4. It **proves the new commit installs**: it runs the exact install step in the base image and checks `superclaude --version`.
5. If the proof passes it opens a normal pull request. If the proof fails it opens a **draft** pull request with a `needs-build-proof` label, which cannot be merged by accident.
6. A person reviews and merges. The merge rebuilds the image through the normal release path.

**When it started.** The workflow was registered on 2026-05-26 (GitHub workflow list). Its first bump pull requests merged on **2026-06-18** (PR 91). Since then **59 such pull requests merged** through 2026-12-08, the latest PR [600](https://github.com/IronbellyOrg/Coder/pull/600).

**Two failures that shaped it**

- **It silently did nothing for three weeks.** The GitHub API call failed on the self-hosted runner, the workflow caught the error, exited green, and skipped the comparison. The pin fell 93 commits behind before someone noticed (PR [83](https://github.com/IronbellyOrg/Coder/pull/83), 2026-06-16). Fix: the failure is now printed as a warning and written to the run summary (PR [85](https://github.com/IronbellyOrg/Coder/pull/85)).
- **It merged a broken version.** One bump (commit `a97dfb2`) crashed on install, but its pull request had only a checklist, and automated pull requests cannot be gated by required checks on that GitHub plan. Fix: prove the install before opening (PR [108](https://github.com/IronbellyOrg/Coder/pull/108), 2026-06-28). The install method also moved from pipx to uv because pipx "crashed intermittently".

**What it means for the year.** Every IronClaude improvement that lane 1 and lane 2 record reached the workspace image within about a day of merging to IronClaude's `master`, once a person merged the bump pull request. Before this, the workspace had whatever SuperClaude version the package index served at boot. Bump pull requests merged per month: June 5, July 5, August 2, September 10, October 13, November 23, December 1 (59 in total through 2026-12-08).

**A merged bump is not yet a promoted one.** Each bump merge changes the image, so it goes through the same release path as any template change (section 7). Whether a given bump reached the active template version depends on that path.

**Limit.** The proof covers the install step only. Its own comment says: "this proof covers the install boundary ONLY". Whether the new IronClaude version works inside a session is checked by the separate in-session proof (section 7), and only from 2026-09-28.

## 7. Testing the exact candidate before promotion

### What was promoted before this existed

Until 2026-09-28 a merge to `main` ran `coder templates push "VSCode-AIDev02" --directory ... -y`. That uploads the folder and makes it the active version. Nothing started a workspace with that code first. I confirmed this two ways: the push workflow at the last September commit contains that command, and the release logs of 2026-09-18 and 2026-09-19 print "Attempting to push template 'VSCode-AIDev02'". On my count this happened **40 times between 2026-09-11 and 2026-09-28**, and 28 times between March and August where job conclusions could be read.

### The failures that made it necessary

Each of these reached `main`, and most reached the active template.

| Date found | What escaped | Why the checks missed it |
|---|---|---|
| 2026-07-06 | The startup script was never connected. A fresh AIDev02 workspace came up without its configured home folder. | The deviation check had flagged it on 2026-05-17; the release sign-off on 2026-06-22 dropped the finding and certified zero drift. The acceptance measured counters ("27 gates green") "not as-built behaviour". |
| 2026-07-09 | The catalogue (IronClaude, Claude Code tile, Vibe Kanban) "was authored but never mounted", so none of it rendered on boot. | Same class as above: files existed, nothing invoked them. |
| Early August | The code-server button was missing from the workspace, and tools that were installed could not be used. | Two causes, both named in the verdict. First: "No runtime signal reaches the merge decision", because the only test that started a workspace ran after merge. Second: the static tests checked that forbidden things were absent, never that required things were present. |
| 2026-09-18 | Workspaces could not be created on the Sysbox runtime (image too many layers). | A runtime-only failure. Found when a workspace was actually started. |
| 2026-09-19 | The Orca web app returned "404"; the code-server button had disappeared again. | PR 176. Runtime only. |

Sources: [PIPELINE-ESCAPE-ROOT-CAUSE.md](https://github.com/IronbellyOrg/Coder/blob/main/.dev/troubleshoot/ironclaude-pipeline-escape-20260706/PIPELINE-ESCAPE-ROOT-CAUSE.md) (2026-07-06), [VERDICT-INDEX.md](https://github.com/IronbellyOrg/Coder/blob/main/.dev/troubleshoot/pipeline-escape-verified-2/VERDICT-INDEX.md) (early August), [PR 128](https://github.com/IronbellyOrg/Coder/pull/128), [PR 169](https://github.com/IronbellyOrg/Coder/pull/169), [PR 176](https://github.com/IronbellyOrg/Coder/pull/176).

The August verdict names the escape "over-determined": fixing only the missing runtime test, or only the missing presence checks, would not have been enough. Both were needed.

### How the pipeline works now

Read from [coder-template-main.yml](https://github.com/IronbellyOrg/Coder/blob/main/.github/workflows/coder-template-main.yml), [coder-ci-push.yml](https://github.com/IronbellyOrg/Coder/blob/main/.github/workflows/coder-ci-push.yml) and the [route inventory](https://github.com/IronbellyOrg/Coder/blob/main/.github/coder-automation-routes.yaml).

**Step 1. On a pull request that touches AIDev02**

1. `publish_pr_candidate` pushes the pull request's own code as an **inactive** template version named `pr-<number>-<commit>-<run>-<attempt>`. It is not active, so nobody's new workspace uses it.
2. `coder-ci-validate.yml` starts a real workspace **from that version** (two runtimes, two seeds), and tears it down.
3. `coder-ci-orca-boot.yml` starts an Orca-profile workspace from its own candidate.
4. `coder-ci-orca-proof.yml` starts a workspace and runs **one real model call**: `claude -p` under Orca's own environment. It must show three rows pass: IronClaude (`/sc:help` is registered and runs without error), the session record, and the workspace defaults (gateway address and key present, values never printed). Any incomplete row fails the job.
5. A passing proof **keeps** its candidate and marks it with the exact tree hash of `templates/VSCode-AIDev02`: `aidev-orca-proof:kept tree=<hash>`.
6. `archive_pr_candidate` archives the `pr-` candidate and proves nothing is left behind.

In parallel, `coder-ci-aidev02-contract.yml` builds the image and runs the contract tests against it (96 test scripts on `main` at the period end, numbered T1 to T85 with letter suffixes). This is where "is the tool in the image" and "does the stop script shut Orca down in order" are checked.

**Step 2. On the merge to `main`**

1. `find_proven_candidate` computes the tree hash of `templates/VSCode-AIDev02` at the merge commit and looks for a kept candidate with exactly that marker.
2. If the pull request's proof candidate matches (the usual case, because a merge that does not change the folder keeps the same tree), it is used. **No new proof is run.**
3. If nothing matches, `orca_proof` runs the full proof again on the merge commit.
4. `push_templates` may now promote. It refuses unless: the ref is `main`, the checked-out commit equals the merge commit, exactly one version has the expected name and ID, that version is inactive and not archived, and its message carries the marker for **this** checkout's tree hash. It promotes by name, then checks that exactly one active version exists and that it is the promoted one.
5. If the check fails, it prints the previous active version with the command to roll back. Nothing rolls back automatically.

This is the meaning of the README sentence "Promotes the candidate proven for the merged template tree; it is not a blind push of every template". The identity used is the **tree hash** (the content of the template folder), not the commit, so a merge that changes only documentation does not need a new proof.

**Step 3. Fail closed.** From the route inventory: "until an in-session proof passes, every VSCode-AIDev02 release from main is blocked, and so is any other template change in the same commit".

**AIDev01 is different.** It is still pushed directly with `-y` ("AIDev01 (deprecated) pushes as before", PR 249).

### The cutover, from run records

| Moment | Run | UTC time |
|---|---|---|
| Last direct push of AIDev02 | [36440004906](https://github.com/IronbellyOrg/Coder/actions/runs/36440004906) | 2026-09-28T14:58Z |
| First release through the new path | [36462222306](https://github.com/IronbellyOrg/Coder/actions/runs/36462222306) | 2026-09-28T18:01Z |

The first run promoted `proof-5201aae5bf87-36458958083-1`, a candidate named by the proof workflow. Which pull request that proof ran for was not traced. PR 249 had said its own proof "is expected red" until the model-default work landed, and the first promotion followed three hours after PR 249 merged, so something made a proof pass in between; what it was is UNVERIFIED. Two more promotions followed the same week: run [36475005655](https://github.com/IronbellyOrg/Coder/actions/runs/36475005655) at 2026-09-28T19:50Z and run [36650599723](https://github.com/IronbellyOrg/Coder/actions/runs/36650599723) at 2026-09-30T00:29Z.

### Promotions by month

I read the log of 149 of the 150 release runs that went through the new path (2026-09-28 to 2026-12-08). One log download failed and that run is unknown. The count comes from the line the Coder server prints, not from job conclusions.

| Month | Real promotions | Of those: pull request proof reused (`proof-`) | Of those: fresh proof on `main` (`main-`) | Verified no-ops ("already released") | Unknown |
|---|---|---|---|---|---|
| September (from the 28th) | 3 | 3 | 0 | 0 | 0 |
| October | 72 | 54 | 18 | 0 | 1 |
| November | 60 | 33 | 27 | 1 | 0 |
| December (to the 8th) | 11 | 4 | 7 | 2 | 0 |
| **Total** | **146** | **94** | **52** | **3** | **1** |

- **First promotion:** [run 36462222306](https://github.com/IronbellyOrg/Coder/actions/runs/36462222306), 2026-09-28T18:01Z.
- **Last promotion in the period:** [run 48142393099](https://github.com/IronbellyOrg/Coder/actions/runs/48142393099), 2026-12-08T19:28Z. The active template version changed 146 times in 72 days, on 46 distinct days.
- **Unknown run:** [37947677610](https://github.com/IronbellyOrg/Coder/actions/runs/37947677610), 2026-10-09T14:54Z. Its log could not be downloaded.

**What the two candidate kinds mean.** A `proof-` name means the pull request's own proof was reused: the merged template folder was identical to what the proof had already run on. A `main-` name means no kept candidate matched, so the full proof (one real model call) was run again on the merge commit before promotion. In September every promotion reused a pull request proof. From late October about a third to a half of releases needed a fresh proof on `main`. I did not establish why; the workflow design allows for it whenever a merge changes the template folder relative to the pull request's head.

**Reading the number.** 146 promotions is a count of releases, not of distinct features. Automated IronClaude bumps account for a large share of October and November merges (13 and 23), and each one that changed the image was released through this path.

### What it still does not prove

All from the route inventory's `accepted_limitation` fields and the pull requests, in their own words or close paraphrase.

1. **Only one runtime is proven.** The proof and the Orca boot run on `dind-sidecar` only. Sysbox, which since 2026-10-08 is the **default** for new workspaces, is "informational (continue-on-error)" in validation and is not covered by the in-session proof at all. PR 311, which made Sysbox the default, says: "No new tests or CI-policy changes".
2. **One profile, one seed, one model call.** The proof runs the `orca` profile with a blank repository and one `claude -p` call. It does not use the Minimal profile, a real repository, a long session, or a second model.
3. **It proves the session starts, not that work succeeds.** The three rows are "registered and invoked", "history present" and "address and key present".
4. **It does not prove the workspace start is reliable.** Issue 450: about 30% of CI workspace starts failed in early November with "failed to read dockerfile: unexpected EOF". The workflows retry, so a proof can pass on its second or third attempt.
5. **Trust is by repository access.** "a same-repo PR holds CODER_SESSION_TOKEN and could plant a kept candidate for its own tree ... (no signing)". Fork pull requests get no runtime validation at all.
6. **No branch protection.** On the GitHub plan in use, a required check cannot be enforced (403 on the protection API). A red check stops a merge only because a person respects it. The route inventory notes: "main has no branch protection on the current plan".
7. **The gateway handshake is skipped without a key.** The `gateway-handshake` row is `SKIPPED (no-key)` "until a CI workspace holds a key" (changelog). So code search and web search through the gateway are not proven in CI.
8. **Changing a profile on an existing home is not tested.** "live reprofile (ai-pair <-> orca on one HOME) is descoped from CI".
9. **Evidence is short-lived.** Proof ledgers and boot ledgers are kept 7 days. "raw transcripts stay in the workspace". "the promote log line names the proof run ID, which outlives the 7-day evidence retention". GitHub also stops serving run logs after about 90 days (I received HTTP 410 for May runs), so the receipts of March to August can no longer be read in full.
10. **Proof jobs share one queue.** "one concurrency queue ... shared by PR proofs and main fallback proofs: a newer queued run replaces an older pending one, so a main proof can show cancelled and need rerun all jobs". A related gap was already fixed: the change detector now widens its diff base "so a replaced queued run is not lost" (PR [324](https://github.com/IronbellyOrg/Coder/pull/324), 2026-10-09).
11. **A failed post-check needs a person.** Rollback is manual: the failed check "prints the prior active version for a manual rollback; nothing is rolled back automatically".

## 8. Recoverability across restarts

A "restart" here means a workspace is stopped and started again. The container is thrown away each time; what is on the three persistent volumes (the home folder, the workspace folder and, on one runtime, the Docker data) stays. An "update" is heavier: the template version changes, the image is rebuilt and the container is replaced.

### Before and after

| What a restart or update used to lose | What recovery now keeps | What it still cannot recover | Evidence |
|---|---|---|---|
| **Running commands when the browser tab closed.** Before 1.3.0 the acceptance for this was only planned. | Commands keep running under the terminal multiplexer (zellij) across "browser close, network loss, and laptop sleep". Merged in the 1.3.0 work (May 2026). | The live evidence for this was "referenced rather than embedded" at 1.3.0. A lost network is not the same as a stopped workspace: a stopped workspace still ends every running process. | [CHANGELOG.md](https://github.com/IronbellyOrg/Coder/blob/main/CHANGELOG.md), section 1.3.0 |
| **The home folder itself was never set up on a fresh AIDev02 workspace** (July 2026). The startup script that copies defaults into the home folder was never connected, so a new volume stayed empty of settings. | Startup script connected 2026-07-08; defaults are copied into the home folder only if absent, so a person's own edits are kept. | Merged and tested on a fresh CI workspace. Both 2026 tags predate it. | [PR 125](https://github.com/IronbellyOrg/Coder/pull/125), [PR 127](https://github.com/IronbellyOrg/Coder/pull/127) |
| **After an update, the browser editor would not start.** It trusted a saved process record from the previous start, saw that the process number now belonged to something else, and gave up with "launch failed; Browser not accepted". | A record whose process has a different start time is treated as stale and a fresh service starts (PR 381, 2026-10-25). | The fix was shown locally and in CI. Whether open editor tabs and unsaved buffers survive an update is not addressed by the pull request. UNVERIFIED. | [PR 381](https://github.com/IronbellyOrg/Coder/pull/381) |
| **After an update, Orca refused to start.** Each image build baked a new machine identity, so Orca believed its data folder belonged to "another machine" and refused. A person had to delete a lock file by hand. | One machine identity per workspace, derived from the workspace id, so Orca reclaims its own lock (PR 381). | Orca settings and pairing data are kept. A lock held by a live other process is still refused, on purpose. | [PR 381](https://github.com/IronbellyOrg/Coder/pull/381) |
| **A stop killed Orca without warning, so the next start paused all agent restores** until someone ran a resume command by hand. Nothing in the template stopped Orca, and the container was killed before any stop script could run. | A stop script shuts Orca down in order, and the container gets 45 seconds to run it. A normal stop takes about 3 seconds. Agent tabs come back without a click (PR 442, 2026-11-03). | Three limits, in the pull request's and changelog's own words. (1) The update that installs this version still removes the old container without a grace period; only stops after that are protected. (2) The proof that restores resume used a "stand-in" to arm the pause state, because "locally every restore was a fresh launch". (3) A hard kill (host loss, forced stop) is not a clean stop. | [PR 442](https://github.com/IronbellyOrg/Coder/pull/442), [issue 437](https://github.com/IronbellyOrg/Coder/issues/437) |
| **Session transcripts were deleted after 30 days** by Claude Code's default. | Kept 90 days by a managed setting that no user or project can override (PR 441, 2026-11-03). | "transcripts the 30-day sweep already deleted are not recovered". A transcript is a record of a conversation, not running state. | [PR 441](https://github.com/IronbellyOrg/Coder/pull/441) |
| **A session had no name, so it could not be resumed by name.** | Sessions are named, listed and resumed with ccsession. A new terminal lists this folder's saved sessions (2026-09-25 to 2026-11-05). | ccsession resumes the conversation and its context. It does not restore shell state, background processes or unsaved editor changes. Whether Claude Agent Teams teammates use the wrapper "is not known" (changelog, entry for PR 455). | [PR 222](https://github.com/IronbellyOrg/Coder/pull/222), [PR 349](https://github.com/IronbellyOrg/Coder/pull/349), [PR 458](https://github.com/IronbellyOrg/Coder/pull/458) |
| **A setting changed centrally reached only new or rebuilt workspaces.** | Central defaults are pushed to every running workspace, and a stopped one catches up within an hour of starting; the pushed copy is restored at start (2026-10-02). | Already-running shells keep their old environment "until restarted or explicitly re-sourced". | [PR 282](https://github.com/IronbellyOrg/Coder/pull/282), [central-defaults-distribution.md](https://github.com/IronbellyOrg/Coder/blob/main/docs/operations/central-defaults-distribution.md) |
| **What a session did was recorded only in its own transcript.** | The Run ledger is rebuilt every 30 minutes from session records, and CI evidence (proof ledgers, boot ledgers) is kept 7 days in the in-house Artifact Keeper (2026-09-25, 2026-11-27). | Run ledger: the live check "on a released workspace" was "Not done" at merge (PR 549). CI evidence older than 7 days is gone. The proof's raw transcripts "stay in the workspace" and are not archived. | [PR 549](https://github.com/IronbellyOrg/Coder/pull/549), [PR 212](https://github.com/IronbellyOrg/Coder/pull/212), route inventory |

### Two wording notes

- The brief asked about "keep settings" and "run evidence archiving". The template has no feature with those names. The closest real things are the copy-if-absent rule for the home folder (a person's settings are never overwritten) and the two items in the last row.
- "Crash recovery" in this repository means the 1.3.0 process-survival work (row 1) and the stale-state fixes (rows 3 and 4). There is no snapshot or checkpoint feature that restores a workspace to an earlier moment.

### The unresolved recovery problem

Issue [450](https://github.com/IronbellyOrg/Coder/issues/450): about 30% of CI workspace starts failed in early November 2026 with "failed to read dockerfile: unexpected EOF". This is a failure to **start**, not a loss of data. The workflows retry (3 times in validation, 2 in the proof), which hides most of it. The cause was not found in the period and the issue was open at the period end. For a person it means a workspace start can fail for no reason tied to their work, and they must try again.

## 9. What people and agents could now do

Each row contrasts a concrete "before" with a concrete "after". Where the source says the change was not verified on a live workspace, that is stated.

| Before (manual, fragile or impossible) | After | Since | Limit stated by the source |
|---|---|---|---|
| **Bringing your keys.** Create a private GitHub repository, put keys in a `.env` file in it, create a token, then type the repository address, the token and a password into the create form. The token was printed into a boot log. | Run two commands once: `coder secret create github --env GH_TOKEN` and `coder secret create aienv --file ~/.env`. The create form has three fields left: repository, runtime, profile. `git clone` and `gh` work with no login. | PR [196](https://github.com/IronbellyOrg/Coder/pull/196), 2026-09-24 | AIDev02 only. AIDev01 kept the dotfiles method. |
| **Knowing which IronClaude you had.** Whatever the package index served at boot. | One commit, written into a provenance file in the image, with an update pull request each day IronClaude changes. | PR [31](https://github.com/IronbellyOrg/Coder/pull/31) (2026-05-26), first auto bump PR [91](https://github.com/IronbellyOrg/Coder/pull/91) (2026-06-18) | The bump proof covers install only. Each bump goes through the release path. |
| **Resuming a conversation.** No named sessions; a new terminal started fresh. | Start a session by name, list this folder's saved sessions at the terminal prompt, resume after a restart. | PR [222](https://github.com/IronbellyOrg/Coder/pull/222), PR [349](https://github.com/IronbellyOrg/Coder/pull/349), PR [458](https://github.com/IronbellyOrg/Coder/pull/458) | Whether Agent Teams teammates use the wrapper "is not known". |
| **Using more than one agent at once.** Not possible in the workspace: one terminal, one agent. | Orca runs and watches several agent sessions in tabs. A "Coordinator" session per project is created and relaunched by a five-minute check. | PR [168](https://github.com/IronbellyOrg/Coder/pull/168) (2026-09-18), PR [525](https://github.com/IronbellyOrg/Coder/pull/525) (2026-11-23) | That a first-prompt rename of the Coordinator session "is honoured" is "NOT VERIFIED" (PR 525). |
| **Checking agents from a phone.** Not possible. | Two-click pairing with the Orca app. | PR [203](https://github.com/IronbellyOrg/Coder/pull/203), 2026-09-25 | The route inventory: "phone-browser reachability waived/skipped"; automated enrollment of new workspaces "NOT validated". |
| **A release that broke a workspace.** Merged code was pushed and made active at once. A bad merge was live before any workspace started with it. | A pull request starts a real workspace from its own code. A release from `main` may only promote the candidate proven for exactly that code. | PR [139](https://github.com/IronbellyOrg/Coder/pull/139) (2026-08-03), PR [249](https://github.com/IronbellyOrg/Coder/pull/249) (2026-09-28) | See section 7 for what it still does not prove. |
| **Changing a default for everyone.** Each person edits their own machine, or waits for a rebuild. | A reviewed change to one file is installed in every running workspace within the hour. | PR [282](https://github.com/IronbellyOrg/Coder/pull/282), 2026-10-02 | Running shells keep the old environment until restarted. |
| **Losing work at a stop.** Agent restores paused after every restart until someone resumed them by hand. | A clean stop; agent tabs return without a click. | PR [442](https://github.com/IronbellyOrg/Coder/pull/442), 2026-11-03 | The first update after installing it is unprotected. |
| **A workspace that fights its own update.** Editor and Orca both failed after an update until a person removed files by hand. | Both start normally. | PR [381](https://github.com/IronbellyOrg/Coder/pull/381), 2026-10-25 | Shown locally and in CI. |
| **Where agent work lives.** Wherever a person or agent put it. | `/home/coder/workspaces` always exists; Orca's Create and Clone default to it; worktrees default to `~/workspaces/worktrees`. | PR [266](https://github.com/IronbellyOrg/Coder/pull/266), PR [285](https://github.com/IronbellyOrg/Coder/pull/285), PR [292](https://github.com/IronbellyOrg/Coder/pull/292) (October 1 to 3) | None stated. |
| **Finding code.** No code memory tool at all in January. | codegraph is in every image, and every checkout gets an index without a Claude session. | PR [420](https://github.com/IronbellyOrg/Coder/pull/420), PR [436](https://github.com/IronbellyOrg/Coder/pull/436) (October 30, November 3) | Serena and codebase-memory-mcp were added and removed inside four months on the way here. |
| **Keeping a record of what agents did.** Nothing after the transcript aged out at 30 days. | Transcripts kept 90 days. A Run ledger rebuilt every 30 minutes. | PR [441](https://github.com/IronbellyOrg/Coder/pull/441), PR [549](https://github.com/IronbellyOrg/Coder/pull/549) | Run ledger live check on a released workspace: "Not done" at merge. |
| **Agents that wait for a person to assign work.** A person opened each issue and launched each worker by hand. | An issue watcher runs from cron every minute and can launch workers. | PR [523](https://github.com/IronbellyOrg/Coder/pull/523), PR [526](https://github.com/IronbellyOrg/Coder/pull/526) (2026-11-23) | "the entry alone starts nothing": each repository's watcher is off until switched on. No live workspace check at merge. |

**What these rows do not show.** They show what became possible. They do not show how many people used each thing, or how much time it saved. The repository holds no such measure. The strongest evidence of real use inside the repository is indirect: PR 381 describes a live workspace that came up broken after an update and "was recovered by hand", and PR 442 describes live Orca behaviour with two real Claude agents across restarts.

## 10. Milestone table

Status words: proposed, merged, tagged, promoted, tested on real work, broadly adopted. "Promoted" below always means a receipt was read in the release run log or the release job succeeded on a push run.

| Date | Project (Coder) | Milestone | Previous constraint | Capability unlocked | Practical implication | Evidence status | Source URL | Limitation |
|---|---|---|---|---|---|---|---|---|
| 2026-01-28 | AIDev01 legacy analysis | Why replace AIDev01 is written down | No agreed list of AIDev01's problems | A design brief for the replacement | Later work could be checked against named goals | proposed | [LEGACY_TEMPLATE_ANALYSIS.md](https://github.com/IronbellyOrg/Coder/blob/main/docs/generated/LEGACY_TEMPLATE_ANALYSIS.md) | Committed to `main` only on 2026-04-18; maintainers' view, no user data |
| 2026-03-13 | AIDev01 | Provider version pinned to stop TLS timeouts | Every workspace start, stop and rebuild downloaded the provider from GitHub and could time out | Workspaces start without that download | Fewer failed starts | promoted | [commit 00c5672f](https://github.com/IronbellyOrg/Coder/commit/00c5672f) | Direct push, no pull request; one-line fix |
| 2026-05-20 | AIDev02 | First commit of AIDev02 on `main` | Work existed only as uncommitted files | The template is in git and can be reviewed and rebuilt | Everything later rests on this | merged | [commit ca18d658](https://github.com/IronbellyOrg/Coder/commit/ca18d658) | 1,197 files in one commit; not reviewable line by line |
| 2026-05-26 | AIDev02 | First release job success for AIDev02; IronClaude built into the image at one commit | Agent framework installed at boot from the package index | Same IronClaude in every workspace; a record of which commit | Repeatable agent behaviour | promoted | [run 26468229370](https://github.com/IronbellyOrg/Coder/actions/runs/26468229370), [PR 31](https://github.com/IronbellyOrg/Coder/pull/31) | Pushed with no workspace start test; the tagged tree later proved incomplete |
| 2026-05-19 (changelog date) | AIDev02 | `[1.3.0] 2026 Upgrade`: base image locked to a digest, process survival, operator runbook | Unlocked base image; no operator guide | Two builds of one version are the same | Troubleshooting became possible | merged | [CHANGELOG.md](https://github.com/IronbellyOrg/Coder/blob/main/CHANGELOG.md) | Acceptance "PASS-WITH-NOTES"; live evidence referenced, not embedded |
| 2026-06-18 | IronClaude updates | First automated IronClaude bump pull requests merge | IronClaude version drifted 93 commits behind unnoticed | New IronClaude reaches the image within about a day | Agents get fixes without anyone reinstalling | merged | [PR 91](https://github.com/IronbellyOrg/Coder/pull/91), [PR 83](https://github.com/IronbellyOrg/Coder/pull/83) | Proof covers install only; each bump goes through the release path |
| 2026-06-22 | AIDev02 | Tag `aidev02-v1.0` cut | No tagged milestone | A named point to refer to | Little: the tag marks green checks, not a working workspace | tagged | [tree at tag aidev02-v1.0](https://github.com/IronbellyOrg/Coder/tree/aidev02-v1.0/templates/VSCode-AIDev02) | Tagged tree has no startup script; the repository has no GitHub Release for it |
| 2026-06-28 | IronClaude updates | Monitor proves a new version before opening a mergeable pull request | A broken pin (`a97dfb2`) was merged from a checklist-only pull request | A version that will not install cannot be merged by accident | Fewer broken images | merged | [PR 108](https://github.com/IronbellyOrg/Coder/pull/108) | Draft state is the only block; no branch protection |
| 2026-07-08 | AIDev02 | Startup script connected; home folder set up at first boot | Fresh workspaces came up without their settings | A new workspace is configured on first start | A person logs in to a working environment | merged | [PR 125](https://github.com/IronbellyOrg/Coder/pull/125), [PR 127](https://github.com/IronbellyOrg/Coder/pull/127) | Proven on a CI workspace; both 2026 tags predate it |
| 2026-08-03 | Release pipeline | Real workspace test runs at pull request time, on the pull request's own code | The only runtime test ran after merge; could not block anything | A broken template is stopped before merge | Fewer broken releases | merged | [PR 139](https://github.com/IronbellyOrg/Coder/pull/139), [PR 141](https://github.com/IronbellyOrg/Coder/pull/141) | About 15 minutes of real resources per pull request; Sysbox arm informational |
| 2026-09-18 | Orca | Orca re-landed in the workspace with a pinned package (opt-in) | One terminal, one agent | Several agent sessions in tabs | Multi-agent work in one workspace | merged | [PR 168](https://github.com/IronbellyOrg/Coder/pull/168) | "Live Orca pairing/browser/sandbox acceptance is separate and not claimed" |
| 2026-09-19 | AIDev01 | Token leak into boot log stopped; Claude Code installed in the image | A personal token was printed into a plain log file at every boot | Safer logs; one less boot-time install | Security fix for the old template | merged | [PR 180](https://github.com/IronbellyOrg/Coder/pull/180) | AIDev01 only; token rotation is an owner action |
| 2026-09-24 | AIDev02 | Coder user secrets replace dotfiles and token fields | Private dotfiles repository and token typed into the create form | Two commands once; three form fields | Far less manual setup; fewer secrets in odd places | merged | [PR 196](https://github.com/IronbellyOrg/Coder/pull/196) | AIDev01 keeps the old method; the template README says user secrets need Coder server "2.37.1 or later", described as the tested version, "not a proved minimum" |
| 2026-09-25 | Evidence | CI evidence moves to in-house Artifact Keeper | GitHub artifact quota blocked for the organisation | Proof and boot ledgers are kept 7 days | Failures can be investigated | merged | [PR 212](https://github.com/IronbellyOrg/Coder/pull/212) | 7 day retention; raw transcripts not archived |
| 2026-09-25 | Sessions | ccsession activated; tools configured on boot in the Orca profile | No named sessions; tools installed but not configured | Start, list and resume sessions by name | Work continues after a restart | merged | [PR 222](https://github.com/IronbellyOrg/Coder/pull/222), [PR 207](https://github.com/IronbellyOrg/Coder/pull/207) | PR 222 test plan items were unchecked at merge |
| 2026-09-28 | Release pipeline | Release promotes only the candidate proven for the merged code | Any merge was pushed and made active at once | A release cannot go live unproven | Broken templates stop at the pull request | promoted | [PR 249](https://github.com/IronbellyOrg/Coder/pull/249), [run 36462222306](https://github.com/IronbellyOrg/Coder/actions/runs/36462222306) | Proof is one model call on one runtime and profile |
| 2026-10-02 | Settings | Central defaults pushed to running workspaces | A default reached only new or rebuilt workspaces | One reviewed change updates every running workspace | No rebuild to change a default | merged | [PR 282](https://github.com/IronbellyOrg/Coder/pull/282) | Running shells keep the old environment until restarted |
| 2026-10-08 and 09 | AIDev02 defaults | Sysbox default runtime; two profiles (Default, Minimal) | Four profiles; nested Docker by privileged sidecar | Simpler choice on the create form | Fewer decisions for a new person | merged | [PR 311](https://github.com/IronbellyOrg/Coder/pull/311), [PR 322](https://github.com/IronbellyOrg/Coder/pull/322) | Sysbox is not covered by the in-session proof |
| 2026-10-25 | Restart | Editor and Orca recover after an update | Both failed after an update until a person removed files by hand | An update leaves a working workspace | No manual repair after update | merged | [PR 381](https://github.com/IronbellyOrg/Coder/pull/381) | Shown locally and in CI; no fleet measure |
| 2026-10-27 | Sessions | Every Orca Claude launch goes through ccsession | Orca launched plain `claude`, skipping session naming and the model setting | All launches share one path | Sessions from any entry point are named | merged | [PR 400](https://github.com/IronbellyOrg/Coder/pull/400) | A command the user chose is never touched |
| 2026-10-30 | Code search | codegraph baked into every image | No code index in the workspace | Agents can look up code structure | Less guesswork about the codebase | merged | [PR 420](https://github.com/IronbellyOrg/Coder/pull/420), [PR 436](https://github.com/IronbellyOrg/Coder/pull/436) | Replaced two tools added months earlier |
| 2026-11-03 | Restart | Clean stop: stop script plus 45 second grace period | A stop killed Orca; restores paused until someone resumed them | Agent tabs return without a click | Restops stop costing manual recovery | merged | [PR 442](https://github.com/IronbellyOrg/Coder/pull/442), [issue 437](https://github.com/IronbellyOrg/Coder/issues/437) | The update that installs it is unprotected; pause state armed by a stand-in in the test |
| 2026-11-03 | Memory | Claude Code transcripts kept 90 days | Deleted after 30 days | Three months of session history | Older conversations can be reread | merged | [PR 441](https://github.com/IronbellyOrg/Coder/pull/441) | Already-deleted transcripts are not recovered |
| 2026-11-04 | Reliability | Issue 450 opened: about 30% of CI workspace starts fail with "unexpected EOF" | Hidden by retries | The problem has a name and a count | Known, unfixed | proposed | [issue 450](https://github.com/IronbellyOrg/Coder/issues/450) | Cause not found; open at period end; CI starts only |
| 2026-11-05 | Sessions | Every `claude` call goes through ccsession | Only some entry points did | One path for all launches | Consistent sessions | merged | [PR 458](https://github.com/IronbellyOrg/Coder/pull/458) | "permission checks off" for every routed call (changelog); Agent Teams path not known |
| 2026-11-23 | Agents | Issue watcher from cron; Coordinator session per project | A person assigned each issue and launched each worker | Agents can pick up and coordinate work | Less manual dispatch | merged | [PR 523](https://github.com/IronbellyOrg/Coder/pull/523), [PR 525](https://github.com/IronbellyOrg/Coder/pull/525) | Watcher off per repository until switched on; live checks not done at merge |
| 2026-12-02 | Maintenance | One upstream monitor opens its first pull requests | Several separate monitors, some of which failed silently | Every pinned component watched from one place | Drift is noticed | merged | [PR 556](https://github.com/IronbellyOrg/Coder/pull/556), [PR 462](https://github.com/IronbellyOrg/Coder/pull/462) | The monitor "never merges anything" |

**On "tested on real work" and "broadly adopted".** No row earns either status from this repository alone. The nearest evidence of real use is inside PR 381 (a live workspace broke and was recovered by hand) and PR 442 (live Orca with two real agents across restarts). Lane 4 (integration) and lane 5 (counts) hold the evidence of real work done on these workspaces.

## 11. Conflicting evidence and unresolved questions

Each item says what each source actually establishes, and which one I followed and why.

**1. Are the two 2026 tags "releases"?**

- The tag messages call themselves "v1.0 GA" and "V2-M2". PR 95 and PR 98 (2026-06-23 and 24) describe the v1.0 as shipped and archive the release folder as complete.
- The reconciliation of 2026-06-22 says a signed v1.0 tag had "never" been cut at that point, AIDev01 freeze was "not done", and that the heavier release ceremony was "effectively abandoned".
- The tagged trees themselves (checked with `git ls-tree` and `git merge-base`): neither contains a startup script. The startup fix merged on 2026-07-07 and is not an ancestor of the v2-m2 tag cut two days later.
- **What I follow:** the tag objects. They are tags, and "tagged" is their status. They are not evidence that a usable version was released. The repository has no GitHub Release for either tag.

**2. Did the tag date of v2-m2 (2026-07-09) come after the startup fix (2026-07-07)?**

- The dates say yes. The ancestry says the fix is not in the tag.
- **Resolution:** both are true. The tag was cut on July 9 on a branch merge made on July 5, which had branched before the fix. A tag date is not a content date. Anyone citing "v2-m2 includes the startup fix" would be wrong.

**3. The changelog's `[Unreleased]` section against the month-by-month record.**

- The changelog has exactly one dated release (`[1.3.0] 2026-05-19`) and one long `[Unreleased]` section holding changes from May to December.
- The pull request record dates the same changes precisely (for example "Orca agent restores no longer pause" is PR 442, merged 2026-11-03; the changelog gives no date).
- **What I follow:** the pull request merge dates. The changelog cannot be used to date anything after May 19. It also carries a note dated 2026-10-08 in the middle of the `Fixed` list, so it mixes dates within one section.

**4. The 1.3.0 changelog date (2026-05-19) against the first commit on `main` (2026-05-20).**

- The changelog section is dated one day before its content reached `main`.
- **Resolution:** not a conflict. The date marks the end of the planning and build work on a working branch. It should not be read as the day the upgrade merged.

**5. Is Sysbox or the Docker sidecar the default runtime?**

- `docs/deployment-guide.md` on `main` says: "AIDev02 default runtime `dind-sidecar`; Sysbox is the other arm (immutable after create)".
- PR 311 (merged 2026-10-08) says: "Make Sysbox the explicit default and first container-runtime option for new AIDev02 workspaces".
- The create form on `main` sets `default = "sysbox-runc"` and lists "Sysbox runc (default)" first. The template README agrees: "Sysbox by default; DinD sidecar as an alternative".
- **What I follow:** the code. Sysbox is the default. The deployment guide is stale on this point. This matters for section 7: the default runtime is the one the release proof does not cover.

**6. "Three profiles" or "four profiles", and which name is the default.**

- PR 128 (2026-07-09) added `profiles.yaml` with four profiles. PR 322 (2026-10-09) reduced the choice to two, Default and Minimal, with the stored value of Default kept as `orca`.
- **Resolution:** sequential change, not a conflict. Older documents that name `ai-pair-programming` or `agile-full` describe a state that ended on 2026-10-09.

**7. Was AIDev02 "released" between May and September?**

- Job conclusions show the release job succeeded on 28 runs between March and August and on 40 runs from September 11 to 28, and the September logs show a direct push of AIDev02.
- The full logs of the March to August runs can no longer be downloaded (HTTP 410), so for those I can show that the push job ran and succeeded, not the exact line it printed.
- **What I follow:** "promoted, shown by job conclusion" for March to August; "promoted, shown by log line" for September onward. The distinction is stated wherever the claim is made.

**8. How many IronClaude bump pull requests merged per month.**

- My first reading of the list gave June 4, July 4, September 9, October 10, November 16. A recount from the saved list gives June 5, July 5, September 10, October 13, November 23.
- **Resolution:** the recount is right; the first set was my error and has been replaced. The total of 59 was right both times.

**9. Commits in September: 423 or 449?**

- Counting with a plain `--until=2026-10-01` gives 449. Counting by each commit's own month, or with `T00:00:00Z` boundaries, gives 423.
- **Resolution:** 423 is right (section 12 explains the trap). Every count in this file now uses the explicit UTC boundaries.

**10. Promotions by name: which runs were real promotions and which were no-ops.**

- The workflow prints "Successfully promoted version" for a real promotion and "already released as the active version" for a verified no-op. Job conclusions cannot tell them apart.
- A first pass read 78 logs and then hit the GitHub API rate limit; it stored 72 failed downloads as "no line". A second pass, one stream at a time with a guard that records a failed download as failed, read 71 of those 72.
- **Final position:** 149 of the 150 runs on the new path were read. 146 were real promotions, 3 were verified no-ops, 1 is unknown. The first-pass "no line" results were discarded and are not counted anywhere. See "Promotions by month" in section 7.

**11. Promotions of a `main-` candidate although my job scan showed the proof job as "skipped".**

- 52 of the 146 read promotions are of a `main-...` candidate. By the workflow's design that name means a proof ran on `main` because no kept candidate matched the merged tree.
- My job scan seemed to show the proof job "skipped" on every run.
- **Resolved, in the receipts' favour.** The scan's filter kept only jobs named exactly `orca_proof`. When the reusable proof workflow actually runs, GitHub names its jobs `orca_proof / orca_proof` and similar, and the filter dropped them. The stored job strings for the `main-` promotion runs contain no bare `orca_proof=` entry, which is the signature of the reusable workflow having run. So a proof did run on `main` for those releases. The receipts are verified; my scan's per-run proof status was the faulty reading, and it is not used anywhere in this file.

## 12. Monthly counts

### Commits on `main` per month

Counted by committer date in UTC, at `origin/main` = `e875a05ea`.

| Month | All commits | Merge commits | Non-merge commits | Of those: planning and record folders only | Of those: template, CI, scripts, docs |
|---|---|---|---|---|---|
| January | 0 | 0 | 0 | 0 | 0 |
| February | 0 | 0 | 0 | 0 | 0 |
| March | 1 | 0 | 1 | 0 | 1 |
| April | 2 | 0 | 2 | 1 | 1 |
| May | 149 | 33 | 116 | 42 | 74 |
| June | 104 | 37 | 67 | 28 | 39 |
| July | 73 | 23 | 50 | 8 | 42 |
| August | 16 | 10 | 6 | 0 | 6 |
| September | 423 | 110 | 313 | 76 | 237 |
| October | 310 | 119 | 191 | 28 | 163 |
| November | 193 | 60 | 133 | 22 | 111 |
| December (to the 8th) | 17 | 1 | 16 | 0 | 16 |
| **Total** | **1,288** | **393** | **895** | **205** | **690** |

Exact command for one month (the others change only the dates):

```bash
git -C /home/coder/workspaces/Coder log origin/main --since=2026-09-01T00:00:00Z --until=2026-10-01T00:00:00Z --format='%H' | wc -l      # 423
git -C /home/coder/workspaces/Coder log origin/main --no-merges --since=2026-09-01T00:00:00Z --until=2026-10-01T00:00:00Z --format='%H' | wc -l   # 313
```

**A counting trap, for anyone who reruns this.** A plain `--until=2026-10-01` is read as "October 1 at the current time of day", so it leaks about a day of the next month into the count (September comes out as 449 instead of 423). Use the full `T00:00:00Z` form. Bucketing by each commit's own month gives the same answer:

```bash
TZ=UTC git -C /home/coder/workspaces/Coder log origin/main --since=2026-01-01 --format='%cd' --date=format-local:%Y-%m | sort | uniq -c
```

"Planning and record folders only" counts non-merge commits whose changed files all sit under `.dev/`, `_bmad-output/`, `_bmad/`, `.claude/`, `.agents/`, `.opencode/`, `.serena/`, `openspec/`, `claudedocs/` or `artifacts/`. The split is my own classification, by path, and is approximate: a commit that edits one workflow line and adds a planning file counts as template or CI.

### Merged pull requests per month, by merge date

```bash
gh pr list --repo IronbellyOrg/Coder --state merged --search "merged:2026-01-01..2026-12-09" --limit 1000 \
  --json number,title,mergedAt,author,headRefName --jq '.[] | [.number, .mergedAt[0:10], .author.login, .headRefName, .title] | @tsv'
# then: cut -f2 <file> | cut -c1-7 | sort | uniq -c
```

| Month | Merged | Automated (`auto/` branches) | By people | Template versions made active on the Coder server |
|---|---|---|---|---|
| January | 0 | 0 | 0 | 0 |
| February | 0 | 0 | 0 | 0 |
| March | 0 | 0 | 0 | 1 direct push |
| April | 0 | 0 | 0 | 0 |
| May | 31 | 0 | 31 | 7 direct pushes |
| June | 33 | 5 | 28 | 14 direct pushes |
| July | 18 | 5 | 13 | 5 direct pushes |
| August | 9 | 6 | 3 | 1 direct push |
| September | 91 | 11 | 80 | 40 direct pushes, then 3 promotions by name |
| October | 108 | 14 | 94 | 72 promotions, 1 run unknown |
| November | 78 | 27 | 51 | 60 promotions, 1 verified no-op |
| December (to the 8th) | 16 | 11 | 5 | 11 promotions, 2 verified no-ops |
| **Total** | **384** | **79** | **305** | 68 direct pushes, 146 promotions by name |

Pull request totals come from one saved list of 384 rows. Searching month by month gives May 32 and June 34: the search index and the list place one pull request on different sides of midnight each. The single list is the consistent source.

The last column counts runs of the release workflow on `main`. Before 2026-09-28 a success meant a direct push, counted by job conclusion (68 in all, including the March run whose log is gone). From 2026-09-28 the count is the printed promotion line, read from 149 of the 150 runs (section 7). A promotion happens only when the merged commit changes the AIDev02 folder, so it is smaller than the number of merged pull requests: many merges touch only planning records or workflows.

### What drove September and October

September's 423 commits and October's 310 are real work and paperwork together. In order of size:

1. **The Orca gap-closure sprint (September 24 to October 2, then October 12 to 25).** About 25 pull requests in September alone are named "Story x.y" of that sprint, plus the planning documents for it (PRs 205, 217, 220, 221, 223: a product requirements document, epics, architecture, a sprint plan).
2. **CI reliability and speed (all of September, into October).** "Track A" (PRs 151 to 156), CI timing history (PRs 175, 183), speed (PRs 219, 224, 229, 230, 257, 260), Artifact Keeper (PRs 210 to 212), and the release proofs (PRs 243, 245, 246, 248, 249, 250, 256).
3. **Saved planning records.** 76 non-merge commits in September and 28 in October change only record folders. Separate pull requests exist only to preserve them (PRs 225, 226, 227, 235, 274, 294, 346).
4. **Automated version bumps.** 25 of the 199 September and October pull requests.
5. **October's Orca fixes.** Many small pull requests, each a fix shipped as a new pinned package (PRs 302 to 310, 326, 336 to 341, 379 to 387).

**So commit count is a poor measure of value here.** The month with the clearest benefit to a person, November (clean stop, 90 day transcripts, one monitor), has 193 commits. August, with 16 commits, contains the change (run the real workspace test before merge) that later kept broken templates from going live. A better measure is the count of non-merge commits that touch template, CI or script files: May 74, June 39, July 42, August 6, September 237, October 163, November 111, December 16.

**Why the commit count is high inside one pull request.** A pull request merged with a merge commit brings every commit from its branch. One pull request can carry dozens of commits (for example PR 151, "Track A", merged on 2026-09-11, brought the 26 commits made on its branch in early September). The first-parent column of the history, one entry per merged pull request, is 92 for September and 102 for October, close to the merged pull request counts.

## 13. Gaps

**Could not establish**

1. **Adoption.** How many people use AIDev02, or when people stopped using AIDev01. The repository holds no count. The AIDev01 retirement is "gated entirely on the active-workspace count reaching zero", and that count is an operator log kept outside git. "BROADLY ADOPTED" is therefore not shown for anything in this file.
2. **Time saved.** No measure exists of hours saved per person by any change in section 9.
3. **Promotion receipts for March to August 2026.** GitHub no longer serves those run logs (HTTP 410). I can show the release job succeeded on 28 runs; I cannot show the line it printed or which template version became active.
4. **One release run whose log could not be read** (run 37947677610, 2026-10-09). Its outcome is unknown: 149 of the 150 runs on the new path were read. The last promotion of the period is 2026-12-08T19:28Z (run [48142393099](https://github.com/IronbellyOrg/Coder/actions/runs/48142393099)).
5. **Whether a real person's workspace benefited from each fix.** Nearly all evidence is from CI workspaces or the authors' own workspaces. PR 381 and PR 442 describe live workspaces; nothing counts how many.
6. **The cause of issue 450** (about 30% failed CI workspace starts in early November). Not known in the period. The issue was open at the period end.
7. **Whether the issue watcher and Coordinator sessions work on a released workspace.** Both pull requests say the live check was not done.
8. **The first two hours after the promotion cutover.** Whether a proof failed first and was fixed is not known.
9. **Long workflow files.** `coder-ci-validate.yml`, `coder-ci-aidev02-contract.yml`, `coder-ci-orca-proof.yml` and `coder-ci-orca-boot.yml` were read through the route inventory and their pull requests, not line by line (only grep searches for retry counts). The operator runbook (3,980 lines) was searched and one of its sections read (the one on distribution and restarts); the template README (665 lines) was searched only. Neither was read through.
10. **What a person actually did by hand on top of AIDev01 in January.** Section 2 is read from the template files. No January document describes a real day.
11. **The IronOrca repository** (the team's fork of Orca, where most Orca behaviour is built). Out of this lane's scope; only its pins in Coder were traced.
12. **`orca-build/`** (six files: build script, publish script, repin script, monitor, port protocol, provenance). Listed but not read.
13. **The re-created commits of late May 2026.** Three merges published in May have different commit ids in today's history. The published merge of PR 31 is `6eeb364cd`; today's `main` holds the same merge, at the same minute, as `deb6f25b` (same tree, `2a8a273b`). PR 43 is `e35e15145` published and `6a89a703` in history; PR 53 is `f83bdc7da` and `aef172c9`. I compared trees for the first pair only. Why they were re-created was not traced. It affects no claim here, because every commit cited from May 26 onward is in today's history, but it explains why GitHub "shares no ancestor" between some May commits and `main`.

**A note on method for anyone who reruns this.** Reading run logs costs GitHub API budget. I reached the hourly limit for the logged-in user once (at about 19:47Z on 2026-12-08), which also affects other work sharing that login. A script that treats an empty download as "no receipt" will silently produce wrong counts; mine did, and I discarded those results.

## Lane 4 should know

Facts that matter for how Coder and IronClaude enabled each other.

1. **IronClaude was the first tool built into the AIDev02 image** (PR 27 and PR 31, 2026-05-25 and 26), before the workspace could even set up a home folder. The image build fails if the pinned commit is not exactly 40 hex characters or the install does not produce a working `superclaude`.
2. **IronClaude is consumed from branch head, not from a release.** The Dockerfile comment: "IRONCLAUDE_GIT_SHA is the sole pin authority". PR 86 (2026-06-16) is titled "close IronClaude-release follow-up under Option C (pin-by-SHA)": waiting for an IronClaude release was dropped in favour of pinning a commit. So every merge to IronClaude's `master` is a candidate for every workspace, one pull request merge away.
3. **59 automated bump pull requests merged** (first on 2026-06-18, latest PR 600 on 2026-12-08), plus 11 by hand. The pin line changed 70 times on `main`.
4. **IronClaude is also a catalogue item installed at boot** (`catalogue/ironclaude/install.sh`), because the image copy cannot write into a person's home folder. The install runs `superclaude install` once per image commit and repairs itself if hooks go missing (PR 207).
5. **The delivery pipeline had the same disease in both repositories.** The Coder root cause record of 2026-07-06 is titled "Why the IronClaude pipeline let the dropped-startup-wiring defect escape before v1.0 GA": the work was planned and built with IronClaude skills, and the defect was that a deviation check flagged the missing wiring and the sign-off dropped the finding. The record says the acceptance "measured counters, not as-built behaviour".
6. **ccsession is IronClaude's tool, and Coder wired every launch path through it** in stages: activated 2026-09-25 (PR 222), Orca launches 2026-10-27 (PR 400), per-user and per-role tiers (PR 401, 410, 448, 474), every `claude` call 2026-11-05 (PR 458). The Coder changelog notes the 30 second and Ctrl+C behaviour "needs an IronClaude pin that includes IronClaude PR 386".
7. **Three IronClaude-side changes were driven by Coder workspace needs**, visible as issue references in Coder: issue 191 (ccsession setup plan, PR 201 then PR 222), issue 323 (codebase-memory and Serena to codegraph, PRs 420, 422, 436), issue 346 (a gateway route exported in every workspace, PR 496).
8. **Code search changed tools three times in four months**: Serena (2026-07-04), codebase-memory-mcp (2026-10-27), codegraph (2026-10-30). Coder now bakes codegraph 1.6.2 and keeps IronClaude's codegraph block in the seed `CLAUDE.md` in sync with each pin bump.
9. **The release proof is one real `claude -p` call that must run IronClaude's `/sc:help`** inside an Orca-profile workspace (PR 248, 2026-09-28). So an IronClaude version that breaks `/sc:help` blocks every AIDev02 release from `main`. The proof uses "the live Orca serve process's environment" because "Orca's serve endpoint has no documented session API".
10. **Agents now run the workspace's own maintenance**: the issue watcher runs IronClaude's `superclaude issue-watch run-all` from cron every minute (PR 523, 526), the Coordinator session is launched with IronClaude's worker contract in its prompt (PR 525), and the Run ledger is `superclaude sweep ledger` every 30 minutes (PR 549, linked to IronClaude issue 895). None of these had a live check on a released workspace at merge.
11. **Claude Code's version is pinned in the image** (2.1.335 at the period end) and bumped by hand or by the upstream monitor (PR 299 on 2026-10-05 went from 2.1.133 to 2.1.289 "for ccsession per-tier context windows"; PR 573 on 2026-12-06 to 2.1.335).
12. **The default workspace runtime (Sysbox since 2026-10-08) is not the one the release proof covers** (Docker sidecar). Lane 4 should not read "proven" as "proven on the default".
13. **A model default was a release blocker once.** PR 248 expected its proof to fail "until Story 6.1" supplied `ANTHROPIC_MODEL` in Orca sessions. Model routing for agents is set centrally in `aienv.d/` and pushed to running workspaces (PR 282); lane 4 should read that file's history for model changes.
14. **Dates lane 4 can rely on**: IronClaude in the image 2026-05-26; first auto bump 2026-06-18; bump proof required 2026-06-28; ccsession active 2026-09-25; every `claude` call through ccsession 2026-11-05; codegraph in the image 2026-10-30; issue watcher cron 2026-11-23; Run ledger 2026-11-27.

Codegraph: index_state=fresh, checked_at=2026-12-08T19:51:00Z; degraded: none. One lookup (`codegraph_files`, grouped, depth 2, projectPath `/home/coder/workspaces/Coder`) was used for layout only. The index covers the checked-out branch, where 249 of 363 files are planning YAML and markdown is not indexed, so it could not answer any history question; every citation in this file comes from git history at `origin/main` and from GitHub.

## Command appendix (every count in this file is reproducible)

All commands are read-only. Run them against the local clone `/home/coder/workspaces/Coder` (working tree on an old branch, so content is read through `origin/main`).

| What | Command |
|---|---|
| Monthly commits | `TZ=UTC git -C /home/coder/workspaces/Coder log origin/main --since=2026-09-01T00:00:00Z --until=2026-10-01T00:00:00Z --format='%H' \| wc -l` |
| Monthly commits by own month | `TZ=UTC git -C /home/coder/workspaces/Coder log origin/main --since=2026-01-01 --format='%cd' --date=format-local:%Y-%m \| sort \| uniq -c` |
| Merged pull requests | `gh pr list --repo IronbellyOrg/Coder --state merged --search "merged:2026-01-01..2026-12-09" --limit 1000 --json number,title,mergedAt,author,headRefName` |
| Tags | `git -C /home/coder/workspaces/Coder tag --list --sort=creatordate --format='%(refname:short) \| %(creatordate:iso-strict) \| %(subject)'` |
| Tag content check | `git -C /home/coder/workspaces/Coder ls-tree -r --name-only aidev02-v1.0 -- templates/VSCode-AIDev02/scripts` and `git ... merge-base --is-ancestor 16d3aa28 aidev02-v2-m2` |
| First commit of a tool in the image | `git -C /home/coder/workspaces/Coder log origin/main --reverse -S'<text>' --date=format-local:%Y-%m-%d --format='%cd %h %s' -- templates/VSCode-AIDev02/Dockerfile.coder templates/VSCode-AIDev02/image/Dockerfile.coder` |
| Release runs on main | `gh api "repos/IronbellyOrg/Coder/actions/workflows/coder-template-main.yml/runs?branch=main&event=push&per_page=100&page=N"` |
| Job conclusions of one run | `gh run view <id> --repo IronbellyOrg/Coder --json jobs --jq '.jobs[] \| "\(.name)=\(.conclusion)"'` |
| Promotion receipt of one run | `gh run view <id> --repo IronbellyOrg/Coder --log \| grep 'Successfully promoted version'` |
