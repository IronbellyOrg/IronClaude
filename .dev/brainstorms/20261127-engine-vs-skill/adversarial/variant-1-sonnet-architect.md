# Position paper (architect): build Decide inside the Review Panel engine (Option I)

Author persona: architect. Position: Option I, Decide is a `decide` lens and module of the shared review core in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/review/`, exposed as `superclaude review decide ...`. Date 2026-11-27. Source question: `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-engine-vs-skill/source.md`. Claims not checked against code or a file are marked UNVERIFIED. No Opus model is used anywhere in this paper's design.

## 1. The case for Option S, stated at its strongest
Option S (a skill, `sc-decide-protocol`, that calls the engine as a service) has real strengths, and Option I must beat them, not wave them away.

- **The engine is unfinished.** GitHub issue 520 (Centralized Review Panel) and issue 549 (Review-Panel Merged Efforts) are open and unassigned. The research report's target architecture ("one shared core, thin per-use-case modules") is a target, and no research file shows it built (report lines 2880 to 2975). The reflect shadow-mode Stage 2 exit gate failed on 2026-11-13, with 13 of 20 runs. Building on a moving base is a risk.
- **The reuse is thin.** Of 14 Decide components audited (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261127-decide-pipeline/adversarial/debate/reuse-audit.md`), 2 can be reused by import today, 5 can only be mirrored or extracted, 1 reuses an agent with a new rubric, and 7 are new. The audit's own advice was "minimum coupling": import one function, copy shapes, lift one function.
- **The engine's shapes do not fit.** The run manifest stage list is a fixed 9-name tuple (`STATES`, frozen to published, `manifest.py` lines 39 to 49). The lens list is a closed tuple, `LENSES = ("spec", "reflect-pre", "reflect-post")` (`findings_v2.py` line 36). `verify-citations` reads findings-v2 cards and is advisory only (`verify_cmd.py`).
- **Isolation.** A skill folder cannot break spec review or reflect. Engine edits can.
- **Speed and independence.** A skill ships with its agents, rubric and scripts in one folder and needs no engine release.

Where S is weakest: its isolation is real but buys little. The 7 new components cost the same in both options. What S saves is the engine edits, and what it pays for that is copies of the 5 mirrored pieces, its own model dispatch, and a second install surface. The rest of this paper argues those costs exceed the edits.



## 2. Architecture and public interface of Option I
**Where things live.**
- Code: a new module `src/superclaude/cli/review/decide_cmd.py` (the click command group) plus a folder `src/superclaude/cli/review/decide/` holding the checks, card schema, authority labels, legend parser, pack checker, dependency graph and renderer. The review group already loads subcommand modules from a name list and skips a missing one (`review/__init__.py` lines 19 to 38), so registering Decide is a one-word edit to that list.
- Data: per-run files in the caller's output directory (`cards/<id>.json`, `claims.json`, `edges.json`, `models.jsonl`, `pack.md`, as in sections 2 to 4 of the merged requirements). Default rubric and profile data ship inside the package, next to `data/review-tiers.default.json`.
- Agents: `decide-collector`, `decide-advocate`, `decide-judge`, `decide-grader` and `decide-reader` stay as ordinary agent files in `src/superclaude/agents/`, with alias-only frontmatter.
- Command: `/sc:decide` is a short command file that starts the runner and tells it to call the subcommands below. The runner is the Claude session that launches agents; the CLI cannot launch them (section 9 names this as a limit).

**Public interface (proposed, nothing built).**

| Subcommand | Does | Output |
|---|---|---|
| `superclaude review decide intake` | Rejects input that carries a pick or a verdict | JSON on stdout |
| `... decide evidence` | Re-fetches every quotation from its snapshot, hard fail | `checks.json` |
| `... decide claims`, `deps`, `legend` | Extract claims, validate dependency edges, check the quoted legend | JSON |
| `... decide pack` | Structure, authority labels, coverage, answer-line rules | JSON |
| `... decide blind-score` | Computes the blind-reader verdict from grader JSON lines | verdict in `checks.json` |
| `... decide render` | Renders `pack.md` and the chat view from the card JSON | files |
| `... decide contract` | Prints the schema versions this build reads and writes | JSON |

Every JSON file carries a schema string in the engine's existing style (`review-panel-manifest/1`, `review-ledger/1`, `review-precheck/1`), for example `review-decide-card/1`. Proposed exit codes: 0 pass, 1 check failed, 2 usage error. Whether the existing review commands all use the same codes was not checked (UNVERIFIED); Decide would document its own.



## 3. How a skill, an agent and a person call Decide, and what breaks when things change
The strongest argument for Option I is that one command line is a contract every kind of caller can use with no setup.

- **Another skill.** Its protocol text says "run `superclaude review decide pack --cards <dir>` and read the JSON". It relies on the exit code and the schema string. Reflect's shadow steps already call `panel resolve`, `cluster` and `verify-citations` this way (reuse audit, citing `SKILL.md` lines 338 to 349). Calling an Option S skill instead means invoking it by name or by script path, and a path under `~/.claude/skills/` is installed state that another project may not have.
- **An agent, including a sub-agent started by an agent call.** A sub-agent starts with a fresh context and does not inherit the parent's loaded skill. With Option I it needs a shell tool and one command. With Option S it must load the skill first. Many agents in this session have neither (`reflect-reviewer` has Read, Grep and Glob only); for those the parent runs the command and passes the result in, under either option. Whether every sub-agent here can invoke the Skill tool is UNVERIFIED.
- **A human.** Types `/sc:decide ...`, or runs `superclaude review decide pack --cards <dir>` directly, for example in a pre-commit hook. A script-only check works with no Claude session at all, which a skill does not.

**Versioning.** Decide's checks and the engine ship in one Python package version, so a caller never gets a new `decide` subcommand paired with an old resolver. Each file's schema string gives its own contract a version: additive fields keep `/1`; a breaking change becomes `/2`, and `decide contract` reports which versions the build reads, so a caller can fail early. Under Option S the installed skill (copied to `~/.claude/` by `superclaude install`) and the installed CLI (the `superclaude` command) update by different actions, so skew between them is possible (inferred from the two install paths in the source, not observed).

**What breaks when something changes.** A change to a `decide` output field breaks callers that read it, and the schema bump is the signal. A change to the resolver's output breaks Decide, and the tests that guard `panel resolve` today also guard Decide's use, because both run in one suite. In Option S the same change is caught only by Decide's own tests, if they exist.



## 4. Dependency on engine work, time to a first Decide, and the cost of waiting
**Option I does not wait for issues 520 or 549.** Verified: both are open and unassigned (source file). Their progress beyond that is UNVERIFIED here; I did not rely on the dependency assessment file. Decide needs three things from the engine, and each can be added without the unification landing:

1. A profile-declared stage list for the manifest. Today `manifest_cmd.py` builds its `--stage` choice from `mf.STATES[1:]`. The change is a stage list passed in, defaulting to the current 9 names, so existing output is unchanged.
2. A lens registry in place of the `LENSES` tuple (`findings_v2.py` line 144 tests membership in it). Default contents stay spec, reflect-pre, reflect-post; Decide adds `decide`.
3. A shared hard-fail quotation check lifted from `verify_cmd._check` (cites missing-file, out-of-range, quote-not-found), plus a per-card repair cap.

**What starts now, with zero engine edits except one word in the module list:** the 7 new components (lens data, debate, recording writer, pack checker, authority labels and legend parser, card rendering, dependency graph), the card schema, the 5 agent files and the fixtures. These cost the same in both options. They are most of the work, and they can be written, tested and run on the frozen issue 409 inputs before any engine edit merges.

**Time to a first working Decide.** No estimate of days was made (UNVERIFIED); I will not invent one. The honest comparison is structural: Option I adds three small default-preserving engine edits to the critical path of the engine-dependent steps only (manifest, citation check, repair cap). Everything else is parallel. A first Decide that uses its own stage list and its own quote check inside the Decide package, then switches to the shared versions when the engine edits land, is possible, and costs a one-line import change per piece.

**Cost of waiting.** If Decide is built as a skill now and moved later, section 8 shows the move costs more than starting in the package. If Decide waits for 520 and 549 to finish, it waits on work with no owner and a failed shadow gate. Neither wait is needed. The owner's alignment decisions for issue 409 are the live users of Decide; their cost of delay is UNVERIFIED.



## 5. Engine changes, ownership, coupling and divergence risk
**Who owns the engine edits.** The Decide build owns them, as part of the Decide issue. No other owner exists: 520 and 549 are unassigned. That is a risk, and also a freedom, since nobody is being blocked.

**Coupling to an unfinished engine.** Real, and bounded. Decide touches the engine at three named seams (stage list, lens registry, quote check) and imports one existing function (`panel.resolve`, audit component C2). If 520 and 549 later reshape those seams, Decide's adapter is a small file, and it is also the first consumer that proves the new seams work, which is the research report's own test of a shared core ("thin per-use-case modules").

**Divergence if Decide copies.** Option S keeps its own copies of the manifest shape, citation check, repair cap, claim schema and identity record (the 5 mirror or extract rows). Copies drift. The manifest already has a hash chain, an atomic save and resume (`manifest.py`); a second copy has to be kept equal to it by hand. The 4 engine defects the audit lists (D11 resolver re-admits a used model; D12 `validate_panel` runs with no profile rules; hashes are caller-supplied; telemetry has no writer) would each be fixed once in the engine and rediscovered in each copy. D11 is ignored for now by owner direction; it stays visible either way.

**Guard for engine regressions.** Each of the three edits ships with a test that the default output of the existing 9-state manifest and the three existing lenses is byte-identical before and after. Spec review and reflect run on the same code, so these tests are their protection.



## 6. Testing and the alias-policy test
**Alias-policy test.** `tests/skills/test_model_alias_policy.py` (line 83 per the audit) fails any agent, skill or command frontmatter that is not `opus`, `sonnet`, `haiku` or `inherit`, with three `issue-worker` exceptions, and it reads `src/superclaude` only. The `decide-*` agent files sit in `src/superclaude/agents/` under either option, so the test covers them with no change. Option I adds one rule that Option S cannot enforce as cheaply: the role-to-model map lives in package data, not agent files, so a named model id never enters a frontmatter and the test stays green.

**Ordinary tests.** Decide's code is Python under the package, run with `uv run pytest tests/review/decide/` (proposed path). Three kinds:
- **Exemplar replay.** The accepted decision pack (`.../issues/409/alignment-review-20261127/handoff/03-EXEMPLAR-decision-pack.md`) is turned into frozen card JSON. `decide pack` and `decide claims` must pass it. The counterexample file (`04-COUNTEREXAMPLE-original-summary.md`) must fail it with named reasons. The live run on issue 409 reads GitHub and cannot be an automatic test; the merged requirements already make a manual replay a gate before release.
- **Mutation tests.** The test copies a passing card, breaks one thing (delete a quotation, change an authority label to an owner label with no owner route, drop the do-nothing option, add a card with an unexplained code), and asserts the exact check fails. One mutation per rule in the checks.
- **Engine regression.** The byte-identical tests in section 5.

Under Option S the same tests work, but the scripts live in a skill folder, outside the package's import path, so the tests reach them by file path.



## 7. Model configuration and evals across tiers
The model-alias evaluation (`.../20261127-decide-pipeline/model-alias-risk-evaluation.md`) reaches a conclusion that favors Option I: its fact 8 says the engine's tier file admits "dispatch mechanism per model not defined yet", with an empty `launch` map for the gateway (checked: `data/review-tiers.default.json` lines 31 to 34; a different environment's `launch` map at line 40 lists four aliases). It states this gap "belongs inside the Decide module work and not beside it".

- **Production.** Agent files stay alias-only (`sonnet`, `haiku`). The role-to-model map sits in a `decide` profile in package data and is resolved at dispatch by the engine. Under Option S the resolver is still called, but the role map and the dispatch code live in skill scripts, outside the engine's tier file.
- **Evals.** 13 distinct models are reachable in Tiers 1 to 4 (that file's fact 1). The Agent-call `model` parameter takes aliases only, and a named model id is not a pin: the proxy can fall back within the tier. So an eval needs generated agent files with a full id written outside `src`, or one `claude -p --model <id>` process per role. Both are UNVERIFIED for Decide and need a pilot. The served model is logged by the proxy (`RESPONSE backend served model=`), so a run can be marked INVALID when served differs from requested.
- **Staging.** One role at a time against a baseline is 61 runs, 1,830 calls per repeat (the evaluation's arithmetic: 1 + 5 x 12 runs, 30 calls each). The pilot is the judge role across 13 models, 3 repeats, 39 runs. The owner's access to Tiers 2b, 3 and 4 is UNVERIFIED.
- **Why inside.** Filling the `launch` map and writing the requested, launched and served record (telemetry has no writer today) fixes the gap for every engine consumer, not only for Decide. In a skill those become private scripts that spec review and reflect cannot use.



## 8. Migration cost if the other option wins later
**I to S later.** Cheap. The public interface is the `superclaude review decide` command line. A skill that wraps it needs only the protocol text. The code does not move, and callers do not change.

**S to I later.** Dearer, and it breaks callers. Other skills and agents will have learned Decide by a script path such as `~/.claude/skills/sc-decide-protocol/scripts/decide_check.py` and by the skill name. Moving the code into the package means moving the scripts, rewriting their imports, re-pointing every caller, and keeping the old path alive for a release. The five copied engine pieces must be reconciled with the originals at that moment, after they have drifted. The owner's current direction is already Option I, so under S that bill is the expected outcome, not a remote one.

**Maintainability.** One package, one test suite, one release train. The cost is that a Decide hot fix waits for a package release, and that engine maintainers now review Decide changes in `review/decide/`. A folder boundary and a code-owners rule (proposed) limit that.



## 9. Failure modes, weakness, recommendation
**Failure modes of Option I.**
1. An engine edit changes spec review or reflect output. Control: the byte-identical default tests (section 5).
2. 520 or 549 later reshape the manifest or lens seams in a way that conflicts. Control: Decide's adapter file is the only place that knows the seams; the contract test in `decide contract`.
3. Decide releases are tied to package releases. Control: the folder boundary; hot fixes to data (rubric, profile) ship as data.
4. Engine maintainers have no time to review. Control: the three edits are small and default-preserving; if they stall, Decide's own stage list and quote check run inside `review/decide/` until they merge.
5. The CLI cannot launch agents, so the "engine module" is half an engine: the runner prose still lives in the command file. This is the real limit of "thin callers". It means Option I is a hybrid, with deterministic code in the package and orchestration text in `/sc:decide`.

**My paper's main weakness.** It asks for edits to shared engine code that has no named owner and whose unification target is unbuilt, with a failed shadow gate behind it. If those three edits cannot be reviewed, Option I loses its main advantage. **Cheapest control:** the first Decide pull request touches no engine file except the module list, keeps its own stage list and quote check, and each later engine edit is its own small pull request guarded by the byte-identical test. Then Decide ships whether or not the engine edits merge.

**Recommendation: Option I, confidence 62 percent.** The 7 new components and the 5 agent files are written the same way in both options, so the choice is about 5 mirrored pieces, model dispatch and the interface. On those, the package gives one version, one test suite, one resolver and a command-line contract that any skill, agent or person can call.

**Evidence that would flip it to Option S:**
- The dependency assessment for 520 and 549 shows they will replace the manifest or lens seams within the first Decide build (UNVERIFIED today).
- A spike shows the stage-list change touches more than the manifest init, advance, validate and resume paths and the CLI choice list, so it is not a small edit.
- No engine maintainer will review three small edits in a week.
- A pilot shows sub-agents cannot run the `superclaude` command in this environment, which would remove the CLI's advantage over a skill for agents.
- The owner reverses the direction that Decide is an engine module.

