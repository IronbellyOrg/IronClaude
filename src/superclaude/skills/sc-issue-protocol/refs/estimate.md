# Estimate definitions and constants

Loaded by the estimate job of claim Wave 4 and read by the scripts that apply the reference table. It is the one place that defines "subsystem", complexity and the time basis; the estimate job and the lookup scripts follow these definitions, and no other ref, worker or agent file restates them. The accuracy worker's own `Complexity:` line follows the rubric of `refs/claim.md`, and since the switch the lookup script replaces it when it can (see Phases).

Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter. (This file spawns nothing; the rule is repeated here so every ref carries it.)

## Definitions

Each defining paragraph below starts with the word `Definition:` and the term it defines. A test reads these paragraphs and fails when another ref or an agent file repeats one of their sentences.

Definition: subsystem. A subsystem is one entry of the subsystem registry of the repository a claim runs in. An entry has a name, a one-line capability, a boundary (the contract or the persistent state the entry owns) and a non-empty list of path prefixes. The registry also has an ignore list of path prefixes that never count, and a list of restates links; a restates link names a document prefix, the entry that document belongs to and the listed sources whose content the document restates. The registry lives in the repository the claim runs in, at the registry path of the constants block, and never in the skill folder. A repository without a valid registry gets today's behaviour, with the basis `no subsystem registry for <repo>`. The capability of an entry is judged once, when the entry is added in a reviewed change, and never on each claim.

Definition: subsystem: path mapping. A changed path, predicted or merged, is mapped by the lookup script and never by a worker. The ignore list is applied first and drops every path under it. Each remaining path maps to the entry with the longest matching prefix, so a source, its test, its sync copy, its plugin mirror and a document that restates only it map to the entry that lists their prefixes. A path that matches no prefix is listed as `unmapped:<top folder>`, where the top folder is the first segment of the path, and it adds no entry.

Definition: subsystem: count. The subsystem count of a change is the number of distinct entries that its mapped paths reach. A source, its test, its sync copy and its mirror count 1 together, and two entries that share one folder count 2. A path of a restates link counts 0 only when the same change also touches a source that the link lists, and counts 1 otherwise.

Definition: complexity. The complexity word of a change is structural: it is `complex` when the change maps to two or more registry entries or carries the security flag or the data-migration flag, and `not-complex` otherwise. Hours never decide it. The lookup script computes the word from the predicted paths and the flags, the agent is not trusted for it, and no output field of a worker or an agent supplies the word or a subsystem id. A verified scope with zero predicted paths gives `not-complex` with the basis `no predicted paths`, while a failed scope discovery is a failure and never gives `not-complex`.

Definition: complexity: recorded word. The recorded Complexity word is a separate field, the `Complexity:` line of the issue summary and the Complexity issue field, and it is written by the accuracy worker or the person who files the issue. No class key of the lookup reads it, and the table keeps the classes keyed by it only as evidence beside the structural classes.

Definition: time basis. The hours of the reference table and of the estimate mean working time, which is active time at the primary idle threshold T, and never elapsed time and never the sum of agent hours. T is the owner value `primary_idle_s` of the constants block, which Clay set on 3 Dec 2026, and the table still reports every idle threshold side by side.

Definition: time basis: working time. Working time is active time under the gap rule min(gap, T): each gap between two consecutive events of an issue adds at most T seconds, so a gap longer than T adds exactly T. Overlapping sessions of one issue count their union, and the sum of their times is reported apart as agent hours. The clock starts at the earliest of the claim comment, the first commit of the linked pull request, the first attributed session event and the watcher and worker events where a source exists, and the order of that list only breaks ties.

Definition: time basis: elapsed time. Elapsed time runs from the clock start to a clock end, and it is shown beside working time as an upper bound, never in its place. The clock end is the merge of the last linked pull request or the close time of the issue, and the choice between the two is the owner value `clock_end`, which Clay set on 3 Dec 2026. An issue with no linked merged pull request forms its own population.

Definition: time basis: overhead. Overhead is time that is not working time, and it is kept in three components that are never added together and never folded into working time: human wait, which is time spent waiting for a human reply (a long gap that follows an assistant event and ends at a user event), interruption, which is a gap longer than the interruption bound, and downtime, which is the time between two different sessions. The interruption bound is an owner value held in the evidence policy of the repository, and it is not chosen here. Other idle time is none of the three and is not added, and overhead exists only for records with complete transcript coverage.

Definition: time basis: standard allowance. The standard allowance is what a projection adds to the working time of a class to allow for human wait, interruption and downtime, and it is added only at projection time, one amount for each component and never merged into one hidden figure. Its form is the owner value `allowance_form` of the constants block, one of `share_per_component` (a share of working time for each component), `fixed_hours_per_day_per_component` (fixed hours per day for each component) or `total_share` (one share of working time for the three together), and its value is the owner value `allowance` in that form: an object with the keys `human_wait`, `interruption` and `downtime` for the first two forms, and one number for `total_share`. While either value is `null` no allowance is added, and the basis says `allowance not set`. Clay set the form `total_share` with the value 0 on 3 Dec 2026, because the gap rule already counts each wait for a human up to T, so a projection adds nothing and the basis says `allowance total_share 0`.

## Summary lines

The accuracy worker writes `issue-summary.md` from its template. The estimate job adds only the lines and the section that the table below gives to the lookup script. The lookup script is the only writer of these new lines, so one place enforces who owns each line. The `spec-route:` line depends on complexity. The accuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises that line to `brainstorm` in the same write, unless the line already says `brainstorm`, and keeps the worker's text on the line, because every Complex issue goes to brainstorm. It never writes `design`, and it leaves the line alone in every other case.

| Line | Phase 1 (shadow, before the switch) | Phase 2 (switch) | Phase 3 (adopted, live) |
|---|---|---|---|
| `- Type:` | accuracy worker | accuracy worker | accuracy worker |
| `- Complexity:` | accuracy worker (today's rubric) | lookup script | lookup script |
| `- Effort estimate: N hours` | accuracy worker (today's number) | lookup script, equal to `Total:` | lookup script: the class p50, else a coarser key, else `Total:` |
| `- spec-route:` | accuracy worker | accuracy worker; the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` | same |
| `- Estimate basis:` | lookup script, not read by any rule | lookup script, not read by any rule | lookup script |
| `## Effort breakdown` section (its heading says "worker estimate, not measured", and in phase 1 also that no rule uses it) | lookup script, written from the estimate agent's output | same, without the words about no rule using it | same |

The headline line is always `- Effort estimate: <number> hours`. The output of the lookup script carries `headline_hours` and the script refuses to print anything else on that line.

`Estimate basis:` takes one of these forms:

- `reference class <key> (n=<n>, p50 <h>, range <lo>-<hi> h, snapshot <date> <short sha>)`
- `thin evidence (class <key>, n=<n>[, observed <min>-<max> h], snapshot <date> <short sha>)`
- `no records for class <key>`
- `no adopted reference class: worker breakdown total`
- `no subsystem registry for <repo>`
- `no table: <cause>`, where `<cause>` is `missing`, `invalid`, `unsupported schema`, `registry changed since table <date>`, `definitions changed since table <date>` or `repository not covered`
- `estimate job: <failure cause>`
- `no predicted paths`

A class with fewer records than the floor is thin and shows no median and no quantile: the basis shows n alone at n of 1 or 2, n with the observed minimum and maximum at n of 3 or more, and `no records for class <key>` at n of 0; with the floor `null` every class is thin. When an owner value that the lookup needs is `null`, the basis names it, and it states the allowance state.

The breakdown lines keep a fixed grammar so a test can parse them: `- <id> | <kind> | <hours> hours | <predicted paths, comma separated> | <text>` for each piece, then `- Total: <hours> hours`. `<id>` is the registry entry name assigned by the script, never by the worker, and `Total:` is the exact sum of the pieces and is never scaled.

## Phases

Phase 3, adoption, is live from the adoption commit, which set the `phase` key to 3 and rebuilt the reference table with the adopted arm named in its header (`adopted_arm`). Phase 2, the switch, came first: Issue 772 merged on 3 Dec 2026, Clay's decisions of 3 Dec 2026 set the owner values and stand as his approval of the switch, and the before-and-after table of launch levels and chains is in the description of the pull request that carries the switch. Clay also decided on 3 Dec 2026 that no earlier estimator exists, so the class figure has nothing to beat: the acceptance rule of the proposal (its margin, confusion cap and minimum coverage) does not apply, no back-test gate is built, and adoption does not wait for prospective shadow records. A claim still computes, records and reports an estimate. The lookup script now writes the headline line `- Effort estimate: N hours` as the class p50, the median of active hours at the primary idle threshold, of the exact class when it reaches the floor, else of the coarser key (all issue types with the same structural word) when that reaches the floor, else as the breakdown `Total:`. When the headline falls back to the `Total:` after a class was looked up (no level reaches the floor, or the `adopted_arm` of the table header is null), the `Estimate basis:` line starts with `no adopted reference class: worker breakdown total`. When no class is looked up (no table, no subsystem registry, no predicted paths), the headline is the `Total:` and the basis keeps its own form. The `Complexity:` line is set as in phase 2: `complex` for a complex change, else `simple` when the `Total:` is at most `band_simple_medium_h` and `medium` above it. A line the estimate cannot set keeps the value the accuracy worker wrote by the rubric of `refs/claim.md`: both lines when the estimate job fails, and the `Complexity:` line when there is no structural word. The `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm`, with the worker's text kept on the line, when it sets the `Complexity:` line to `complex` (see Summary lines). The status document `estimator-status.md` in the evidence folder of the repository records these decisions and lists what is built and the owner values. The `phase` key of the constants block changed only in the switch commit, to 2, and in the adoption commit, to 3.

The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. When neither `--pipeline` nor `--prepare` is given, the launch level rule of `refs/claim.md` uses their value only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16; for every other claim the hours change the level only when they cannot be read, which gives `worktree`.

## Shadow records

A shadow record is plain JSON, one per run, and it is never edited. Each claim run writes its record as `result.json` in the folder of that run, and the collect command of the `superclaude estimate` group copies the records into the shadow folder of the estimation folder of the repository. That folder is ignored by git until Clay decides whether shadow records are tracked. A record notes `isolation: instruction-only` when the guard hook did not run, for example in a plugin install or in an untrusted project folder, which the claim sees when the run folder has no `guard.log` written by the guard hook, and otherwise `isolation: guarded`. The claim does not read the agent's output of a run without that log: the record then holds the failure basis only. The estimator runs only from a copy whose guard hook is sure to run: the user-level agent file (`~/.claude/agents/issue-estimator.md`, where the hook runs without the workspace trust step), or a project copy that is byte-identical to the user-level file or, in a checkout of this project, to the shipped source copy of the agent (the mirror of a trusted checkout). The copy must also declare the guard: only the tools Read, Grep, Glob and Write, the guard hook as a `PreToolUse` hook on those four, and no front matter key that grants more (`permissionMode`, `mcpServers`, `skills`). A record and the estimate block name the copy that ran (`agent_copy` of the record, `; agent copy: user-level` or `; agent copy: project, identical to a vetted copy` at the end of the basis line). When only a plugin copy exists, when the project copy differs from the user-level file and the shipped source and would be used, or when the copy does not declare the guard, the claim does not run the estimator and the estimate block records the reason as its basis. A run noted `instruction-only` is excluded from the primary evaluation, because a record made without the guard is not comparable.

## Constants

The fenced block below is the only machine-read part of this file. It is valid JSON, and every owner value in it is set by Clay: no build and no claim chooses one, and Clay changes one by editing the block, with no code change.

```json
{
  "estimate_constants": {
    "phase": 3,
    "floor": 3,
    "registry_path": ".dev/estimation/subsystems.json",
    "table_path": "data/estimate-table.json",
    "primary_idle_s": 900,
    "clock_end": "merge",
    "band_simple_medium_h": 4,
    "range_quantiles": ["p25", "p75"],
    "allowance_form": "total_share",
    "allowance": 0
  }
}
```

| Key | Meaning | Set by |
|---|---|---|
| `phase` | `1`, `2` or `3`, as described under Phases | a reviewed commit |
| `floor` | the fewest records a class needs to be shown with a median; `null` means every class is thin | Clay, set 3 Dec 2026 |
| `registry_path` | the path of the subsystem registry, relative to the root of the repository a claim runs in | fixed |
| `table_path` | the path of the reference table, relative to the folder of this skill | fixed |
| `primary_idle_s` | the idle threshold T in seconds, as defined under time basis | Clay, set 3 Dec 2026 |
| `clock_end` | `merge` or `close`, as defined under time basis | Clay, set 3 Dec 2026 |
| `band_simple_medium_h` | the simple versus medium band on the breakdown `Total:`, in hours; while it is `null` the simple and medium bands stay as `refs/claim.md` has them | Clay, set 3 Dec 2026 |
| `range_quantiles` | the quantiles that make the range of a class; `null` means no range and no `Estimate check:` line | Clay, set 3 Dec 2026 |
| `allowance_form` | the form of the standard allowance, as defined under time basis | Clay, set 3 Dec 2026 |
| `allowance` | the value of the standard allowance in that form | Clay, set 3 Dec 2026 |
