# Verify issue 1210 (Sweep Engine) against issue 1264

Date: 2026-12-11. Read-only research. Worktree: /home/coder/workspaces/worktrees/IronClaude/Coordinator (branch Coordinator).
Tags: VERIFIED = read the line or ran the command; INFERRED = reasoned from verified facts; UNVERIFIED = not checked.

## Summary (5 lines max)

1. 1210 is OPEN and only proposed: no engine code, no plan or tasklist, no PR, no comments (VERIFIED). It is a sub-issue of #757.
2. The engine is meant to own schedule and other central functions; modules (today's sweep, the ask net) only gather, ingest, process and output read-only. The one send it names is the wake message to the coordinator Run, not input to a worker terminal.
3. A "hung API retry unstick" check could become a later module in theory, but 1210 does not say how a module is added, how often it runs, or whether it may type into a session; those are its open questions.
4. The only built outside-session periodic process today is the ask net (Orca automation, every 5 min). Its prompt forbids typing into a worker, and the contract says the sweep never types (WORKER-CONTRACT.md:215).
5. Recommended: 1264 is a constrained candidate child module of 1210, not blocked by it. Fix the wording "periodic processes proposed in #757 or #1210", and add the line-215 and ask-net facts.

## Findings

### (a) What the Sweep Engine is meant to be

- Origin. 1210 was written because #757 needed the sweep to take new consumers (ask net, a planned change watcher, a later merged-PR check). The owner asked on 2026-12-04 for a modularity evaluation and a "Sweep Engine" sub-issue if a refactor was needed. The evaluation found 2 pass, 2 partial, 4 fail and recommends a refactor. VERIFIED: 1210 body ("What was tried"); `gh issue view 1210 --repo IronbellyOrg/IronClaude`.
- Owner direction, quoted: "an engine owns run frequency and the other central functions; modules (the current sweep, the ask net, and later ones) own how input is gathered, ingested, processed and output." VERIFIED: 1210 body.
- Engine owns (proposed boundary): "schedule, overlap lock, last-run and health stamps, per-module state with one atomic writer and one lock, read budgets and timeouts (including every terminal read), the one Orca wake send, change-detection primitives, publication policy and the module registry". VERIFIED: 1210 "Relevant files and links".
- A module owns: "gather (with its own read-only allowlist), ingest, process and output". VERIFIED: same section.
- Fuller table (engine adds "sender identity (`--from`)", "module registry and config"). VERIFIED: `.dev/brainstorms/20261204-issue-757-sweep-outside-session/sweep-modularity-evaluation.md:66-71`. This file is local, not on GitHub: 1210 says it lands there when #757's files are pushed.
- Modules named: the current sweep, the ask net (Stage 1), the change watcher as module 3 (Stage 2). Later: publication policy (Stage 3), `probes.py` split by source when GitHub reads arrive (Stage 4). VERIFIED: 1210 "Done when"; evaluation section 7 (lines 93-101).
- The 1210 body says the engine "owns run frequency" and that "one place sets how often each module runs". It sets no number. VERIFIED: 1210 "Done when".

### (b) Would a hung-API unstick check be a natural module?

- Fits the shape: it would be a model-free periodic check over every session, which is the same kind of work as the watcher (module 3: "consumes the sweep module's output, compares, wakes"; evaluation line 82). INFERRED.
- Does not fit the read-only shape: 1210 modules gather read-only ("its own read-only allowlist") and the engine's only named send is "the one Orca wake send" (evaluation line 70 adds sender identity `--from`). The wake is an `orchestration send ... --type status` message to the Run inbox, not typed input to a terminal; see `src/superclaude/cli/asks/relay.py:151-165` (VERIFIED). So no module action that types into a worker session is described. INFERRED from VERIFIED text.
- How a module is added: not answered. 1210 lists it as an open question: "module configuration, registration and state location". VERIFIED: 1210 "Done when"; evaluation line 90.
- How often modules run: not answered. The engine "owns run frequency"; the process model (one scheduler, an Orca automation precheck, or cron) is an open question. VERIFIED: 1210 "Done when"; evaluation lines 87-89.
- Whether a module may send input to a session: not addressed anywhere in 1210 or in the evaluation (grep for send/type in the evaluation finds only the wake send). UNVERIFIED as a decision; absent from the text. Stage 1 is also stated as "no behavior change", so the engine's first stage will not add one.
- Related rule that any module would meet: the ask net's own Orca job prompt says "never answer, type into, restart or close a worker" (VERIFIED: `src/superclaude/cli/asks/net.py:22-25`), and the contract says "The read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb" (VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md:215`, API-error continuation). The observer adapter forbids "send" (VERIFIED: `src/superclaude/cli/observe/adapter.py:1-7`, forbidden token at line 45). The sweep's `ALLOWED_ORCA` holds 12 read templates, none a terminal read or send (VERIFIED: `src/superclaude/cli/sweep/probes.py:61-86`). A grep of `src/superclaude/cli` for `terminal send`, `terminal read`, `isApiErrorMessage` and `api_retry` finds no detector code (VERIFIED; absence).

### (c) Built, partly built or proposed

- Only proposed. No engine package, class or file: `grep -rIl -i "sweep engine|sweep_engine|SweepEngine"` over the worktree hits only `.dev/` notes (the 757 brainstorm, iteration and review files, and the 1264 draft), none under `src/` or `tests/`. VERIFIED. `git ls-tree origin/integration` shows no `sweep/engine` or `cli/engine` path. VERIFIED.
- No plan or tasklist for 1210: `.dev/issues/1210/` does not exist here and no `.dev/tasks` package names it. VERIFIED. The 1210 body asks for "a design stage" first. VERIFIED.
- No PR for 1210. `gh search prs "1210"` finds only #1211 (merged), which is #757's D11 (latest.json in place) and D12 (ask coverage in the JSON); its title cites issue 757. The 757 closeout comment says the outside scheduler, wake on change and contract update "still wait for the Sweep Engine, issue 1210". VERIFIED. 1210's timeline shows cross-references from #1211 and #1264 only. VERIFIED.
- Parent: #757 (the `parent_issue_added` event; `gh api repos/IronbellyOrg/IronClaude/issues/1210/parent` returns 757). VERIFIED. No sub-issues. VERIFIED.
- Depends on / blocks (from 1210 and the 757 record): 1210 is the child of #757. #757's watcher work packages WP5 and WP6 "wait for this engine's module interface" (1210 body); #757's remaining acceptance items (outside scheduler, wake on change, WC-16 update) wait on 1210 (757 closeout comment 2026-12-05). D11 and D12 do not wait and were delivered in #1211. VERIFIED. 1210 names no other blocking issue.
- What is partly built nearby, not the engine: the ask net (`src/superclaude/cli/asks/`: `net.py`, `relay.py`, `store.py`, `commands.py`) is built and merged: an Orca automation `ironclaude-ask-net`, trigger `*/5 * * * *`, with a model-free precheck `superclaude asks relay --check` and, only when the precheck exits 0, a fresh `--model sonnet` agent that runs `asks relay --send`. VERIFIED: `net.py:17-26`, `net.py:46-52`; contract lines 153-158.
- It is the first Stage 1 module and today it is also the only periodic process outside a session. VERIFIED: contract line 370 (WC-16) says the ask net is "the one exception" to "Phase 1 adds this duty, not a scheduler".
- `/sc:sweep` is still explicit-only: "Nothing starts it automatically". VERIFIED: `src/superclaude/commands/sweep.md:22`.

### (d) State and owner decisions in comments

- State: OPEN, label `enhancement`, created and last updated 2026-12-04T16:08Z. VERIFIED.
- Comments: none (`comments: []`). VERIFIED. So there are no owner decisions on 1210 itself.
- Owner decisions that exist are in the body and the parent: "The owner's direction: an engine owns run frequency and the other central functions" (1210 body); the 2026-12-04 decisions A, B and C recorded in the 757 design spec (`design-spec.md:11`: A = latest.json in place, B = ask coverage into the sweep JSON, C = the modularity evaluation, verdict YES, "Sweep Engine sub-issue, owner to file"). VERIFIED. The #757 comment of 2026-12-03 is an owner-approved addition: deploy the ask net and add two checks (merged-PR, claim-without-worktree) to the outside job, wrap every `orca terminal` read in a timeout. VERIFIED (757 comments); it is a #757 decision, which 1210 inherits as a central function.
- Open questions in 1210 "Done when": how one module reads another's output; the process model; module configuration, registration and state location; whether `issue_watch` becomes a module. VERIFIED.
- The 2026-12-04 accuracy-check comment on #757 says the 757 request is still unbuilt, with no `coord_watch` package. VERIFIED.

### Other facts that matter for 1264

- The contract already has a send rule for the in-session coordinator only: "This is the single contract-owned errored-state response for the in-session coordinator" (line 215) and S12 needs idle-at-prompt plus failover completion (line 175, line 218). The 1264 body cites S12 and the busy-session veto correctly (also line 185: "never interrupt; never type into a busy, S11 or S4 session"). VERIFIED.
- The ask net's agent is a model session (`--model sonnet`), started only after the model-free precheck. A "model-free" typed recovery would have to run in the precheck or in a new non-model step; the precheck today is documented as read-only (`asks relay --check` "exits 0 when there is an unrelayed ask ..., and exits 1 only when a complete scan found nothing", contract line 157). INFERRED.
- 1264 allows edits only under `src/superclaude/cli/observe/**` among code paths. A host in the ask net or the engine would need `src/superclaude/cli/asks/**` and `src/superclaude/cli/sweep/**`, which are outside its allowed files. VERIFIED from the 1264 body.

## Effect on 1264

Recommended relationship: **candidate child module of 1210 that constrains it, with context-only dependency in the other direction.** Not a host, not blocked, not a duplicate.

- Not blocked. 1210 has no code, plan or date, and its Stage 1 is "no behavior change". Waiting for it would leave the hang unsolved for an unknown time. 1264 should choose its host by what exists now and stay portable to a module later. INFERRED.
- Overlap is small. 1210 is about where periodic work is scheduled, locked and stored; 1264 is about one detector and one write action. The shared piece is the host. 1264 should not build a scheduler, a state layer or a module registry; if it did, it would duplicate 1210's central functions (the evaluation calls a second state file with its own lock "defect F3, F4"). INFERRED.
- 1264 constrains 1210. It adds a case 1210's design does not cover: a module with an action that types into a terminal. 1210's engine boundary names only read-only gather and the one wake send, and its "no behavior change" Stage 1 gate protects the S14 safety path. A typing module would need a decision from the owner on a per-module action allowlist and on whether the engine, not the module, performs sends (which would fit "the one Orca wake send" and "every terminal read" timeouts living in the engine). Raise this on 1210, not in 1264's own diff. INFERRED.
- Host choice today: the sweep and observer are read-only by contract (line 215, `adapter.py`, `sweep.md:14`), and the ask net's agent is forbidden to type (`net.py:22-25`). So no existing periodic host may type today. The least-conflict option is a separate action step behind the existing model-free precheck pattern, with its own allowlist and test, so it can later move onto the engine as a module. INFERRED; owner decision needed.
- 1264's Step 1 already says "choose an existing host ... stop and ask rather than silently omit sessions". That still holds; add the facts above so the choice is not made on the assumption that #1210 will provide the host.
- Wrong or missing in the 1264 body:
  1. "Prefer extending the coordinator sweep or the periodic processes proposed in #757 or #1210" is inaccurate: the sweep is read-only and cannot be "extended" to type (contract line 215); the built periodic process is the ask net, not something proposed; #757 and #1210 are proposed, unbuilt, and #1210 is #757's sub-issue.
  2. The Related Issues line for #1210 ("context only") should say it constrains the host and is the intended future home; and #757's line should note that #1210 is its child and that #757 stays open waiting for it.
  3. Components Affected omits `src/superclaude/cli/asks/net.py` and `relay.py` (the only built periodic process) and the contract's line-215 sentence that the sweep never types or detects API errors.
  4. "Allowed files" omit `src/superclaude/cli/asks/**` and `src/superclaude/cli/sweep/**`, so most host options would hit the "stop and ask" clause. State this in the body so the stop is expected.
  5. "Deterministic, model-free" is in tension with the ask net host, whose job starts a sonnet agent; only its precheck is model-free.
  6. #1211 (merged) is not listed; it is the 757 change that made `latest.json` in place and put ask coverage in the sweep JSON. Context only.
  7. 1264 does not say that 1210's engine is meant to own "read budgets and timeouts (including every terminal read)" and the wake send. A detector that reads screens would use that function. Context only.

## Suggested edits to the 1264 body (exact text)

Edit 1. In "## Proposed Solution", replace the sentence "Prefer extending the coordinator sweep or the periodic processes proposed in #757 or #1210 rather than creating a new process." with:

> Prefer an existing periodic process over a new one, but note that none may type into a session today. The built one is the ask net (`ironclaude-ask-net`, an Orca automation every 5 minutes with a model-free precheck), whose prompt says "never answer, type into, restart or close a worker"; the coordinator sweep and the observer are read-only. #757 (outside-session sweep) and #1210 (Sweep Engine, a sub-issue of #757) are proposed and unbuilt, so this issue must not wait for them. Keep the detector and its send step separate from the read-only code so either can later become a module of the #1210 engine.

Edit 2. In "## Components Affected", add after the `adapter.py` line:

> - VERIFIED: `src/superclaude/core/WORKER-CONTRACT.md:215` states that the API-error continuation is "for the in-session coordinator" and that "the read-only observer and model-free sweep never type, detect this state themselves or acquire a send verb". `src/superclaude/cli/asks/net.py:17-26` defines the only built periodic host (every 5 minutes; a model-free precheck, then a sonnet agent forbidden to type). `src/superclaude/cli/sweep/probes.py:61-86` (`ALLOWED_ORCA`) holds no terminal read or send.

Edit 3. In "## Related Issues/PRs", replace the #757 and #1210 lines with:

> - #757 (OPEN) — context only: proposed outside-session coordinator sweep; parent of #1210; stays open until the engine exists (its 2026-12-05 closeout comment).
> - #1210 (OPEN, VERIFIED: no code, plan, PR or comments; a sub-issue of #757) — proposed Sweep Engine: one engine owns schedule, locks, state, read budgets and timeouts (including every terminal read) and the one wake send; modules (the sweep, the ask net, a planned change watcher) own read-only gather, ingest, process and output. It does not say how a module is added, how often it runs, or whether a module may type into a session. This issue is a candidate later module and adds that case; it does not depend on #1210. Raise the typing question on #1210 before any engine work starts.
> - #1211 (MERGED) — context only: #757's `latest.json` in-place write and ask coverage in the sweep JSON.

Edit 4. In "## Fix approach", add to "Allowed files" the sentence:

> The host options named in Step 1 may need `src/superclaude/cli/asks/**` or `src/superclaude/cli/sweep/**`, which are outside this list; that is a stop-and-ask point, not an assumption.

Edit 5. In "Step 1", append:

> Candidate hosts, each with its limit: (a) the ask net precheck (model-free and already every 5 minutes, but documented read-only and it covers worker terminals only); (b) a new model-free step beside the ask net, with its own allowlist and test; (c) a #1210 module (not available yet). The coordinator sweep and observer are not candidates for the send step. Ask the owner before choosing (b) or (c), and ask whether the engine, not the module, should own sends.

Edit 6. In "## Out of Scope", append:

> Building or designing the Sweep Engine (#1210) or the outside-session sweep (#757).
