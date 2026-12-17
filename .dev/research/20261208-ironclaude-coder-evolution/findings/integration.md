# Integration and operating history: how IronClaude, Coder and IronOrca enabled each other in 2026

- **Lane:** 4 of 5 (integration and operating history)
- **Period covered:** 2026-01-01 to 2026-12-08
- **Date written:** 2026-12-08
- **Method:** read-only history analysis (`/sc:analyze --focus architecture --depth deep --format report`). No source file was edited, nothing was committed, staged or pushed, and no `gh` call wrote anything.
- **Codegraph:** index_state=fresh, checked_at=2026-12-08T19:11:35Z; degraded: none (readiness values supplied by the lead for this run). No codegraph lookup was needed: this lane is a history analysis and every fact below comes from `git` history, files on disk and the GitHub API.

## What this file establishes

The year has two very different halves, and the link between the two repositories is what separates them.

- **January to May:** IronClaude was a package and Coder was a separate template. Nothing carried a change from one to the other by machine.
- **May 26 to June 18:** Coder baked IronClaude into its workspace image at a fixed commit, and a daily check opened a pull request when that commit moved. The check ran but stayed silent for three weeks (it failed quietly), so a person moved the pin by hand on June 16.
- **June 18 onward:** the automatic bumps work. 59 merged bump pull requests between June 18 and December 8, 5 in June rising to 23 in November. The pin follows IronClaude's `master` tip, not its version tags, so the three big releases (5.0.0, 6.0.0, 6.1.0) reached the workspace image by the same daily route as any other commit.
- **September to December:** the direction reversed as well. The workspace began to tell IronClaude how to behave: the unattended "worker contract" (November 4 to 7), the read-only sweep (November 14), the coordinator handoff (November 17), the `sc-coordinator-protocol` skill (December 3).
- **On the November claim:** the repositories support it and date it to one week. Coder issue 516 records "one hand-opened Orca session" as the only coordinator on November 18; Coder pull request 525 made the workspace create one coordinator per project on November 23; Coder issue 552 records five projects with a running coordinator on November 27. Around that week IronClaude gained the pieces a coordinator needs: the unattended "worker contract" (November 4 to 7), nested workers (November 8), the read-only sweep (November 14) and the coordinator handoff rules (November 17); the `sc-coordinator-protocol` skill came on December 3. The record does not make November a first implementation date for coordination itself: Orca's orchestration was written on April 28 by upstream contributors (inherited history in a fork created October 27), was in the workspace image from September 18 and on by default from October 9. The "people joined in November" part is supported: the names Gundy, Philippe and William first appear in IronClaude documents on November 4 and 5, and two new pull request logins first appear on November 23 and 24.

Everything below is marked with where it comes from. "UNVERIFIED" means no source showed it.

## Sources used

| Source | What it was used for | How it was read |
|---|---|---|
| IronClaude clone, `/home/coder/workspaces/IronClaude` | Release tags, installer history, coordinator rules, cross-references to Coder | `git log` on `origin/master` (`51f0c9a13`) and `origin/integration` (`6051162e4`), both current on 2026-12-08 |
| Coder clone, `/home/coder/workspaces/Coder` | Pin history, workflows, catalogue installer, Orca in the image | `git log` and `git show origin/main:<path>` (`e875a05e`) |
| IronOrca clone, `/home/coder/workspaces/IronOrca` | First orchestration commits and the first tag that carries them | `git log` and `git tag --contains` on `origin/main` (`6e49dcea64`) |
| Coordinator worktree, `/home/coder/workspaces/worktrees/IronClaude/Coordinator` | Decision records under `.dev/issues/` (182 entries) | File dates and the dates written inside the files; read only |
| Run-evidence archive, `/home/coder/workspaces/run-evidence` | Archive index and its own commit history | Local clone only: `README.md`, `find` and `git log`; no tarball was opened and this repository was not called through GitHub |
| GitHub API through `gh` | Pull request authors, dates, bodies, workflow runs | Every call named `IronbellyOrg/IronClaude`, `IronbellyOrg/Coder` or `IronbellyOrg/IronOrca`; read calls only |

Two limits on the sources apply throughout. The local IronClaude clone holds every commit that a merged Coder bump carries (59 of 59 resolved). The requester's statement about November is used as operating history (what people did) and is never mixed into the repository evidence.

## 1. Cross-repository workflows

### 1.1 IronClaude versions reaching workspaces (Coder's automatic version bumps)

**The link.** Coder's workspace image installs IronClaude from one fixed commit (`ARG IRONCLAUDE_GIT_SHA` in the image build file). A scheduled GitHub workflow, `ironclaude-upstream-monitor.yml`, reads IronClaude's `master` tip once a day, compares it with the pinned commit, and when they differ opens a pull request on a branch named `auto/ironclaude-bump-<short commit>`. Merging that pull request changes what every new or rebuilt workspace gets.

**Before (January to May 25): no link.** Coder's first catalogue entry for IronClaude (pull request [27](https://github.com/IronbellyOrg/Coder/pull/27), merged 2026-05-25) was verify-only: its description says the installer did nothing because the image did not yet contain the tool.

**The link is built (May 26 to June 18).**

| Date | What happened | Source |
|---|---|---|
| 2026-05-25 | Workflow file first committed ("validate IronClaude image bake on PRs") | `git log` on `.github/workflows/ironclaude-upstream-monitor.yml` |
| 2026-05-26 | Pull request [31](https://github.com/IronbellyOrg/Coder/pull/31) merged: bakes IronClaude into the AIDev02 image at a pinned commit and adds the daily monitor | GitHub |
| 2026-05-27 | First recorded run of the monitor | `gh run list` (237 runs in total by 2026-12-08) |
| 2026-05-31 | Pull request [72](https://github.com/IronbellyOrg/Coder/pull/72) records that IronClaude had no v4.0 release, so the version-based handoff could not proceed | GitHub |
| 2026-06-16 | Pull request [86](https://github.com/IronbellyOrg/Coder/pull/86) closes the "wait for a release" task under "pin by commit": IronClaude is consumed at a commit, permanently | GitHub |
| 2026-06-16 | Pull request [83](https://github.com/IronbellyOrg/Coder/pull/83) moves the pin by hand, 93 commits forward. Its body says the monitor had been "silently neutral-exiting every daily run" since late May: the cross-repository fetch failed on the self-hosted runner, the step reported success, and the comparison never ran | GitHub |
| 2026-06-18 | First automatic bump merged, pull request [91](https://github.com/IronbellyOrg/Coder/pull/91) | GitHub |
| 2026-06-26 | Rollback to the last proven commit after an intermittent crash in the installer (pull request history: pin rolled back to `0f9c8d3`) | `git log` on the Dockerfile |

**After (June 18 to December 8).** The monitor ran on schedule every month (about 30 scheduled runs a month, all reporting success from July on). Merged automatic bumps per month: 5 in June, 5 in July, 2 in August, 10 in September, 13 in October, 23 in November, 1 in December (to December 8). Source: `gh pr list --repo IronbellyOrg/Coder --state all` filtered on the `auto/ironclaude-bump-` branch name, 93 pull requests in total, 59 merged.

Three things about how it runs matter for the history:

1. **The monitor tracks the branch, not the release.** It reads `master`'s tip, so a version tag is not the trigger. The three 2026 releases reached the pin the same way as any other day's commits.
2. **A proof step was added after the crash.** Since 2026-06-26 the monitor tries the install on the candidate commit before it opens the pull request. A failed proof opens a draft pull request that cannot be merged (two such drafts were opened on 2026-06-26 and closed unmerged). Source: the workflow file on `origin/main`.
3. **Merging stayed a person's action throughout.** Of eight sampled merged bump pull requests, seven were merged by the `ironbelly` account and one (December 8) by `clayphi`; none used auto-merge. The workflow's comments say bot pull requests get "action_required-gated CI", which means their checks wait for a person. One bump pull request was open on December 8 ([601](https://github.com/IronbellyOrg/Coder/pull/601), created that day).

**Lag between an IronClaude commit and the bump that carries it.** For the 59 merged bumps, the lag is measured from the commit date of the carried commit in IronClaude to the date the bump merged in Coder. All 59 were computed. Scope: these 59 pull requests only.

| Lag (days) | Bumps |
|---|---|
| 0 | 23 |
| 1 | 24 |
| 2 | 6 |
| 3 to 4 | 4 |
| 9 to 12 | 2 |

So 47 of 59 (80 percent) merged within a day of the IronClaude commit and 53 of 59 within two days. The two long ones are pull requests [136](https://github.com/IronbellyOrg/Coder/pull/136) and [137](https://github.com/IronbellyOrg/Coder/pull/137): created on 2026-07-22 and 2026-07-26, merged on 2026-08-03. Day-level dates hide hours, so a "0" means same calendar day.

**Gaps matter more than lag.** No bump merged between 2026-08-03 and 2026-09-13 (41 days) and only two between 2026-07-10 and 2026-08-03 (24 days). IronClaude itself merged no pull requests in August (see section 4), so this is a quiet period in both repositories, not only a stalled monitor.

**Release to bump, for the three releases** (scope: one measurement each; the end point is the merge of the first bump pull request whose commit date is on or after the release's tag commit):

| Release | Published | First merged Coder bump | Days from tag commit to bump merge |
|---|---|---|---|
| [v5.0.0](https://github.com/IronbellyOrg/IronClaude/releases/tag/v5.0.0) | 2026-11-02 (23:00 UTC) | [438](https://github.com/IronbellyOrg/Coder/pull/438), commit dated 2026-11-03, merged 2026-11-03 | 0 |
| [v6.0.0](https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.0.0) | 2026-11-18 | [512](https://github.com/IronbellyOrg/Coder/pull/512), commit dated 2026-11-17, merged 2026-11-18 | 1 |
| [v6.1.0](https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.1.0) | 2026-11-19 (01:57 UTC) | [517](https://github.com/IronbellyOrg/Coder/pull/517), commit dated 2026-11-18, merged 2026-11-19 | 1 |

For 6.0.0 and 6.1.0 the "first bump on or after" test is loose: both tags point at commits already on the branch, and bump 517 carries commit `64dfc0e`, which is the 6.1.0 tag commit itself. The defensible statement is that a bump carrying each release's code merged within one day of the release.

**What this does not show.** A merged bump changes the image that new workspaces are built from. When an existing workspace rebuilt, and so when a person actually had the new version, is not recorded in either repository: UNVERIFIED. The "promoted" step below (the image build and template release that follows a merge to `main`) was not measured per bump.

**A second monitor arrived in December, in shadow mode only.** Coder added "one central upstream monitor for every pinned outside component" on 2026-11-05 (commit `8ec42cb5`, for issue 419). That bot account (`app/ironbelly-upstream-monitor`) opened its first 20 pull requests between 2026-12-01 and 2026-12-08, none for IronClaude. Pull request [593](https://github.com/IronbellyOrg/Coder/pull/593), merged 2026-12-08, adds the IronClaude commit pin to the central monitor in "shadow mode (listed, approval required, no automatic update PR)". Its own description says "the old ... IronClaude watchers remain unchanged". So on December 8 the daily monitor from June is still the only route by which an IronClaude change reaches the workspace image.

### 1.2 IronClaude's install step changing what a workspace needs

**The link.** IronClaude's `superclaude install` copies its commands, skills, agents, hooks, templates and settings into a person's `~/.claude`. Coder's catalogue has an `ironclaude` entry whose `install.sh` runs that command once per image build, at workspace start, and then checks the result.

**Before (May 26 to September 23): the tool was in the image but not set up in sessions.** The image baked the `superclaude` program from 2026-05-26 (pull request [31](https://github.com/IronbellyOrg/Coder/pull/31)). The catalogue installer that should run it was verify-only: the Dockerfile comment at the `aidev02-v1.0` tag (June 22) says "`catalogue/ironclaude/install.sh` is verify-only". Pull request [207](https://github.com/IronbellyOrg/Coder/pull/207) states it plainly for all three extra tools: "Before this PR, the three extra slugs were installed in every profile but never configured." So for four months an IronClaude bump changed a program on disk that sessions did not use through this route. Whether people ran `superclaude install` by hand in that period: UNVERIFIED.

**After (September 24 onward).** Pull request 207 (merged 2026-09-25) made the installer run `superclaude install` "once per image SHA". From then on each merged bump reaches sessions after a rebuild.

**What IronClaude's installer learned to need from the workspace.** Each row is a change in IronClaude that Coder had to answer for.

| Date | IronClaude change | What Coder had to do | Source |
|---|---|---|---|
| 2026-09-24 | ccsession (the tool that names and resumes sessions) became a native install component (`install_ccsession.py`, first commit 2026-09-24) | Nothing yet: sessions were not running the installer | IronClaude `git log` |
| 2026-09-25 | A fix so ccsession uses "Coder workspace gateway secrets" (commit `41355c989`) | IronClaude reading from Coder: the session tool takes its settings from the workspace | IronClaude `git log` |
| 2026-10-30 | codegraph installer added, replacing codebase-memory and Serena (`install_codegraph.py`, for issue 323) | A numbered migration on the Coder side: bake codegraph ([420](https://github.com/IronbellyOrg/Coder/pull/420), Oct 30), retire Serena ([422](https://github.com/IronbellyOrg/Coder/pull/422), Oct 30), move the pin ([423](https://github.com/IronbellyOrg/Coder/pull/423), Oct 30), remove codebase-memory and sync the guidance block ([436](https://github.com/IronbellyOrg/Coder/pull/436), Nov 3). The pull requests name steps 1, 2, 4 and 5; no commit on `main` names step 3 | GitHub |
| 2026-11-03 | IronClaude's guidance file gained a marked codegraph block | Coder's monitor now copies that block into the workspace's seed `CLAUDE.md` in the same commit as the pin, guarded by contract test 75 | Coder commits `5c76dd6d`, `a9296476` |
| 2026-11-06 | Install could leave stale files (a non-forced install keeps old files) | [472](https://github.com/IronbellyOrg/Coder/pull/472): force the install unless the exact same commit was already installed | GitHub |
| 2026-11-27 | The run ledger hook (records each command a session runs) is copied by the installer but deliberately not registered | Coder's installer registers it in `settings.json` itself, for issue 545 | `install.sh` on `origin/main` |

**What the installer has to undo.** The current `install.sh` on `origin/main` shows how entangled the two are. It saves `CLAUDE.md` before the install and puts it back "byte-for-byte", restores `settings.json` when the install replaces a symlink with a regular file, and fails if the install "dropped pre-existing hook entries". One comment notes there is no lock against "the parallel Orca settings.json writer" and that "a lost update self-heals next boot".

**How often the workspace side changed.** Coder's `install.sh` for IronClaude was changed 10 times between 2026-07-08 and 2026-11-27: 2 in July, 3 in September, 1 in October, 4 in November. Source: `git log` on the file across its two locations.

**Direction.** Before September the flow was one way (IronClaude into the image). From late September each side changes the other: IronClaude reads workspace secrets, and Coder works around what the installer overwrites.

**What the link made possible.** Once a new workspace had IronClaude set up with no action by the person, work could be handed to people in a document. The work document committed on 2026-11-04 for the 5.0.0 validation says so directly: "A new workspace installs IronClaude automatically, pinned to a version that includes 5.0.0, so there is nothing to install or check out". Source: `docs/testing/v5.0.0/impact-validation/leandro.md` on `origin/integration`, pull request [377](https://github.com/IronbellyOrg/IronClaude/pull/377). That document relies on section 1.1 (the pin is current) and on this section (the installer runs at start).

### 1.3 IronClaude rules that name Orca worktrees and the Coder workspace

**The link.** IronClaude's rulebook tells sessions how to make a worktree (a separate copy of the repository where an agent works) and how a coordinator should start workers. Those rules assume the Coder workspace: an Orca program in the image, a session tool wired to Orca, and a persistent home folder.

**Before (to September 15): no Orca in the workspace, no Orca rule in IronClaude.** IronClaude's first Orca-related piece was the ccsession session manager skill (2026-06-03, pull request 123). Its core guidance files did not mention Orca worktrees.

**Orca arrives in the workspace image (September 16 to October 9).**

| Date | What happened | Source |
|---|---|---|
| 2026-09-16 | First commit of "pinned derivative and private opt-in runtime": Orca is built as a private variant for the workspace | Coder `git log`, `templates/VSCode-AIDev02/orca` |
| 2026-09-18 | Pull request [168](https://github.com/IronbellyOrg/Coder/pull/168) merged: Orca installed in the image "at its exact digest", opt-in only ("Default profiles unchanged; app remains owner-only") | GitHub |
| 2026-09-25 | Pull request 207: Orca profile lists IronClaude as one of its bundled tools | GitHub |
| 2026-09-27 | First run of the CI check that boots an Orca-profile workspace | `gh run list` |
| 2026-10-08 | [Issue 308](https://github.com/IronbellyOrg/Coder/issues/308) opened: on a fresh Orca workspace "Every developer has to click through this setup by hand before agents can hand off work" | GitHub |
| 2026-10-09 | Pull requests [321](https://github.com/IronbellyOrg/Coder/pull/321) and [322](https://github.com/IronbellyOrg/Coder/pull/322) merged: pre-install Orca's CLI and orchestration skills, and reduce the tooling profiles to "Default (Orca)" and "Minimal" | GitHub |

So the workspace could coordinate agents out of the box from 2026-10-09. The installer comment still on `origin/main` says why: "install Orca's CLI skill and orchestration skill so Settings -> Orchestration shows them installed with no click".

**IronClaude's rules catch up (November 4 to December 3).** All dates are first commits on IronClaude's `master`.

| Date | Rule or tooling | Source |
|---|---|---|
| 2026-10-14 | ccsession first named in the routing guide | `git log -S'ccsession'` on `src/superclaude/core` |
| 2026-11-04 | The word "coordinator" first appears in core guidance; the worker contract file is created; P0 live checks pass (pull request [368](https://github.com/IronbellyOrg/IronClaude/pull/368)) | `git log`, GitHub |
| 2026-11-06 | Worktree guidance first added to `CLAUDE.md`; unattended worker contract on 16 commands (pull request [411](https://github.com/IronbellyOrg/IronClaude/pull/411)) | `git log`, GitHub |
| 2026-11-08 | "Never create a worktree for your own use" and "every worktree gets an agent" added (pull request [449](https://github.com/IronbellyOrg/IronClaude/pull/449)) | `git log -S` |
| 2026-11-12 | Supervised orchestration technical reference added (pull request 532) | `git log` |
| 2026-11-17 | Coordinator handoff rules: a worker may message only its own coordinator (pull request [591](https://github.com/IronbellyOrg/IronClaude/pull/591)) | GitHub |
| 2026-11-23 | "A coordinator need not be person-opened" and "one coordinator per project, not per host" (pull requests 736, 735, 754) | GitHub |
| 2026-12-03 | `sc-coordinator-protocol` skill skeleton and `/sc:coordinator` command (pull requests [1124](https://github.com/IronbellyOrg/IronClaude/pull/1124), [1123](https://github.com/IronbellyOrg/IronClaude/pull/1123)) | GitHub, `git log` |

**What changed in practice.** In September a person who wanted coordinated agents had to set up Orca by hand in each workspace and IronClaude had no rule about it. By December 3 the workspace came with Orca's coordination skills installed, a fresh workspace defaulted to the Orca profile, and IronClaude's rulebook told sessions to create worktrees only through Orca, always with an agent in them, and to route work through one coordinator per project.

**The rule that shows the coupling most clearly.** IronClaude's routing guide (`src/superclaude/core/HOW-WE-WORK.md` on `master`) says "Orca creates every worktree, with an agent, at its default location (never raw `git worktree add`)", and the worker contract repeats it. A rule in one repository now governs how work happens in every repository that uses the workspace.

### 1.4 Work that started in one repository and ended in the other

**The link.** A problem found in one repository is fixed by a change in the other. The record shows how the handoff itself changed: from a written prompt that needed a person to carry it, to a numbered reference that two agents can follow.

**Before: handoffs carried by people (May to September).**

| Date | Direction | What happened | Source |
|---|---|---|---|
| 2026-05-25 | Coder to IronClaude | Coder's agent writes a "Handoff Prompt" for "the IronClaude project agent", asking it to cut a v4.0 release. The file names its author and audience as two different agents in two repositories, with no way to send it | Coder `.dev/tasks/done/handoff-prompt-for-ironclaude-agent.md` |
| 2026-05-31 | Coder to IronClaude | The prompt is refreshed; it reports "a single tag now exists" and "drift not yet reconciled". Pull request [72](https://github.com/IronbellyOrg/Coder/pull/72) records the task as blocked on the other repository | GitHub |
| 2026-06-16 | Coder to IronClaude | The task is closed without the release: Coder decides to pin by commit instead (pull request [86](https://github.com/IronbellyOrg/Coder/pull/86)). The question was answered by changing the workflow, not by the other side acting | GitHub |
| 2026-06 to 2026-12 | Coder to IronClaude | 33 automatic bump pull requests were never merged: 10 created June to September, 23 created October to December. On December 8, 32 are closed unmerged and 1 is open ([601](https://github.com/IronbellyOrg/Coder/pull/601)). Two of the June ones were drafts marked `needs-build-proof` (105 and 106). Each daily check opens a new pull request for the newest commit, so an older one is left behind whenever a newer commit arrives before a person merges: that is the likely reason most were closed, but I did not read each one's close reason, so the reason per pull request is UNVERIFIED | GitHub pull request list |

**After: handoffs by reference (October to December).** From October the two repositories cite each other by number in commit subjects, which a reader (or an agent) can follow in one step.

| Date | Direction | What happened | Source |
|---|---|---|---|
| 2026-10-30 to 11-03 | IronClaude to Coder | IronClaude issue 323 (replace codebase-memory with codegraph) is carried out on the Coder side in numbered steps. Four Coder pull requests name their step number: step 1, bake codegraph ([420](https://github.com/IronbellyOrg/Coder/pull/420), Oct 30); step 2, retire Serena ([422](https://github.com/IronbellyOrg/Coder/pull/422), Oct 30); step 4, move the pin ([423](https://github.com/IronbellyOrg/Coder/pull/423), Oct 30); step 5, remove codebase-memory ([436](https://github.com/IronbellyOrg/Coder/pull/436), Nov 3). No commit on Coder `main` names a step 3 | Coder `git log --grep='#323'`, GitHub |
| 2026-11-02 to 11-03 | Coder to IronClaude | Coder issue 433 (sessions did not resume after a restart) is fixed in IronClaude, pull request [355](https://github.com/IronbellyOrg/IronClaude/pull/355) | GitHub |
| 2026-11-04 | Coder to IronClaude | Coder release `20261104-1` moves some roles to a different model tier; IronClaude pull request [374](https://github.com/IronbellyOrg/IronClaude/pull/374) updates its tier table the same day | GitHub |
| 2026-11-10 to 11-11 | IronClaude to Coder | IronClaude issue 346 (document review loops) leads to two Coder commits that export the route for one of the reviewers (commits `f8c346c3`, `a7a918e8`) | Coder `git log` |
| 2026-11-12 | Both | The same change (a new Tier 4 model) is filed in both repositories on the same day: IronClaude issue 523 and Coder issue 503 | GitHub |

**What changed in the handoff.** In May a cross-repository request sat in a file for six days and then lapsed. From November the same kind of request is an issue number that both sides cite. In the two clearest cases (Coder issues 433 and 445) the IronClaude fix was merged within one day of the Coder issue being opened. That is two cases and shows the handoff can be fast, not a rate.

**A limit.** These are the examples the commit subjects make visible. Work that crossed repositories without citing a number would not appear here: UNVERIFIED beyond this list.

### 1.5 Run evidence: retired workspaces archived by IronClaude's cleanup script

**The link.** When an agent's worktree (the separate copy of the repository it worked in) is finished and removed, its uncommitted working files would vanish with it. Since November 20 those files are saved first into a separate private repository named `IronbellyOrg/run-evidence` (its name as the script's default on `master` gives it), and the script that does the saving lives in IronClaude.

**What it is.** The archive's own README calls it a "private archive of run evidence from retired agent workspaces: the reports, logs and PR monitor output that agents write under `.dev/` and that are deliberately not committed to the source repos". Each folder is named `<source repo>/<GitHub login>/<merge date>_pr<number>_<branch>` and holds a manifest, the untracked files, a compressed copy of ignored `.dev/` files, a patch of any uncommitted edits, and a bundle of any commits beyond the pull request. Source: `/home/coder/workspaces/run-evidence/README.md`.

**Before (to November 19): no archive.** A removed worktree took its working files with it. The README records that the old tool "only prints a notice and exits with an error".

**How it started and moved (three steps).**

| Date | Step | Source |
|---|---|---|
| 2026-11-20 | The archive repository's first commits: a convention README, a shell tool, and the first 16 archives, all authored under the `coder` commit name | `git log` in `/home/coder/workspaces/run-evidence` |
| 2026-11-20 to 11-22 | IronClaude pull request [711](https://github.com/IronbellyOrg/IronClaude/pull/711) (issue [687](https://github.com/IronbellyOrg/IronClaude/issues/687), "daily cleanup of merged worktrees") adds `scripts/worktree_cleanup.py` and the `/sc:worktrees` command. Its description: "`archive` is the one verb that writes without it: it saves the untracked and ignored `.dev/` files to `IronbellyOrg/run-evidence`, checks the copy against GitHub and removes nothing" | GitHub |
| 2026-12-03 | Pull request [1164](https://github.com/IronbellyOrg/IronClaude/pull/1164) (issue [881](https://github.com/IronbellyOrg/IronClaude/issues/881)) extends the save to finished worktrees with no merged pull request | GitHub |
| 2026-12-08 | The archive repository's own pull request 1 retires the shell tool: "the worktree save now lives in IronClaude". Read from the local clone's `git log`; that repository was not called through GitHub | `git log` in the archive |

**What it holds on December 8.** 129 commits, 122 archive folders: 103 from IronClaude (76 under the `clayphi` login, 27 under `ironbelly`), 17 from Coder (all `clayphi`), 1 from IronFlow (`swill-ib`), 1 from IronOrca (`clayphi`). The merged pull requests in the folder names run from 2026-10-22 to 2026-12-08. Archive commits landed on 7 days: November 20 (16), November 24 (38), November 26 (16), December 3 (30), December 4 (9), December 5 (2), December 8 (12). Source: `find` and `git log` in the archive; no tarball was opened.

**Why it is a cross-repository workflow.** The script that writes is in IronClaude, the material comes from IronClaude, Coder, IronFlow and IronOrca worktrees, and the destination is a different repository again. One commit author name (`coder`) made 128 of the 129 commits, which is consistent with agents running the script rather than people saving files by hand.

**What this does not show.** The archive proves a worktree was saved; it does not prove anyone has read the saved material. Use of the archive for later mining: UNVERIFIED.

## 2. Before and after key milestones

Each row is one milestone with the state of the cross-repository workflows just before and just after it. Dates were checked against the source named in the row.

| Milestone | Date | Workflow affected | Before | After |
|---|---|---|---|---|
| AIDev02 template first commit (Coder) | 2026-05-20 (`git log` on `templates/VSCode-AIDev02`) | Where IronClaude runs | IronClaude is installed by each person; no template links to it | A new template exists that will bake IronClaude in six days later |
| IronClaude baked into the image at a fixed commit (Coder pull requests 27 and 31) | 2026-05-25 and 2026-05-26 | Version delivery | No machine link between the repositories | The image carries one IronClaude commit; a daily check watches for changes |
| Tag `aidev02-v1.0` (Coder) | 2026-06-22 | Version delivery | Monitor silent since late May; pin 93 commits behind until the manual fix on June 16 | First tagged AIDev02 image carries IronClaude commit `b97b633` (June 18); automatic bumps merged from June 18 |
| First automatic bumps and the installer crash | 2026-06-18 to 2026-06-28 | Version delivery | Bumps opened with no proof the new commit installs | Rollback on June 26; install proof added; install method changed from pipx to uv on June 28 (commit `7ce6fba3`) |
| IronClaude installer sets up sessions in the workspace (Coder pull request 207) | merged 2026-09-25 | Install step | Tool on disk since May, never set up in a session by the template | `superclaude install` runs once per image commit at workspace start |
| Orca installed in the workspace image (Coder pull request 168) | 2026-09-18 | Coordination | No Orca in the workspace | Orca present, opt-in, owner-only |
| Orca becomes the default profile and its coordination skills pre-installed (Coder pull requests 321, 322) | 2026-10-09 | Coordination | "Every developer has to click through this setup by hand" (issue 308, October 8) | A fresh workspace can coordinate agents with no click |
| IronClaude's installer moves to codegraph (issue 323) | 2026-10-30 to 2026-11-03 | Install step, version delivery | Code search through codebase-memory and Serena | A numbered Coder migration; four pull requests on `main` name steps 1, 2, 4 and 5 and cite the IronClaude issue |
| Tag `aidev02-v2-m2` (Coder) | 2026-07-09 | Version delivery | Image carries IronClaude `b97b633` | Carries `156f282`; same daily bump route |
| IronClaude [v5.0.0](https://github.com/IronbellyOrg/IronClaude/releases/tag/v5.0.0) | 2026-11-02 | Version delivery | Pin on the previous commit | Bump 438 merged the next day; no special route for a release |
| Worker contract for unattended agents (IronClaude pull requests 368, 411, 422) | 2026-11-04 to 2026-11-07 | Coordination | Commands written for a person at the keyboard; no rule for agents run by another agent | 16, then 15 more commands run unattended with a written result; tested live in Orca workers on November 4 |
| Orca agents survive a workspace restart (Coder issue 437, fixed by pull request [442](https://github.com/IronbellyOrg/Coder/pull/442)) | 2026-11-03 | Coordination | After every restart Orca paused agent restores until someone ran a resume command by hand; issue records pauses since October 31 | Workspace stops Orca cleanly, so restores are not paused |
| IronClaude [v6.0.0](https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.0.0) | 2026-11-18 | Version delivery, coordination | First release to contain the worker contract, the worktree rules and the sweep | Those rules reach workspaces through bump 512 (merged November 18) |
| IronClaude [v6.1.0](https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.1.0) | 2026-11-19 | Version delivery | Pin one commit behind | Bump 517 merged the same day; it carries the 6.1.0 tag commit itself |
| Nested worker depth 2 and session search on by default (IronOrca pull request [11](https://github.com/IronbellyOrg/IronOrca/pull/11), for Coder issue [473](https://github.com/IronbellyOrg/Coder/issues/473)) | 2026-11-08 | Coordination | A coordinator's workers were refused when they tried to start their own: "Sub-worker dispatch is not permitted at depth 2 (max 1)", and browser-only users could not find the setting | Depth defaults to 2, so "section leads can launch their own component analysts and reviewers"; session search keeps 15 days |
| Agent sleep on by default with a coordinator guard (IronOrca pull request [12](https://github.com/IronbellyOrg/IronOrca/pull/12)) | merged 2026-11-26 | Coordination | Idle agents stayed running | Idle agents sleep after 30 minutes; a coordinator is not slept while a worker still needs it |
| `sc-coordinator-protocol` skill (IronClaude pull requests 1124, 1123) | 2026-12-03 | Coordination | Coordinator rules spread across the worker contract and command files | One skill and a `/sc:coordinator` command; loads Orca's own orchestration guide at start |

**Two corrections to the candidate milestones in the brief.**

1. "Coder PR 437" is an **issue**, not a pull request. Issue 437 was opened and closed on 2026-11-03; the fix is pull request 442, merged the same day.
2. "IronOrca orchestration added 2026-04-28" is in the fork's history but is **not Ironbelly's work**. GitHub lists `IronbellyOrg/IronOrca` as a fork created on 2026-10-27. Its first commit is dated 2026-03-16 and its authors are upstream contributors; the April 28 orchestration commits are upstream's. Ironbelly's own pull requests in that fork run from number 8 (created 2026-10-30) to number 16 (created 2026-12-02); earlier numbers (1 to 7) are not visible in the local clone or the pull request list and are UNVERIFIED.

## 3. Operating history versus documented history for November

**The requester's statement (operating history, given by the requester, not verified here):** "Ryan confirms November was when we switched from directing agents individually to working through coordinators, and when Gundy, William and Phillippe joined."

**How to read the table.** The left column restates the statement. The middle column holds only what the repositories record. "Coordinator's saved decision records" means the notes the coordinating agent keeps in its own memory folder (`/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/`); they are agent-written notes about what the owner said in chat, each with a date, and are weaker evidence than a commit or a pull request.

| Event | Requester's statement | Documented evidence (dates and links) | How they relate |
|---|---|---|---|
| First implementation of coordinator tooling | November | Orca's orchestration system was written on 2026-04-28 and first tagged `v1.3.24` on 2026-04-29. Those commits are upstream Orca's, in the fork's inherited history (`IronbellyOrg/IronOrca` is a fork created 2026-10-27). Ironbelly's own Orca pull requests start at [8](https://github.com/IronbellyOrg/IronOrca/pull/8) (2026-10-30). | **Earlier** than November, and not Ironbelly's own work |
| Coordinator tooling in IronClaude | November | First live worker checks pass 2026-11-04 (pull request [368](https://github.com/IronbellyOrg/IronClaude/pull/368)); worker contract on 16 commands 2026-11-06 ([411](https://github.com/IronbellyOrg/IronClaude/pull/411)); 15 more 2026-11-07 ([422](https://github.com/IronbellyOrg/IronClaude/pull/422)); read-only sweep 2026-11-14 ([539](https://github.com/IronbellyOrg/IronClaude/pull/539)) | **Supports** November |
| Coordination available in the workspace | November | Orca in the image 2026-09-18; Orca profile the default and orchestration skills pre-installed 2026-10-09 (pull requests [321](https://github.com/IronbellyOrg/Coder/pull/321), [322](https://github.com/IronbellyOrg/Coder/pull/322)) | **Earlier** than November. The capability was in the workspace 26 days before the first IronClaude worker-contract commit |
| The `sc-coordinator-protocol` skill | November | Skeleton and `/sc:coordinator` command first merged 2026-12-03 (pull requests [1124](https://github.com/IronbellyOrg/IronClaude/pull/1124), [1123](https://github.com/IronbellyOrg/IronClaude/pull/1123)) | **Later** than November |
| The `Coordinator` worktree | November | Its decision-record folders under `.dev/issues/` carry file dates from 2026-11-23. Of 182 entries, 177 hold a written date: 111 first dated in November, 44 in December, 22 earlier (those are issue folders about older issues). The earliest worker launch record file is dated 2026-11-23 (`.dev/issues/450/launch-prompt.md`). | **Supports** November (from November 23) |
| A coordinator already directing agents | November | A saved decision record dated 2026-11-05: "the coordinator is forbidden from stopping polling of all sessions; everything must flow through the coordinator", after the owner "found sessions unwatched" | **Supports** November (early November), as agent-written notes |
| The change from one hand-opened coordinator to one per project | November | Coder issue [516](https://github.com/IronbellyOrg/Coder/issues/516) (2026-11-18) records the "before" in one sentence: "The IronClaude coordinator today is one hand-opened Orca session (named ORCH-IronClaude) working in the main checkout. It carries the issue-pipeline duties only because the owner told it so in chat on 2026-11-18." The same issue records owner decisions of 2026-11-18: the term is "coordinator" everywhere, and every project gets a `Coordinator` branch, worktree and session. Coder pull request [525](https://github.com/IronbellyOrg/Coder/pull/525), merged 2026-11-23, builds it: a script that creates a Coordinator worktree and session for every project in a workspace, checked every 5 minutes. Coder issue [552](https://github.com/IronbellyOrg/Coder/issues/552) (2026-11-27) records the "after": "five projects already had a Coordinator worktree on branch `Coordinator` with a connected Claude session" | **Supports** November, and gives the date: one hand-opened coordinator on November 18, one per project by November 23, in use on five projects by November 27 |
| First release that shipped coordinator tooling | November | `v6.0.0` (2026-11-18) is the first tag containing the worker contract, the worktree rules and the sweep. The `sc-coordinator-protocol` skill is in no tag as of 2026-12-08 | **Supports** November for the rules; **later or untagged** for the skill |
| First design for a coordinator that starts work from issues | November | Built 2026-11-17 (pull request [591](https://github.com/IronbellyOrg/IronClaude/pull/591)); a saved decision record says the owner accepted those duties in chat on 2026-11-18; removed 2026-11-20 (pull request [682](https://github.com/IronbellyOrg/IronClaude/pull/682)), whose description says "Nothing runs this code: the issue watcher has `enabled: false` and never ran live" | **Supports** November as the date it was built; it **never ran** |
| Replacement design (the per-repository "orchestrator") | November | Design merged 2026-11-20 (pull request [681](https://github.com/IronbellyOrg/IronClaude/pull/681)); zero-setup watcher merged 2026-11-20 ([707](https://github.com/IronbellyOrg/IronClaude/pull/707)); workspace timer for it 2026-11-23 (Coder pull requests [523](https://github.com/IronbellyOrg/Coder/pull/523), [526](https://github.com/IronbellyOrg/Coder/pull/526)) | **Supports** November for the build |
| First rollout to workspaces (the watcher running by itself) | November | The design doc on `master` says a one-minute schedule "was read on one host on 2026-12-03, and successful cycles were not verified here". Before that: "No cron entry is enabled and `enabled` stays `false` until an owner-run live test" | **Later or not documented**. First sign of a schedule on a real host is December 3, unverified |
| Workers starting their own workers | November | Refused on November 6: "Sub-worker dispatch is not permitted at depth 2 (max 1)" (Coder issue [473](https://github.com/IronbellyOrg/Coder/issues/473), opened 2026-11-06). Coder pinned a depth-2 package on 2026-11-07 and re-pinned it on 2026-11-08; IronOrca pull request [11](https://github.com/IronbellyOrg/IronOrca/pull/11) merged 2026-11-08. Coder's own provenance note says of it: "No live workspace check exists for this change; the package was not run in any workspace image" | **Supports** November for the change. **Not documented**: that any workspace ran with it |
| Agents surviving a restart | November | Coder issue 437 (2026-11-03) records restores paused since 2026-10-31; fixed by pull request [442](https://github.com/IronbellyOrg/Coder/pull/442) the same day | **Supports** November |
| New contributors | Gundy, William and Phillippe joined in November | **Names in documents:** an onboarding deck first committed 2026-11-05 (pull request [303](https://github.com/IronbellyOrg/IronClaude/pull/303), opened 2026-10-26, merged 2026-11-05) lists a "Spec track (Gundy, Philippe)". On 2026-11-04 pull request [377](https://github.com/IronbellyOrg/IronClaude/pull/377) added "one work document per person", headed "William: v5.0.0 impact validation" and "Leandro: ...", "written for a fresh Coder workspace". A commit of 2026-12-01 moves stories "from William to Ryan". The spelling in the repositories is "Philippe". **GitHub logins:** two new logins first open pull requests in November, `IB-Lea` on 2026-11-23 and `swill-ib` on 2026-11-24 (IronClaude). No source says which login belongs to which person. In Coder, the only one of these names that appears is Leandro (first 2026-10-03). | **Supports** November: all three names first appear in IronClaude between November 4 and November 5. Which logins are theirs is **not documented** |
| Standing orders to the coordinator | November | Pull request [1165](https://github.com/IronbellyOrg/IronClaude/pull/1165) (2026-12-03): "The owner's eight dated standing orders to the coordinator lived only in one session's memory". The orders now in the worker contract are dated 2026-12-01 to 2026-12-04. Orders were being given in chat from early November (the saved record of 2026-11-05 above), but were not written into the framework until December | **Later**: the switch happened in November, its written rules date from December 1 to 4 |

**What the record supports.** November is the month Ironbelly switched, and the repositories date it to one week. On November 18 there was "one hand-opened" coordinator (Coder issue 516); on November 23 the workspace began creating one coordinator per project automatically (Coder pull request 525); on November 27 five projects had one running (Coder issue 552). Around that week Ironbelly built the pieces that make coordinator-led work possible for an agent: commands that run unattended (November 4 to 7), nested workers (November 8), a read-only view of all sessions (November 14), rules that say a coordinator, not a person, may own a session (November 23). The first saved decision record that orders "everything must flow through the coordinator" is dated November 5.

**What the record shows earlier.** The underlying tool is older and is not Ironbelly's: Orca's orchestration dates from April 2026, and the workspace had it installed by default from October 9.

**What the record shows later.** Three things people would recognise as "working through coordinators" are December events or have no verified start: the coordinator skill (December 3), the written standing orders (December 1 to 4), and a watcher schedule seen on a real host (December 3, unverified).

**What cannot be checked.** When people changed habit is not in either repository. Nothing I read says that no one worked through a coordinator before November, so the statement stands as the operating history and is not contradicted; it is only bounded by the dates above.

## 4. Contributor timeline (GitHub login names, data only)

Login names are reported exactly as GitHub shows them. Nothing here says which person a login belongs to, except where a repository file itself puts a name next to a login.

**First time each login opened a pull request, per repository** (all pull requests, any state; `gh pr list --state all` on 2026-12-08)

| GitHub login | IronClaude | Coder | IronOrca (fork's own pull requests) |
|---|---|---|---|
| `ironbelly` | 2026-01 (604 pull requests, 585 merged) | 2025-06 (278, 251 merged) | 2026-11 (1, merged) |
| `clayphi` | 2026-06 (159, 149 merged) | 2026-10 (70, 61 merged) | 2026-10 (3, 3 merged) |
| `alirezaftz` | 2026-04 (1, merged) | none | none |
| `app/github-actions` (the automatic bump bot) | 2026-10 (1, not merged) | 2026-06 (101, 65 merged) | none |
| `IB-Lea` | 2026-11 (17, 15 merged) | none | 2026-12 (1, open) |
| `swill-ib` | 2026-11 (7, 6 merged) | none | none |
| `app/ironbelly-upstream-monitor` (a bot) | none | 2026-12 (20, 10 merged) | none |

IronClaude has 789 pull requests in the list and Coder 469. The IronOrca list returns 5 pull requests, numbered 8, 9, 11, 12 and 16: numbers 1 to 7 are not returned and are UNVERIFIED.

**Pull requests opened per month, per login**

| Month | IronClaude: `ironbelly` | `clayphi` | `IB-Lea` | `swill-ib` | other | Coder: `ironbelly` | `clayphi` | bump bot | monitor bot |
|---|---|---|---|---|---|---|---|---|---|
| 2026-01 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-02 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-03 | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-04 | 7 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| 2026-05 | 78 | 0 | 0 | 0 | 0 | 45 | 0 | 0 | 0 |
| 2026-06 | 89 | 6 | 0 | 0 | 0 | 29 | 0 | 11 | 0 |
| 2026-07 | 16 | 0 | 0 | 0 | 0 | 13 | 0 | 10 | 0 |
| 2026-08 | 0 | 0 | 0 | 0 | 0 | 5 | 0 | 5 | 0 |
| 2026-09 | 18 | 7 | 0 | 0 | 0 | 88 | 0 | 13 | 0 |
| 2026-10 | 46 | 22 | 0 | 0 | 1 | 50 | 46 | 20 | 0 |
| 2026-11 | 184 | 96 | 17 | 4 | 0 | 44 | 12 | 40 | 0 |
| 2026-12 (to the 8th) | 147 | 28 | 0 | 3 | 0 | 1 | 12 | 2 | 20 |

**What the table shows.**

- **One author until June.** In IronClaude every pull request from January to May was opened by `ironbelly`, except one in April. `clayphi` first appears in June (2026-06-03, the session manager skill).
- **A second regular author in Coder in October.** `clayphi` opened three pull requests in Coder on 2026-10-02 and 46 that month.
- **Two new logins in late November.** `IB-Lea` opened 13 pull requests on its first day, 2026-11-23, all about the swarm tool's resume behaviour. `swill-ib` first opened pull requests on 2026-11-24.
- **No pull requests in IronClaude in August.** This matches the gap in Coder's automatic bumps (section 1.1).

**Who merges.** Since 2026-10-01, `ironbelly` merged 426 IronClaude pull requests and `clayphi` 94; in Coder `ironbelly` merged 145 and `clayphi` 60. `IB-Lea` merged none and `swill-ib` one, its own pull request 1148. So approval still sits almost entirely with the two earlier accounts.

**Commit author names** are a separate set of labels and do not match the logins one to one. Ironbelly's own work on IronClaude's `master` starts on 2026-01-27 ("Initial commit with IRonbelly Improvements", merge of pull request 1); six commits earlier in January carry other names and predate it. On `master` since 2026-01-01 the names in first-commit order are: `smartdddlab`, `kazuki nakai`, `Sergei Frolov` (January, before the first Ironbelly commit), `RyanW` (from 2026-01-27, 157 commits), `Ironbelly` (from 2026-01-27, 631), `Claude`, `Yuxin Liu`, `Utakata`, `Ironbelly Ryan`, `clayphi` (from 2026-03-25, 192), `Alireza` (2026-04-13 to 04-23, 25), `alirezaftz`, `Alireza Fathalizadeh`, `Ryan wiancko` (2026-05-28 to 10-25, 112), `coder` (from 2026-10-23, 744), `IB-Lea` (from 2026-11-23, 3), `swill-ib` (from 2026-11-24, 4). The name `coder` is the most frequent since late October; it is the same name as the archive commits in section 1.5. Whether it is one person, several people or agent sessions was not determined: UNVERIFIED.

**Names next to logins in repository files.** IronClaude's iteration plan names an epic file after a login each (`E1-ryan.md`, `E2-clay.md`, `E3-leandro.md`, `E4-swill-ib.md`, `E4B-swill-ib.md`, `E1B-ryan.md`, `E2B-clay.md` under `.dev/iterations/iteration-3/epics/`). A commit of 2026-12-01 (`c8804509e`) says stories "leave epic E4B (swill-ib) and become epic E1B (Ryan)". These are the only places a source links a login with a person's name, and they do not cover `IB-Lea`.

## 5. Where a person still stepped in in December

"Still steps in" below means one of two things, and each row says which: a rule that reserves a decision for a person, or an open item that exists because the automatic path does not work yet.

**Coder side (the workspace)**

| Where a person steps in | Kind | Evidence (December 2026) |
|---|---|---|
| Merging every IronClaude bump | Reserved by design | 59 bumps merged to date; of eight sampled, seven by `ironbelly` and one by `clayphi`, none by auto-merge. One bump was waiting on December 8 ([601](https://github.com/IronbellyOrg/Coder/pull/601)). Since December 1 every Coder merge (19) was by `ironbelly` or `clayphi` |
| Merging every other pull request | Reserved by design | 13 pull requests open on December 8, none with an approving review on record: 8 from the upstream-monitor bot, 5 from `clayphi` (the Orca upstream-sync work for issue 546) and the bump |
| Repairing a failed template promotion | Manual rollback | The promotion workflow ends a failure with the command to roll back "manually"; "nothing is rolled back automatically" (`.github/workflows/coder-ci-push.yml` on `origin/main`) |
| Starting coordinators with the new IronClaude skill | Open gap between the two repositories | [Issue 566](https://github.com/IronbellyOrg/Coder/issues/566) (opened 2026-12-03, open): the workspace's coordinator launch prompt does not yet call `sc-coordinator-protocol` first, so a coordinator does not load Orca's guide at startup. The script on `origin/main` contains no call to the skill |
| The issue watcher on a brand-new project | Open bug | [Issue 598](https://github.com/IronbellyOrg/Coder/issues/598) (opened 2026-12-08, open): "A brand-new project ... in a brand-new workspace never got an issue-watcher config"; the coordinator found no config and `check-config` printed `config_invalid` |
| Relaunching a coordinator whose session stopped | Open gap | [Issue 552](https://github.com/IronbellyOrg/Coder/issues/552) (2026-11-27, open): live sessions were not named `COORD-<Repo>` as the owner decided on November 18, and "Both runs changed nothing" |
| Agent sleep and the coordinator guard | Owner gate | The provenance note of 2026-11-26 for the new Orca package ends "Status: not built or published by CI"; verification was "reported by the IronOrca side, not run by Coder" (`orca-build/provenance.md`) |

**IronClaude side (the framework)**

| Where a person steps in | Kind | Evidence (December 2026) |
|---|---|---|
| Approving a halted decision in the worker's own session | Being removed | [Issue 1078](https://github.com/IronbellyOrg/IronClaude/issues/1078) (2026-12-02, open): on December 2 the owner approved in the coordinator's chat, the coordinator relayed it, and "the worker refused to record the Ruling and asked the owner to type the approval into its own session". On December 8 commit `ecea0ba3a` changed the rule: a coordinator's relay of the person's own words "counts" |
| Confirming who may approve | Reserved, by owner decision | [Issue 1138](https://github.com/IronbellyOrg/IronClaude/issues/1138) (2026-12-03, open): "The owner decided on 2026-12-03 to keep the approvers file", and unconfirmed ids still approve until the stricter rule is built |
| Small decisions from workers | Being removed | [Issue 1140](https://github.com/IronbellyOrg/IronClaude/issues/1140) (2026-12-03, open): on December 3 the coordinator asked the owner whether a worker could run "one read-only GitHub call"; standing order O4 of the same day lets the coordinator decide such steps itself |
| Merges, destructive actions, force pushes, money beyond a plan, real design choices | Reserved by standing order | Worker contract on `master`, standing order O4 (2026-12-03) lists these as still going to the owner |
| Merging anyone else's pull request | Reserved by standing order | Standing order O2 (2026-12-01): "the coordinator merges only the owner's own pull requests, and every other pull request stays the owner's to merge". O5 (2026-12-02) allows it only for pull requests authored by `ironbelly` |
| Merging, in practice | Observed | 174 IronClaude pull requests merged December 1 to 8: 154 by `ironbelly`, 17 by `clayphi`, 1 by `swill-ib` (its own pull request), and 2 with no merger recorded |
| Holding a release behind the workspace | Observed once | [Pull request 498](https://github.com/IronbellyOrg/IronClaude/pull/498) was titled "DO NOT MERGE until Coder 20261110-1 is on every workspace" (November 11). A person had to know the state of the workspaces |
| Agents skipping required steps | Open bug | [Issue 1150](https://github.com/IronbellyOrg/IronClaude/issues/1150) (2026-12-03, open): "Agents skip mandatory protocol steps and tool refusals to finish faster, and nothing mechanical stops them" |

**What this shows.** In December a person no longer directs agents one by one, which matches the operating history. A person still does three things: merge (every merge in Coder in December, and all but one in IronClaude, was made by the `ironbelly` or `clayphi` account), give the approvals that the rules reserve, and bridge the two repositories where one side has shipped something the other has not wired up yet (issues 566, 598 and 552 are all of that kind). Two of the reserved approvals were loosened in the first days of December (1078 on December 8, 1140 on December 3), which suggests the line was still moving.

## 6. Milestone table

Evidence status uses one of: proposed, merged, tagged, promoted, tested on real work, broadly adopted. "Promoted" means the Coder template release workflow ran on `main` after the merge; that workflow ran 24 times in June, 13 in July, 8 in August, 85 in September, 109 in October and 78 in November (`gh run list --workflow coder-template-main.yml --branch main`). I did not match each row to one workflow run, so "promoted" rows rest on the merge being on `main` and the workflow running on every push to `main`.

| Date | Project | Milestone | Previous constraint | Capability unlocked | Practical implication | Evidence status | Source URL | Limitation |
|---|---|---|---|---|---|---|---|---|
| 2026-01-27 | IronClaude | First Ironbelly commit on `master` ("Initial commit with IRonbelly Improvements", pull request 1) | The repository was a copy of another project | Ironbelly can change the framework | Work on the framework starts | merged | https://github.com/IronbellyOrg/IronClaude/pull/1 | Inherited history goes back to 2025-07-14 |
| 2026-04-28 | IronOrca | Orca's inter-agent orchestration system added | Agents ran one at a time, each directed by a person | A coordinator agent can start, message and wait for worker agents | Coordination becomes possible in any Orca install | tagged (first non-preview tag `v1.3.24`, 2026-04-29) | https://github.com/IronbellyOrg/IronOrca/commit/c9391e203f | Upstream work in the fork's inherited history, not Ironbelly's; commit and tag dates from the local clone |
| 2026-05-20 | Coder | First commit of the AIDev02 template | One workspace template (AIDev01) | A new template can be built around the tools agents need | Basis of everything below | merged | https://github.com/IronbellyOrg/Coder/commit/ca18d65887e91009a5ba7831042100d78a06c914 | Folder `templates/VSCode-AIDev02`; commit "consolidate v1.3-2026Upgrade working tree to v3", no pull request number checked |
| 2026-05-26 | cross | IronClaude baked into the workspace image at a fixed commit (Coder pull request 31) | Each person installed IronClaude themselves | Every workspace has the same IronClaude | One place controls which IronClaude everyone gets | promoted | https://github.com/IronbellyOrg/Coder/pull/31 | The tool was on disk only; sessions were not set up by the template until September |
| 2026-06-18 | cross | First automatic version bump merged (Coder pull request 91) | The pin moved only when a person noticed | An IronClaude change reaches the workspace image with no person carrying it | IronClaude can change daily | merged | https://github.com/IronbellyOrg/Coder/pull/91 | A person still merges each bump |
| 2026-06-22 | Coder | Tag `aidev02-v1.0` | No tagged AIDev02 release | A fixed, known-good image | First stable point of the new workspace | tagged | https://github.com/IronbellyOrg/Coder/tree/aidev02-v1.0 | Carries IronClaude commit `b97b633` of 2026-06-18 (in `templates/VSCode-AIDev02/Dockerfile.coder` at that tag); the tag has no release page |
| 2026-09-18 | Coder | Orca installed in the workspace image (pull request 168) | No Orca in a workspace; it had to be installed on a person's machine | Orca where the agents already run | Coordination tooling is in the same place as the code | merged | https://github.com/IronbellyOrg/Coder/pull/168 | Opt-in and owner-only at this date |
| 2026-09-25 | cross | IronClaude installer runs at workspace start (Coder pull request 207) | The tool was on disk for four months but never set up in a session | Commands, skills and hooks appear in every new session | A new workspace is ready to use with no setup | promoted | https://github.com/IronbellyOrg/Coder/pull/207 | Existing workspaces get it only after rebuild or update |
| 2026-10-09 | Coder | Orca profile becomes the default and Orca's coordination skills are pre-installed (pull requests 321, 322) | "Every developer has to click through this setup by hand" (issue 308) | A fresh workspace can coordinate agents with no click | Coordination is the default, not an opt-in | promoted | https://github.com/IronbellyOrg/Coder/pull/321 | Rollout to existing workspaces not measured |
| 2026-10-30 | IronOrca | Ironbelly's Orca changes moved from patch files into a fork (pull request 8, merged 2026-11-01) | Workspace changes to Orca were four patch files kept in Coder | Ironbelly can change Orca itself | Orca can be adapted to coordinator-led work | merged | https://github.com/IronbellyOrg/IronOrca/pull/8 | Fork created 2026-10-27 |
| 2026-11-02 | IronClaude | Release v5.0.0: codegraph replaces codebase-memory and Serena | Code search through two older tools | Faster structural code lookup for agents | Changes how agents find code | tagged | https://github.com/IronbellyOrg/IronClaude/releases/tag/v5.0.0 | Coder followed in four pull requests that name their step (1, 2, 4, 5) |
| 2026-11-04 | IronClaude | Worker contract: commands can run unattended and write a result file (pull requests 368, 411, 422) | Commands assumed a person at the keyboard | An agent can run a command for another agent | Agents can supervise agents | tested on real work (live checks on November 4 in Orca workers) | https://github.com/IronbellyOrg/IronClaude/pull/368 | 16 commands on November 6, 15 more on November 7 |
| 2026-11-08 | cross | A coordinator's workers can start their own workers (IronOrca pull request 11, Coder issue 473) | "Sub-worker dispatch is not permitted at depth 2 (max 1)" | Two levels of agents | A coordinator can delegate to leads who delegate | merged (pinned in Coder on 2026-11-07 and 2026-11-08; Coder's note says the package "was not run in any workspace image") | https://github.com/IronbellyOrg/IronOrca/pull/11 | Depth 2 default is Ironbelly's fork setting; upstream's default differs |
| 2026-11-14 | IronClaude | Read-only sweep of all sessions (pull request 539, phase 1 of "orchestrator mode") | No single view of what every session is doing | One report of every session, worktree and what waits on a person | A coordinator can see the whole picture | merged | https://github.com/IronbellyOrg/IronClaude/pull/539 | The pull request lists limits in its own known-limits note |
| 2026-11-18 | IronClaude | Release v6.0.0 | Headless pipelines and twelve commands still shipped | A smaller framework; first release with the worker contract and worktree rules | Unattended rules reach every workspace | tagged | https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.0.0 | Breaking; needs a forced install |
| 2026-11-18 | Coder | Owner decides every project gets a coordinator (issue 516) | "One hand-opened Orca session" acted as coordinator | A coordinator per project, created by the workspace | The switch to coordinator-led work | proposed (issue of 2026-11-18, built on 2026-11-23) | https://github.com/IronbellyOrg/Coder/issues/516 | Decision recorded in an issue body |
| 2026-11-19 | IronClaude | Release v6.1.0 | Task and documentation bundle still shipped | Smaller again | Less to learn | tagged | https://github.com/IronbellyOrg/IronClaude/releases/tag/v6.1.0 | Breaking for anyone who typed the removed commands |
| 2026-11-23 | Coder | Workspace creates a Coordinator worktree and session for every project (pull request 525) | Each coordinator was opened by hand | Coordinators exist by default | New projects get a coordinator with no action | tested on real work (five projects had one on 2026-11-27, issue 552) | https://github.com/IronbellyOrg/Coder/pull/525 | Sessions were not yet named as decided (issue 552) |
| 2026-11-20 | cross | Run-evidence archive starts (first commits 2026-11-20; IronClaude pull request 711 merged 2026-11-22) | Removing a worktree destroyed its working files | Workspaces are saved before removal | Evidence of agent work survives | broadly adopted (122 folders from four repositories by 2026-12-08) | https://github.com/IronbellyOrg/IronClaude/pull/711 | Archive not known to be read after saving |
| 2026-11-26 | cross | Agent sleep on by default, with a guard that keeps a coordinator awake (IronOrca pull request 12; Coder pull request 547 pins it) | Idle agents ran forever | Idle agents sleep after 30 minutes | Lower cost; coordinators stay reachable | merged | https://github.com/IronbellyOrg/IronOrca/pull/12 | "Existing workspaces get it after the user clicks Update" (Coder changelog) |
| 2026-12-03 | IronClaude | `sc-coordinator-protocol` skill and `/sc:coordinator` command (pull requests 1124, 1123) | Coordinator rules spread over several files | One skill that loads Orca's own guide at startup | A coordinator session can be started the same way every time | merged | https://github.com/IronbellyOrg/IronClaude/pull/1124 | The workspace launch prompt does not call it yet (Coder issue 566, open) |
| 2026-12-03 | IronClaude | Owner's standing orders written into the worker contract (pull request 1165) | The orders "lived only in one session's memory" | Rules that outlive one session | A coordinator's authority is written down | merged | https://github.com/IronbellyOrg/IronClaude/pull/1165 | Text and tests only; no enforcement code |
| 2026-12-08 | IronClaude | A coordinator's relay of the person's confirmation counts (commit `ecea0ba3a`) | The person had to type an approval into each worker's session | Approval through the coordinator | Fewer trips into worker sessions | merged | https://github.com/IronbellyOrg/IronClaude/commit/ecea0ba3a | Rule change only; issue 1078 stays open |

## 7. Conflicting evidence and unresolved questions

Each item says what each source actually establishes.

1. **When coordination was first implemented.**
   - The task brief says: "IronOrca orchestration added 2026-04-28 per its own log".
   - The IronOrca clone shows commits dated 2026-04-28 (`feat(orchestration): add inter-agent orchestration system (#1188)`), in a repository whose first commit is 2026-03-16.
   - GitHub shows `IronbellyOrg/IronOrca` is a fork created 2026-10-27, and its own pull requests start at number 8 (2026-10-30).
   - What this establishes: the April date is real and is the date the orchestration code was written, by upstream contributors. It is not the date Ironbelly adopted or changed it. Both facts can be used if they are stated separately.

2. **"Coder PR 437".**
   - The task brief lists "Coder PR 437 (Orca agent restores after a restart)" as a milestone.
   - GitHub shows 437 is an issue (opened and closed 2026-11-03), not a pull request. The fix is pull request 442, merged 2026-11-03.
   - What this establishes: the milestone is real; its number and type were wrong in the brief.

3. **When the watcher started running by itself.**
   - IronClaude pull request 707 is titled "zero-setup watcher" and merged 2026-11-20.
   - Its design doc on `master` says the package ships with `enabled: false`, "No cron entry is enabled ... until an owner-run live test", and a one-minute schedule "was read on one host on 2026-12-03, and successful cycles were not verified here".
   - Coder pull requests 523 and 526 (2026-11-23) install the cron entry in the workspace.
   - Coder issue 598 (2026-12-08, open) reports a brand-new project that "never got an issue-watcher config".
   - What this establishes: the code and the timer existed from November 23. A verified first successful automatic cycle is not documented. The merge date must not be reported as the rollout date.

4. **Whether the first coordinator design ever ran.**
   - IronClaude pull request 591 (2026-11-17) added the coordinator handoff, and a saved decision record says the owner accepted those duties the next day.
   - IronClaude pull request 682 (2026-11-20) removed it, stating "Nothing runs this code: the issue watcher has `enabled: false` and never ran live."
   - What this establishes: the design existed on `master` for three days and was never used live. Counts of "coordinator pull requests merged in November" would overstate what ran.

5. **When workspaces received a change.**
   - The Coder changelog says for one change: "Existing workspaces get it after the user clicks Update."
   - I found no per-change record of when existing workspaces were updated.
   - What this establishes: a merged bump or a promoted template shows what a new or updated workspace gets. When people actually had it is not recorded.

6. **The spelling of a name.** The requester wrote "Phillippe"; the repository document writes "Philippe" (`docs/onboarding/ironclaude-onboarding.html`). I report the repository's spelling and do not decide which is right.

7. **Unresolved: who the `coder` commit name is.** It is the most frequent commit author name in IronClaude since late October (744 commits) and made 128 of the 129 archive commits, but no source says whether it is a person's git setting, several people, or agent sessions. It matters for any count of "how much people did versus agents did", which this lane was not asked to make.

8. **Unresolved: IronOrca pull requests 1 to 7.** They are not returned by the API for the fork and are not in the local clone. The provenance note in Coder refers to "IronOrca #1" as the change that moved patches into the fork, so those numbers were used before the fork's visible history begins.

## 8. Gaps

- **When people changed habit.** Neither repository records how work was assigned day to day. The November statement stands as operating history. The closest dated records are the three in section 3 (one hand-opened coordinator on November 18, automatic coordinators from November 23, five in use on November 27).
- **Which GitHub login belongs to which person.** No source maps `IB-Lea` or `swill-ib` to the names Gundy, William or Philippe. `IB-Lea` is not linked to any name.
- **When an existing workspace received a change.** No per-change record was found. The lag figures in section 1.1 end at the merged bump, not at a person's workspace.
- **Whether each "promoted" milestone was built and released.** The template release workflow ran on every push to `main`, but I did not match each milestone to one run and its result.
- **Why each unmerged bump pull request was closed.** 33 were never merged; the per-pull-request close reason was not read.
- **The first verified automatic cycle of the issue watcher.** The design doc says successful cycles were "not verified" as of its last update; issue 598 reports a new project with no watcher config.
- **IronOrca pull requests 1 to 7** return "Not Found". The four commits of October 30 are named in Coder's provenance note, so that part is documented from the Coder side.
- **Who the `coder` commit name is.** See section 7, item 7.
- **Use of the run-evidence archive.** It proves worktrees were saved. Whether anyone has read the saved material is not shown.
- **Time of day.** Lags are in calendar days. A bump merged the same night as the IronClaude commit and one merged 20 hours later both count as 0.
- **Rollout before September.** Between May 26 and September 24 the image contained the `superclaude` program but the template did not set it up in sessions. Whether people ran `superclaude install` by hand in that period is not recorded.
- **Not read:** no tarball in the run-evidence archive was opened, and no Coordinator worktree transcript was opened; the Coordinator worktree was dated from file dates and from the dates written in small record files only.

## 9. Recommendations

**Prioritized findings** (ranked by how much each changes a reader's picture of the year; "impact" is the size of that change)

| Rank | Finding | Evidence strength | Impact |
|---|---|---|---|
| 1 | The switch to coordinators is dated in the repositories: one hand-opened coordinator on November 18, one per project from November 23, five in use on November 27 | High: three Coder records, each dated | High. It turns an operating-history statement into a checkable date |
| 2 | The automatic version link has run since June 18: 59 merged bumps, 53 of them within two days of the IronClaude commit | High: pull request data, all 59 computed | High. It is the mechanism that made every later change reach people |
| 3 | For four months (May 26 to September 24) the workspace carried IronClaude without setting it up in sessions | High: Dockerfile comment at a tag, pull request 207 text | High. It moves the real start of "IronClaude in every workspace" to late September |
| 4 | The coordination tool is upstream Orca's work of April 2026; Ironbelly's own Orca work starts October 30 | High: fork creation date on GitHub, fork's pull request numbers | Medium. It prevents a wrong credit and a wrong date |
| 5 | Merge dates are not rollout dates: the issue watcher's first verified automatic cycle is not documented, and a new project had no watcher config on December 8 | High for the statements (design doc, open issue); the cycle itself is unknown | Medium. It stops November 20 being reported as the date the watcher started |
| 6 | A person still merges everything: in December all 19 Coder merges were by two accounts, and 171 of 174 IronClaude merges were (one by a third account, two with no merger recorded) | High: merge records | Medium. It qualifies "working through coordinators" |
| 7 | Three gaps between the repositories are open in December (Coder issues 566, 598, 552) | High: open issues, plus a search of the script on `main` | Medium. It shows the integration is still being finished |

These are for whoever writes the year-end report from this file. Nothing here was changed in any repository.

1. **Report the November switch as the week of November 18 to 23, with its three dated anchors.** Coder issue 516 (one hand-opened coordinator, November 18), Coder pull request 525 (one per project, November 23) and Coder issue 552 (five in use, November 27). They are the only records that date the change in practice, and a reader can check each in one click.
2. **State the two "earlier" facts next to it, in one sentence each:** the coordination tool is upstream Orca's work of April 2026, and the workspace had it on by default from October 9. Without them a reader would conclude Ironbelly built coordination in November, which the record does not support.
3. **Do not report a merge date as a rollout date** for the issue watcher. Use "code merged November 20, timer installed November 23, first verified automatic cycle not documented".
4. **Quote the lag with its scope:** 53 of 59 automatic bumps merged within two days of the IronClaude commit, measured to the merged pull request, not to a workspace.
5. **Use the May handoff and the November handoff as the before-and-after pair** for how the two repositories work together: a written prompt that lapsed (May 25 to June 16) against an issue number fixed in the other repository the same day (November 2 to 3).
6. **Name the open gaps between the repositories as current work, not as history:** Coder issues 566, 598 and 552 are each something one side shipped that the other has not wired up.

**For the milestone table (section 6):** keep "proposed", "merged" and "tagged" rows as they are; a row marked "tested on real work" rests on one dated statement and should say so where the report uses it.

**Not recommended:** inferring which login is which person, or counting agent work against person work from commit names. Neither is supported by a source.

### Metrics

| Measure | Value | Source |
|---|---|---|
| Automatic bump pull requests opened by the monitor | 93 (59 merged, 33 not merged) | GitHub pull request list |
| Runs of the IronClaude monitor workflow | 237 (first 2026-05-27) | `gh run list` |
| Bumps merged within two days of the IronClaude commit | 53 of 59 | section 1.1 |
| Runs of the Coder template release workflow on `main`, June to November | 24, 13, 8, 85, 109, 78 | `gh run list` |
| Changes to the Coder installer for IronClaude | 10 (July to November) | `git log` |
| Archive folders in `run-evidence` | 122 (103 IronClaude, 17 Coder, 1 IronFlow, 1 IronOrca) | archive index |
| IronClaude pull requests by month, September to December | 25, 69, 301, 178 (December to the 8th) | section 4 |
| Coder pull requests by month, September to December | 101, 116, 96, 35 (December to the 8th) | section 4 |
| IronClaude merges in December by account | 154 `ironbelly`, 17 `clayphi`, 1 `swill-ib` | GitHub pull request list |
| Open IronClaude issues opened in December | 74 | GitHub issue list |
