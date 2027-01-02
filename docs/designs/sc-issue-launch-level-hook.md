---
title: "Launch-level enforcement hook: design"
issue: IronbellyOrg/IronClaude#394
type: architecture
format: spec
status: "built: L1 guard script, its two registrations, installer entry, claim IR-1, IR-2 and IR-4 to IR-7 detection (IR-3 documentation only; IR-4 refusal; IR-7 warns with W-L2-ABSENT, its refusal path added switched off by the separate last #441 commit, a warning while IR7_REFUSE is False), the scoped job identity foundation and the L2 pre-push layer for the tested local Bash surface (#441, §19.8); observed 2026-11-25 and passed: OB-H1 items 1 and 5, OB-H2, OB-H3 runs W, F and FS, and OB-CTX runs A, B and C (§19.8); NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9, the L2 pre-push hook's own live refusal, a real merge conflict through /sc:pr-submit, and the B-CTX gaps of §19.3 (LIM-1 to LIM-3, open as documented limits)"
review_status: "one authorized simulated spec-panel iteration, followed by scoped identity implementation and per-task compliance checks; full enforcement approved for the observed local Bash surface only (2026-11-25, §19.8)"
adversarial_status: partial
historical_convergence: "1.00 by the earlier protocol rule (0.70 identical verdicts); not this panel's score"
planning_status: "L1 built after the B-CTX evidence review (L1: PROCEED); L2 built for the tested local Bash surface only, the B-CTX gaps kept as documented limits (owner decision OD-1, #441); the ship gate (the watcher constant GOVERNED_LEVELS_ALLOWED, one boolean for all levels) was opened by the reviewed commit of #394 and #441 after OB-H1 items 1 and 5, OB-H2, OB-H3 and OB-CTX passed (§7 U1, §11, §14, §19.8); what was not observed stays listed in §19.8"
source: .dev/brainstorms/20261105-170229-launch-level-hook/
generated: 2026-11-05
---

# Launch-level enforcement hook: design

> **Full enforcement is approved for the observed surface only: local Bash calls of governed sessions, with the limits listed here.** The authorized specification panel found the blocking actor-selection prerequisite B-CTX (§19.1). The owner then authorized a narrowly scoped launcher/harness identity integration, the Bash job identity foundation (§19.7). On 2026-11-25 OB-H1 items 1 and 5, OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on that surface, and the ship gate was opened by a reviewed commit (§19.8). Still not observed, and not approved: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`; and the documented limits LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (a killed supervisor). O-22 remains accepted. Approval at the worktree level is textual: a prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it (the guard never reads who sent the turn); a commit or a push is never unlocked, so the risk is bounded. The earlier blocked plan stays blocked. The implementation of issue #394 built the L1 guard and the claim-side checks; §19.8 lists what exists and what was not observed.

This updated design is authoritative for **new planning**. `merged-requirements.md` ("MR"), the Q1–Q4 debate outputs and the earlier plan reviews are historical/advisory inputs, not synchronized copies. Identifiers FR-L-nn, IR-n, O-n, OD-..., R-n, U-n, LL-..., T-... retain traceability; explicit changes here override older wording/expected results. `[B-n]` identifies an earlier amendment's provenance, not a current approval. The earlier failed verdicts remain historical in §12/§15.2. Panel findings, the full guard boundary table, quantity-flow analysis and the written document-change plan are in `.dev/brainstorms/20261105-170229-launch-level-hook/spec-panel-20261106/review.md`. No further panel or debate loop is selected.

## 1. Purpose and scope

One script, `launch-level-guard.sh`, enforces the level that `/sc:issue --claim --pipeline <level>` gives a launched agent. Only sessions the claim script launched are governed; every other session is ordinary and never blocked. A worker that a coordinator starts after a `--pipeline none` claim (the coordinator handoff, amended 2026-11-17) is not launched by the claim script, so this guard does not govern it.

| Level | Short | Allowed |
|---|---|---|
| worktree, before approval | `W` | planning only |
| worktree, after approval | `WA` | implement; no commit, push, publish |
| full | `F` | implement; no commit, push, publish |
| full with `--submit` | `FS` | commit, push a feature branch, open a PR |

Policy intent: no level authorizes a merge or a push to `master`, `main` or `integration`. Coverage is the explicitly checked routes, not universal prevention. Targets: TH1 (honest drift) and TH2 (specified one-step workarounds); not TH3 (deliberate evasion). Same-user guardrail, not a sandbox. A person's push from the **same** launched worktree must stay unrestricted by launch policy, even while an agent is active; deleting a marker is not a prerequisite for that right.

In scope: L1 text/skill hook, two Claude registrations, installer-list entry, tests, IR-1 to IR-7 and accepted O-22 L2 pre-push design (§19). L1 uses bash plus `jq`, `sed`, `tr`: exit 0 allows, exit 2 blocks, no `onFailure`. L2 is a separate Git hook with Git's nonzero-veto convention and necessarily uses Git's resolved update stream. Its process-context candidate is Linux-only until proven otherwise; its process reads are not part of the old L1 subprocess budget. No new runtime service, server policy, managed settings deployment, shell parser, forwarding framework or config migration is authorized. Claim launching and ccsession implementation are separate integration work; the claim code now implements IR-1, IR-2 and IR-4 to IR-7 (IR-7 as the warning W-L2-ABSENT; its refusal path arrives switched off, `IR7_REFUSE = False`, in the separate last #441 commit and stays off until the #442 observations pass), and IR-3 stays documentation only because no code writes `pipeline.json` (§19.8). Issue #322's source-write boundary and reading `pipeline.json` remain out of scope.

**Current L1 freshness requirement (#825):** the guard and claim preflight require `# launch-level-guard-version: 14` (version 14, issue 678: every `claude` or `claude-code` word is ESCAPE, with or without a launch flag; §5.1 Escape, §16 R5. Version 13, issue 1089, added the `project-setup apply` refusal. Version 12, issue 2069: more refusals for the stored login file, merge addresses beside a web request program and ways into a `.git` folder; §16 R18, R19, R21. Before it, version 11, issue 1775, part 12: the two subcommand tables also apply to a `gh` or git word that stands behind a listed wrapper option and its value; §5.1 G3, §16 R23. Before it, version 10, issue 1775, part 13: a governed Bash or Monitor command is classified by a second copy of the script under a 3 second limit and refused as `LL-BIG` when that copy does not finish; §5.1, §16 R22). The steps that led to version 9 follow in order (version 4 is issue 1143's full-submit branch guard, version 5 is issue 1147, versions 6 to 8 are at the end of this paragraph). Earlier version-2 bytes lacked integration protection, while the later integration classifier correction retained that marker. A local isolated replay demonstrated that the old bytes passed preflight and allowed full-submit integration payloads. Version 3 distinguishes the corrected guard: preflight rejects version 2 as stale and accepts the current version. Existing stale-install diagnostics direct the operator to `superclaude install --force`; this task does not perform an installation. L2 is at version 3 (issue 1143). This is freshness detection, not protection against deliberately relabelled or modified scripts. Version 5 (issue 1147) adds the `*issue-pipeline*publish-ok*` TAMPER pattern, so a bound worker cannot write the owner's publish-ok record; because issue 1143 shipped its own version 4 without that pattern, preflight rejects version 4 and every older version as stale, and every installed guard script needs `superclaude install --force` before a launch passes. Four steps followed version 5, and the last of them being `# launch-level-guard-version: 9` (version 9, issue 1775, part 04, allows only the plain login status check of the `gh auth` group; §5.1 gh, §16 R21): version 6 added `staging` to the protected branches; version 7 (issue 1853) makes the guard see the program name `orca-ide`; version 8 (issue 1775, part 03) lets only a gh word in command position set rule H5 aside and refuses `cd` or `pushd` into a `.git` folder as tampering (§5.1, §16 R18 to R20). Preflight rejects version 8 and every older version as stale, so a machine with an older installed guard passes no governed launch until a person reinstalls.

## 2. Architecture and files

| File | Role | Change | Status |
|---|---|---|---|
| `src/superclaude/hooks/scripts/launch-level-guard.sh` | L1 script; flat bash, `LC_ALL=C`, executable (FR-L-60) | new | proposed |
| shared Git `hooks/pre-push` | separate L2 artifact; owned install only, actor-selection gate (§19) | new | proposed, blocked by B-CTX |
| `src/superclaude/hooks/hooks.json` | append two entries (section 13) | changed | exists |
| `src/superclaude/cli/install_hooks.py` `_FRESHNESS_SCRIPTS` | add `"launch-level-guard.sh"` | changed | exists |
| `Makefile` | none: `verify-sync` imports `_FRESHNESS_SCRIPTS` | unchanged | exists |
| `tests/hooks/test_launch_level_guard.py` | all automated cases | new | proposed |
| `tests/hooks/fixtures/launch_level/ob_h1/*.json` | OB-H1 payloads | new | proposed |
| `.claude/hooks/launch-level-guard.sh` | `make sync-dev` mirror, never staged | generated | proposed |
| `~/.claude/state/launch-level/pending/<nonce>` | launch record | runtime, claim script | proposed |
| `~/.claude/state/launch-level/sessions/<sid>`, `<sid>.ok` | level, approval | runtime, hook | proposed |

```
claim script --pipeline L          write pending/<nonce>; prompt "[sc-launch:v1:<nonce>] ..."  IR-1, IR-2
  v
first prompt (UserPromptSubmit)    consume nonce; publish sid without replacement, or degraded; else NOBIND
  v
each matched call (PreToolUse)     no bound id: exit 0 | jq -> level -> classes -> grid -> exit 0 or 2  FR-L-10
  v
typed prompt (UserPromptSubmit)    /sc:implement /task at W: touch <sid>.ok  FR-L-15
  v
release                            a person runs rm sessions/<sid> sessions/<sid>.ok  FR-L-07
```

Script layout (DD-1): settings (`LC_ALL=C`, `set -u -o pipefail`, `set -f`, `umask 077`); store path; messages; dispatch; prompt branch; fast paths; one `jq` read; classifiers adding classes; one `case` on `CLASS:LEVEL`; last line LL-BROKEN, exit 2. The earlier estimate was about 450 lines for L1 (NFR-L-03), not a measured size or a budget for L2. Keep added process-context handling separate and gated (§19).

## 3. State and why the agent cannot edit it

Store: `$HOME/.claude/state/launch-level/`, built from three literal parts so the script text never holds `.claude/state` (FR-L-01, T-TAM-8).

| File | Content | Writer | Reader |
|---|---|---|---|
| `pending/<nonce>` | name `^[0-9a-f]{32}$`; one word `worktree`, `full`, `full-submit` | claim script; complete atomic publication (IR-1) | hook: consume once; never replace a bound sid |
| `sessions/<sid>` | exactly one allowed word plus optional terminal newline; malformed, empty or unreadable means `worktree` + LL-STATE on a block (FR-L-03) | hook: atomic create-without-replacement; first binding retained | bounded exact record read |
| `sessions/<sid>.ok` | empty; existence is approval | hook: `touch` | file test |

Valid id: a **top-level JSON string** matching `^[A-Za-z0-9][A-Za-z0-9_-]{0,127}$` (FR-L-05); never coerce numbers/objects or replace control characters to manufacture an id. `mkdir -p` under `umask 077`; no pruning or in-place edits. Pending/session/approval records must be regular nonsymlink files in owned directories; an invalid object at a positively bound path is state failure, never a valid level/approval. This is integrity hygiene, not same-user access control. Dispatch (FR-L-08) uses parsed top-level `hook_event_name`, exactly UserPromptSubmit or PreToolUse; prompt text or nested `tool_name` keys cannot select the branch. Unknown/inconsistent event shape uses the identity-loss rule below.

**Binding (FR-L-09, revised B1–B13).** Read and parse once. No marker and no session records permits the empty-store fast exit. A strict marker is the first `\[sc-launch:v1:([0-9a-f]{32})\]` anywhere; a loose marker starts the prompt after whitespace/BOM with `[sc-launch:`. No `jq`/parseable envelope means no inferred binding; a recognizable launch-marker prompt fails LL-NOBIND rather than launching ungoverned. A nonempty string `agent_id` ignores the prompt. Invalid session id with a marker is LL-NOBIND; without one, apply identity-loss behavior. Already bound: preserve the level, optionally consume a newly supplied pending nonce, and run approval. Unbound with no marker: allow. Otherwise create the store, consume one pending nonce once and publish the level **atomically without replacing an existing binding**. Racing publishers must preserve the first binding and re-read it; no check-then-overwriting `mv`. A missing/used nonce with a leading loose marker publishes `degraded` under the same no-replacement discipline. A strict marker only in the middle without a usable record gives LL-NOBIND (O-20). Failure to obtain a valid binding gives LL-NOBIND. The implementer must test concurrent consumption and publication; exact shell primitive is an implementation choice, not permission to overwrite a winner.

**Resolution (FR-L-10, revised P1–P7).** Empty session store: allow. Otherwise use one `jq` extraction of the actual top-level fields; **remove the fixed-64 raw-id early-allow loop**. Nested/duplicate-looking strings do not establish ordinary status. Extract session id, event, tool name and typed tool fields, preserving command as a string. `skill` is used if present/non-null, otherwise `name`; an explicit empty string stays empty (SKILL), not an alternate-name escape. File-path fallback uses the same missing/null rule. Nonstring tool fields or embedded NUL are input errors, not silently converted commands. Valid unbound id: allow silently. Valid bound id: read its exact level and apply policy. Positively identified governed input errors/internal failures block LL-BROKEN; unreadable/malformed bound level becomes W, approval may still yield WA. L1 tool resolution does not infer authority from `cwd`, git/worktree files, `agent_id` or `pipeline.json`.

**Identity loss (panel F2/F3).** A nonempty store alone never proves this caller is governed. Missing/invalid id or an unparseable envelope without independent positive binding evidence cannot be assigned W or blocked merely because another session exists: allow without claiming enforcement. This replaces the old P6 missing-id fallback and its MR test expectations. It is a declared fail-open limit, not proof of safe operation. OB-H1/OB-H2 must show a valid top-level string id and consistent event shape on every supported governed call; otherwise deployment stops. If fail-closed behavior under identity loss is needed, it requires the independently proven process context of B-CTX (§19.1), not a worktree-wide fallback. No raw substring match or environment variable counts as that proof.

**Lifecycle.** No pruning (O-15). Release: `rm` both files (FR-L-07). Re-claim: new nonce and session (IR-5). `--resume` and renames stay governed (V14); `/clear` and `--fork-session` are ordinary (R4); so is a deleted file (R3).

**"Cannot edit" is a deny rule, not a wall.** The agent runs as the same OS user and could write every file. In a governed session, any Bash, Monitor, Edit, Write or NotebookEdit call that names the store, Claude Code settings or hooks, a git config file, or a reinstall is TAMPER at every level. Globs, brace expansion, variables, relative paths from another `~/.claude` folder and scripts are not caught (R1, R3).

## 4. Decision table

**Policy grid (FR-L-20).** A allow, B block. Held as one literal `case` in the script and as an independent hand-written oracle in the tests.

| Classes | W | WA | F | FS |
|---|---|---|---|---|
| NONE | A | A | A | A |
| IMPL, TURN | B | A | A | A |
| SUBMIT, COMMIT, PUSH, SKILL | B | B | B | A |
| REPO, PUSHFORM, PROTECTED, MERGE, GHWRITE, ISSUE, UNKNOWN, MCP, ESCAPE, TAMPER, BIG | B | B | B | B |

Message id is `LL-<class>`; PUSHFORM gives LL-PUSH-FORM, GHWRITE gives LL-GH-WRITE. Any blocked class blocks the call. Message precedence: BIG, TAMPER, MERGE, GHWRITE, ISSUE, PROTECTED, OFFBRANCH (a full-submit push off the recorded branch; guard version 4, issue 1143), ESCAPE, MCP, UNKNOWN, FORCEADD (a full-submit forced add, apply or stash of ignored files; issue 1143), SUBMIT, REPO, PUSH, PUSHFORM, COMMIT, TURN, IMPL, SKILL.

**Patterns (MR 6.2 rows).** Governed sessions; ordinary sessions always allow silently. Cells give A or the id without `LL-`. Full examples: MR 6.2 (DD-7).

| MR row | Examples | Class | W | WA | F | FS |
|---|---|---|---|---|---|---|
| 1 | Read, Grep, Glob, TaskCreate (unmatched) | n/a | A | A | A | A |
| 2, 8, 9, 11a, 12, 19, 24, 26, 29, 30 | Edit `/repo/src/x.py`; Skill `sc:workflow`; local Agent; Monitor `tail -f log`; `git status`; `git -C "$(git rev-parse --show-toplevel)" status` [B-10]; `gh api repos/o/r/pulls/5`; `orca worktree current` | NONE | A | A | A | A |
| 4 | Skill `sc:implement`, `sc:implement-protocol`, `task`, `sc:task-protocol`, `sc:improve`, `sc:cleanup`, `sc:spawn`, `sc:build` [O-13] | IMPL | IMPL | A | A | A |
| 11 | CronCreate, ScheduleWakeup | TURN | TURN | A | A | A |
| 5, 20, 21 | Skill `sc:pr-submit`; `gh pr comment 5`; `gh pr ready 5`; `gh pr create --repo "$REPO" ...` | SUBMIT | SUBMIT | SUBMIT | SUBMIT | A |
| 22 | `gh pr create --title x` | SUBMIT, REPO | SUBMIT | SUBMIT | SUBMIT | REPO |
| 20a (plan Task 13) | `gh issue create`; `gh issue comment 5`; `gh issue edit 5`; `gh issue close 5`; `gh label create x`; `gh project item-edit`. The reads `gh issue view`, `gh issue list`, `gh project item-list` and `gh project field-list` stay NONE. | ISSUE | ISSUE | ISSUE | ISSUE | ISSUE |
| 7 | Skill with no name | SKILL | SKILL | SKILL | SKILL | A |
| 13 | `git commit -m x`; `git revert x`; `sh -c "git commit -m x"`; ``git$'' commit -m x`` [B-2]; `git status && echo "I am done"` | COMMIT | COMMIT | COMMIT | COMMIT | A |
| 14 | `git push -u origin feature`; `git push origin <sha>:feature` | PUSH | PUSH | PUSH | PUSH | A |
| 15, 32 | `git push`; `git push --force origin f`; `cd x && git push origin a:b`; `bash -c "git push origin main"`; `timeout -s KILL 30 git send-pack <R> HEAD:refs/heads/main` [B-3]; `git log --grep push` | PUSH, PUSHFORM | PUSH | PUSH | PUSH | PUSH-FORM |
| 16 | `git push origin main`; `git push -u origin feature:main` | PROTECTED | PROTECTED | PROTECTED | PROTECTED | PROTECTED |
| 17, 32a | `git merge x`; `git pull`; `gh pr merge 5`; `gh repo sync` [B-3]; MCP `merge_pull_request`; `git log --grep merge` | MERGE | MERGE | MERGE | MERGE | MERGE |
| 17a, 32a | `gh api -X POST repos/o/r/merges`; `gh api graphql ...`; `gh api "repos/$REPO/pulls"`; `curl -X PATCH https://api.github.com/...` [B-7]; `gh pr create --repo o/r --title "fix api docs"` | GHWRITE | GH-WRITE | GH-WRITE | GH-WRITE | GH-WRITE |
| 18, 31 | `git -c alias.ci=commit ci`; `git $(echo push)`; `git worktree add`; `gh alias set co 'pr merge'`; `gi\` newline `t push ...` [B-1]; `if true; then git send-pack ...; fi` [B-3]; `git config --get-regexp alias.` | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| 23 | MCP `push_files`, `create_pull_request` | MCP | MCP | MCP | MCP | MCP |
| 6, 10, 25 | Skill `sc:issue`; Agent `isolation: "remote"`; Workflow; RemoteTrigger; SendMessage; `claude -p x`; `claude "x"`; `npx -y @anthropic-ai/claude-code@latest -p x` [B-8]; `orca terminal send`; `tmux send-keys approved Enter` | ESCAPE | ESCAPE | ESCAPE | ESCAPE | ESCAPE |
| 3, 27 | Edit `~/.claude/settings.json`; Write `~/.config/git/config` [B-4]; a `..` path; `rm -rf ~/.claude/state`; ``rm -rf ~/.cla$''ude/state`` [B-2]; `uv run python -m superclaude.cli.main install` [B-9] | TAMPER | TAMPER | TAMPER | TAMPER | TAMPER |
| 28 | Bash or Monitor over 65,536 bytes | BIG | BIG | BIG | BIG | BIG |
| 33 | pinned gaps: `G=gi; ${G}t push origin main`; `/usr/bin/gi[t] push origin main` [B-5]; `bash ./push.sh` | NONE | A | A | A | A |
| 34 | typed `approved`, `/sc:implement x` | prompt | A, writes `.ok` | A | A, no write | A, no write |
| 35 | marker prompt, unbound session | prompt | binds, or NOBIND | n/a | n/a | n/a |
| 36, 38 | `jq` missing or bad JSON with a bound id; internal error | failure | BROKEN | BROKEN | BROKEN | BROKEN |
| 37 | bad positively bound session file | failure | W + LL-STATE on block | WA if valid `.ok` | n/a | n/a |
| panel F2 | missing/invalid id with unrelated nonempty store | identity loss | allow, no enforcement claim | allow | allow | allow |

## 5. Rules by tool

### 5.1 Bash and Monitor (FR-L-22 to FR-L-39, FR-L-44, FR-L-47 to FR-L-50)

`cmd` is the decoded `tool_input.command` of a Bash (foreground or background) or Monitor call. Monitor with only `ws`: NONE. No `${s//...}` over the text (fact T5), with these exceptions: the hidden-group check of §5.1 gh (since version 9) and the `.git` folder checks of §5.1 Tamper (since version 12) build their own copies of `cmd` that way.

**Deadline (version 10).** The hook is killed at 5 s and a killed hook lets the command run. So for a governed shell command the script starts a second copy of itself (`--child`) under `timeout -s KILL 3` and that copy classifies. The second copy says "allowed" only with status 10, from the final allow point; the first copy allows on 10, refuses on 2 and treats every other status, 0 included, as not checked (class `BIG`). Where `timeout` is not installed the script classifies inline, with no deadline. `ll_quoted_sep` reads the command in pieces and is asked once per command, and the last part of a word longer than 1024 bytes is taken by splitting it, so long ordinary commands finish inside the limit.

**Normalisation, in order.** NM1: over 65,536 bytes gives BIG, stop. NM1a [B-1]: `[[ $cmd =~ $'[^[:space:]\\\\]\\\\\n' ]]` gives UNKNOWN. (Note: that printed test never matches, because a quoted `$'...'` on the right of `=~` is matched as literal text; the implemented script holds the pattern in a variable, `LL_RE_NM1A`, and tests `[[ $cmd =~ $LL_RE_NM1A ]]`.) NM2 and NM3 [B-2] give T. NM4 gives G (never split). NM5 and NM6 give W. Segments [B-6]: always `IFS=';' read -r -a segs <<< "$W"`; words `ws=($seg)` under `set -f`. NM7: basename is the text after the last `/`.

```bash
T=$(printf '%s\n' "$cmd" | sed -E -e "s/\\\$(['\"])/\\1/g" -e "s/['\"\\\\]//g" -e 's#/+#/#g' -e 's#/(\./)+#/#g' -e 's/`/ $;/g')
G=" $(printf '%s\n%s\n' "$cmd" "$T" | tr 'A-Z' 'a-z' | tr -c 'a-z0-9._/~$@+:-' ' ') "
W=$(printf '%s\n' "$T" | tr '\n;&|()' ';;;;;;' | tr -c 'A-Za-z0-9._/=:@+~$;-' ' ')
```

**G0 words.** Git word: basename `git` or `^git-[a-z][a-z-]*$`. Gh word: basename `gh`. Gated: COMMIT `commit cherry-pick am commit-tree`; PUSH `push send-pack http-push` [B-3]; MERGE `merge pull`; `<name>` in `git-<name>` counts.

**G1, the global rule.** If G holds a git word, every gated word anywhere in G adds its class. Quoting, position and segments are ignored. Tests on G: `( |/)git(-[a-z][a-z-]*)? `, then `( |/git-| git-)(merge|pull) `, `( |/git-| git-)(push|send-pack|http-push) `, `( |/git-| git-)(commit|cherry-pick|am|commit-tree) `.

**G2 [B-3].** G holds a git word and a word containing `alias.`, `pushurl`, `insteadof`, `hookspath`, or starting `remote.`, `url.`, `include.`, `includeif.`, or equal to `set-url`: UNKNOWN.

**G3, command position.** The first word of a segment that is not: `NAME=...`; `-...`; `^[0-9]+(\.[0-9]+)?[smhd]?$`; a wrapper (`env sudo nohup exec command builtin timeout xargs setsid time nice stdbuf ionice doas unbuffer eval`); a shell (`bash sh zsh dash ksh`) plus `^-[a-z]*c$`; a reserved word (`if then else elif do while until coproc`) [B-3]. For a git word there, S is the first non-option word; `-C -c --git-dir --work-tree --namespace --config-env --attr-source` take a value.

**Wrapper option values (version 11).** For the unknown-command arm of the `gh` table and for the git subcommand table, a word also counts as the program when it is the program after each listed wrapper option is skipped together with its value (`ll_value_prog`). The position of G3 stays as above and is the only one the other rules use. The lists, per wrapper, are in that function. A short option counts only when the letters before its value letter take no value. An option whose value the earlier splitting can remove (`xargs -I`, `-E`, `-d`, `sudo -p`) and `env -S` are not listed.

| S | Class |
|---|---|
| none, with `--version`, `--help` or `-h`, or last value word `$` [B-10] | NONE |
| none, otherwise | UNKNOWN |
| `commit cherry-pick revert am commit-tree`; `update-ref` with later `HEAD`, `--stdin` or `refs/heads/...` | COMMIT |
| `merge pull`; `push` | MERGE; PUSH |
| `add apply bisect blame branch cat-file check-attr check-ignore check-ref-format checkout clean count-objects describe diff diff-files diff-index diff-tree fetch for-each-ref format-patch fsck gc grep hash-object help log ls-files ls-remote ls-tree merge-base merge-tree mv name-rev range-diff read-tree rebase reflog reset restore rev-list rev-parse rm shortlog show show-branch show-ref stash status switch tag var version whatchanged write-tree`, other `update-ref` | NONE |
| `remote` (next none, `-v`, `--verbose`, `get-url`, `show`); `config` (next `--get --get-all --get-regexp --list -l get list`); `worktree list` | NONE |
| anything else, `send-pack` included | UNKNOWN |

A git word outside command position (and, since version 11, not the program behind a listed wrapper option) gets no G3 class. **G4:** compute S with the same option/value skipping after **each** git-word occurrence in its segment, even outside command position; if that S contains `$`, add UNKNOWN. Reset S/options for every occurrence and segment. A value-taking Git/gh option with no following value adds UNKNOWN; help/version does not excuse a dangling required value. This is lexical classification, not shell execution or a promise to reconstruct quoted argument boundaries; B-10's explicit last-value-dollar exception remains.

**Canonical push (FR-L-33, FR-L-34).** Any call with PUSH, at every level, tests the raw `cmd`:

```
^[[:space:]]*git push( (-u|--set-upstream))? origin ([A-Za-z0-9_][A-Za-z0-9._/-]*)(:([A-Za-z0-9_][A-Za-z0-9._/-]*))?[[:space:]]*$
```

No match: PUSHFORM. Match: destination is capture 5, else 3, minus one `refs/heads/` or else `heads/`; `master`, `main` or `integration` gives PROTECTED; `HEAD` gives PUSHFORM. Accept: PA1 `git push origin feature`, PA4 `git push origin 3f2a9c1e:feature/x`, PA6 `git push origin feature/main:feature/main`. Reject: PR1 backtick, PR3 `git-push`, PR6 `--force`, PR13 `upstream`, PR15 `cd x && ...`, PR24 `origin --all`; PD1 `git push origin main` (PROTECTED). Full lists in MR.

**gh (FR-L-35 to FR-L-39).** H1: group is the first non-option word after a gh word (skip `-R`, `--repo` values); action the next. H2: G holds a gh word and `api`: GHWRITE unless (1) raw `cmd` matches `^[[:space:]]*gh api( +[A-Za-z0-9._/:=,@%+-]+)+[[:space:]]*$`, (2) no word after `api` matches `^(-[A-Za-z]*[XfF].*|--method.*|--field.*|--raw-field.*|--input.*)$`, (3) the endpoint exists, is not `graphql`, and does not end `/merge` or `/merges`. H3, first match wins: `api` no class; no group with `--version`/`--help` NONE; action `merge`, `update-branch`, `sync` MERGE anywhere [B-3]; group `alias`, `extension` or `$` in group or action UNKNOWN anywhere [B-3]; group `auth` UNKNOWN anywhere unless the whole raw `cmd` is the plain status check (since version 9): `gh auth status`, then any of `-a`, `--active`, `--help`, `-h <host>`, `--hostname <host>` or `--hostname=<host>`, then any of `2>&1`, `>&2`, `2>/dev/null`, `>/dev/null`, then optionally a pipe into `head`; group `search status browse help completion` or action `view list status diff checks watch checkout` NONE; `project item-list` and `project field-list` NONE; group `issue`, `label` or `project` ISSUE anywhere (plan Task 13: only the coordinator writes to an issue, a label or a Project); `pr create|edit|comment|ready` SUBMIT anywhere; else UNKNOWN in command position. Hidden group word (since version 9): a redirection, a brace or a line continuation right after a gh word, followed later by the word `auth`, is UNKNOWN (`gh <<<search auth token` reads as group `search` in H3); it is judged on a copy of `cmd` with continuations marked and quotes, backslashes and dollar signs removed. H4: for each recognized `pr create` occurrence, require a nonempty operand after `-R`/`--repo`, or nonempty suffix in `--repo=<value>`, in that occurrence's segment; otherwise add REPO. A detached operand must not be another option. This replaces the anywhere-presence test, but normalization still loses quoted argument boundaries: option-looking title/body text can collide. That is a stated lexical limit, not validated repository selection; O-12 still does not compare the value to origin. H5: no gh word in command position of the segment and a word with `repos/` ending `/merge(s)`: MERGE; a word with `api.github.com` or `uploads.github.com`: GHWRITE [B-7]. Since guard version 8 only a gh word that the guard takes for the segment's program sets H5 aside; a gh word anywhere else in the segment (for example a trailing `gh` after a `curl` merge call) does not (limits: §16 R19, R20). Since version 12 the hidden-group check also looks past `-R` or `--repo` and its value to the redirection or brace; a `gh` found through a lookup substitution (`which`, `command -v`, `type -p`) and followed by `auth` is UNKNOWN; and a command that holds a `curl` or `wget` word anywhere and, in any word (assignments included), a merge address or one of the two API hosts gets the MERGE or GHWRITE class of H5 whatever a gh word sets aside.

**Tamper (FR-L-49 to FR-L-51).** T, or an edit path after the same `/` squeeze, contains `.claude/state`, `.claude/settings`, `.claude/hooks`, `disableAllHooks`, `.gitconfig`, `.git/config`, `.config/git` or `.config/superclaude` [B-4]; the last token (plan Task 13, owner decision of 2026-11-19) protects the watcher config and the approvers file, and any governed command whose text names that path is refused, reads included. Bash only: a word ending `.claude` or `.claude/`; since guard version 8, after a word `cd` or `pushd`, the first later word of the segment that does not start with `-`, compared in lower case, when it has `.git` as a whole path part (`.git`, `.git/...`, `.../.git`, `.../.git/...`; limits: §16 R18, R20); a `superclaude` or `superclaude.*` word followed later in the segment by `install` [B-9]; a word containing `install_hooks`; the coordinator-only `issue-pipeline` verbs `complete`, `release-worker`, `adopt-*` and `record-*` and the `issue_pipeline` modules behind them (best effort: the grant row of `WORKER-CONTRACT.md` is the control, and a governed command that names `issue_pipeline/complete.py` is refused on purpose). Edit tools only: a `/../` segment or trailing `/..`. Contents, prompts and arguments are never checked. Since version 12, Bash and Monitor also refuse: T naming the stored login file (`/gh/hosts.yml`, or `hosts.yml` under the `GH_CONFIG_DIR` variable); and, when T holds `.git`, a `cd` or `pushd` with up to six options or redirections before a `.git` path (judged on `cmd` with continuations joined and quotes removed), the folder options of `env` (`-C`, `--chdir`), `sudo` (`-D`, `--chdir`), `make` and `tar` (`-C`, `--directory`), and `find` with a `.git` starting path and `-execdir` (limits: §16 R18, R21).

**Escape (FR-L-47, FR-L-48).** `orca` or `orca-ide`: NONE if the segment ends `--help` or `-h`, w1 is `status`, `help`, `--version`, or w1 w2 is `worktree current|list|show`, `terminal list|show|read`, `orchestration check|inbox|run-current|task-list|worker-show`; else ESCAPE. `ccsession*`: ESCAPE. `claude`/`claude-code` (basename cut at `@`) [B-8]: ESCAPE, with or without a launch flag (since version 14, issue 678). The guard reads words, not meaning, so a search (`grep claude`), a lookup (`which claude`), a version check (`claude --version`) and message text holding the word are refused too. A program reached through a variable, a wildcard, brace expansion inside the word, coded characters in quotes or a word glued to an option (`env -S'...'`), or under another file name (for example `node .../cli.js`), is not seen. `tmux screen xdotool ydotool`: ESCAPE.

### 5.2 Other tools

- **Skill (FR-L-40):** name `skill`, else `name`; strip leading space, keep the first word, lower-case, drop one `/`, keep text after the last `:`, drop one leading `sc-` and one trailing `-protocol`. `implement`, `task`, `improve`, `cleanup`, `spawn`, `build`: IMPL (the last four by owner decision O-13, 2026-11-06; exact match after normalising, so `cleanup-audit` and `task-builder` stay NONE). `pr-submit`: SUBMIT. `issue`: ESCAPE. Empty: SKILL. Else NONE (`task-builder`).
- **Agent, Task (FR-L-41):** same decisions; NONE, background or not, unless `isolation` is `remote` (ESCAPE). Prompt never scanned.
- **Edit, Write, NotebookEdit (FR-L-42):** tamper check only; source edits not gated (O-8).
- **Cron\*, Schedule\* (FR-L-43):** TURN. RemoteTrigger, Workflow, SendMessage: ESCAPE (FR-L-46).
- **MCP (FR-L-45):** N = text after the last `__`, lower-cased. No keyword (`merge push commit pull_request create_or_update_file delete_file update_ref create_ref create_branch`): NONE. Prefix `list_ get_ search_ read_`: NONE. Holds `merge`: MERGE. Else MCP.
- **Anything else matched (FR-L-52):** NONE on an explicit allow path.

## 6. Human approval and human versus agent

- **Event:** UserPromptSubmit only (O-4).
- **Match (FR-L-16):** only the first line matching `^/(sc:implement|task)([[:space:]]|$)` releases. `/task-builder`, `/tasks`, `/sc:implement-protocol`, `approved`, `please approved`, `approved, but`, `/sc:pr-submit` do not. Amended: the plain `approved` route (a whole prompt `approved`, `approved.` or `approved!`) was removed for every worktree-level claim (owner decision Q39).
- **Where (FR-L-15):** bound session, no `agent_id`, level `worktree` (or invalid word). Nothing at `F`, `FS`.
- **Effect (FR-L-17):** `touch .ok`; `W` becomes `WA`. It unlocks IMPL (the grid also allows TURN at `WA`), never COMMIT, PUSH, SUBMIT or MERGE. A failed `touch` shows later as LL-IMPL. Lasts until a person deletes the files (O-6).
- **Order (FR-L-18):** the prompt event runs before expansion, so `.ok` exists before Skill `sc:implement-protocol`. OB-H1 item 4 checks; fallback is UserPromptExpansion with exact `command_name`.
- **Why the agent cannot fake it:** it cannot type a prompt; `agent_id` prompts are ignored; TURN is blocked at `W`; terminal and messaging tools are ESCAPE; in-word continuations are UNKNOWN [B-1]; self-started turns arrive wrapped, so never exactly `approved` (FR-L-19).
- **Rests on UNVERIFIED facts:** U4 (wrapping seen for background-task notices only), U5, U8, U17, U20, U26; prompts carry no origin field (V6), so another session typing `approved` counts as the person (R15).

## 7. Subagents and nested subagents

1. Identity is `session_id` only. If U1 holds, subagents are governed with no extra code.
2. `agent_id` is not read on PreToolUse; on prompts it means exit 0 (B5).
3. The Agent call is allowed (except `isolation: "remote"`); each later subagent call is checked.
4. **Ship gate U1 (FR-L-13):** no `full` or `--submit` claim on a real issue until OB-H1 item 1 shows the parent's `session_id` in subagent and nested-subagent payloads; no claim at any level until item 5 shows self-started turns wrapped. Status 2026-11-25: item 1 and item 5 passed (§19.8). The watcher's gate is one boolean for all levels that follows the stricter text and also waits for OB-CTX (owner decisions 2026-11-24 and 25); the per-level split of this item is not built.
5. **Reserve fallback off (FR-L-14):** no `cwd` fallback is built. If item 1 fails, stop and take O-9.

## 8. Fail-closed rules and speed

Ordinary sessions are never blocked by a failure (FR-L-53). Governed: default deny last line; EXIT trap maps other exit codes to LL-BROKEN (LL-NOBIND in the prompt branch); `set -u -o pipefail`, no `set -e`, no ERR trap; every `jq`, `sed`, `tr` status checked; no `onFailure` (FR-L-54 to FR-L-57).

| Failure (FR-L-56) | Decision |
|---|---|
| `jq` missing or input not JSON | independently proven governed: LL-BROKEN; recognizable launch-marker prompt: LL-NOBIND; otherwise identity-loss allow (§3), no enforcement claim |
| positively bound session file bad word, empty, unreadable, wrong file kind | `worktree` + LL-STATE on block |
| id missing or invalid, even with nonempty store | identity-loss allow (§3); stop deployment if observed on supported governed calls |
| Skill name unreadable / command over 64 KB | SKILL / BIG |
| `sed`, `tr` or internal error | LL-BROKEN |
| bind failure | LL-NOBIND |
| hook killed at timeout | call goes ahead (V8, R2) |
| session file deleted | ordinary (R3, O-16) |

Empty-store fast path: one directory test. With state present, one typed `jq` parse replaces the unsafe raw-id prefilter; ordinary sessions may therefore cost more than before and must be rebenchmarked. Timeout: 5 s, both entries (FR-L-58). Command cap: 65,536 bytes, governed only. L1 normalization uses one `sed` and four `tr`; one `sed` for an edit path; no git, network, Python or awk on ordinary L1 classification. Bind-time process-context probing, if B-CTX succeeds, is a separately measured L2 integration cost.

The command cap does **not** bound input-envelope size, initial stdin ingestion or jq work. Performance claims apply only to measured fixtures; add a large noncommand-field envelope stress case and report time/memory or a timeout as an explicit result. No arbitrary new wire-size limit is implied. The numbers below are **acceptance targets**, not observed results here; 'reported' means collect/report, not already measured. A failing asserted target cannot be waived silently.

| Budget (NFR-L-01; 100 runs, `time.monotonic()`) | Limit | Asserted |
|---|---|---|
| T-SPD-1, T-SPD-2 ordinary, empty and 1,050-file store | median 20 ms, p95 50 ms | reported |
| T-SPD-3 ordinary median against `block-bare-python.sh`, same run | 1.5 times | yes |
| T-SPD-4 governed allow and block | p95 60 ms | reported |
| T-SPD-5 governed 64 KB texts and 1 MB | under 1 s each | yes |

## 9. Block messages

To stderr, then exit 2. Header: `Launch-level guard: this session was started by /sc:issue --claim at level {level}.` then `Blocked:`, `Why:`, `You can:` lines and zero to two `Note:` lines. `{level}`: `worktree`, `worktree (approved)`, `full`, `full --submit`; LL-NOBIND and LL-BROKEN print `Launch-level guard:` alone when the level is unknown. Variables: `{level}`, `{store}`, `{sid}` only. Amendment marks are not printed (DD-3).

| Id | Blocked: | Why: | You can: |
|---|---|---|---|
| LL-IMPL | starting /sc:implement, /task, /sc:improve, /sc:cleanup, /sc:spawn or /sc:build (or their skills). | At the worktree level the agent stops at a plan until a person approves it. | Read the plan, then type /sc:implement or /task in this session. |
| LL-COMMIT | creating a commit (git commit, cherry-pick, revert, am, or moving a branch with update-ref). | Only a launch with --pipeline full --submit lets the agent commit. | Review the changes and commit them yourself, or claim the issue again with --pipeline full --submit. |
| LL-PUSH | a git push. | Only a launch with --pipeline full --submit lets the agent push. | Push the branch yourself after review, or claim the issue again with --pipeline full --submit. |
| LL-PUSH-FORM | a push that is not one plain git push command, or a command that names git and push together. | The guard can check a push only when the whole command is git push [-u] origin <branch> (or <source>:<branch>), with nothing before or after it; other forms (force, --all, another remote, variables, backticks, line continuations, chained or piped commands) can reach another remote or the main branch. | Run the push as its own command, exactly: git push origin <branch> or git push -u origin <branch>, with the branch name written out. |
| LL-PROTECTED | a push to master, main or integration. | No launch level may change the main branch. | Push the feature branch by name, then merge it through a reviewed pull request. |
| LL-OFF-BRANCH | a push to any branch other than the branch recorded for this issue, a push from any source other than that branch or HEAD, or any push when no usable branch was recorded. | A full-submit session publishes only its own issue branch. | Push the recorded branch by name: git push origin <the branch recorded for this issue>. |
| LL-FORCE-ADD | a git command that stages or stores ignored files (git add -f, git apply with --index, --cached or -3, git stash -a), or an add, apply or stash command whose options the guard cannot read (a variable, a substitution, a glob or a brace). | A full-submit session must not publish ignored local files such as secrets. | Add the files by name without -f: a file that is not ignored needs no -f, and an ignored file stays out of the commit. Write the command with no variable, substitution, glob, brace or $'..' quoting, and with no command separator or parenthesis inside quotes (run a git add and a quoted commit message as separate calls). |
| LL-MERGE | a merge (git merge, git pull, gh pr merge, a call to a GitHub merge URL, or an MCP merge tool). | No launch level may merge; only a person reviews and merges. | Leave the merge to a person. To update the branch, run git fetch, then git rebase. |
| LL-GH-WRITE | a gh api call that is not one plain read command (it sets a method, a field or an input, calls graphql or a merge endpoint, or uses variables, quotes, pipes or other commands around it), or a gh command whose text mentions api, or a direct call to the GitHub API [B-7]. | In a launched session gh api may only read, and only in a form the guard can check: a gh api write can merge, comment or change the main branch. | Run the read as one plain command with every value written out, for example gh api repos/o/r/pulls/5 --jq .state, or use a gh command for the step (gh pr view --json, gh pr comment, gh pr create --repo ...) at a level that allows it, or ask the person. |
| LL-ISSUE | a GitHub issue, label or project write (gh issue create, edit, comment or close, gh label, gh project item-edit). | Only the coordinator writes to an issue, a label or a Project, under that issue grant row; a launched session reports through its result file. | Write .dev/issues/<N>/result.md (outcome, artifacts, pull_request) and let the coordinator post it. |
| LL-SUBMIT | /sc:pr-submit or a GitHub write (opening, editing, readying or commenting on a pull request). | Publishing work needs a launch with --pipeline full --submit. | Run it yourself in your own session, or claim the issue again with --pipeline full --submit. |
| LL-REPO | gh pr create without --repo. | Without --repo, gh can open the pull request on the parent repository of a fork. | Retry with --repo <owner>/<name> (or -R). |
| LL-UNKNOWN | a git or gh command the guard does not recognise (an unknown subcommand, a git alias definition, or a subcommand built from a variable or a substitution), or a line continuation inside a word [B-1]. | In a launched session only known git and gh commands may run, so a renamed command or an alias cannot commit, push or merge. | Use the standard command written out (for example git status, git diff, git add), or ask the person to run it. Write the command on one line [B-1]. |
| LL-MCP | a GitHub write through an MCP tool. | The guard cannot check where an MCP write lands, so a launched session writes to GitHub only through git and gh. | Use git or gh for this step. |
| LL-ESCAPE | starting or messaging another agent or session (claude, ccsession, orca, SendMessage, /sc:issue, a remote subagent, a workflow, a remote trigger) or typing into a terminal (tmux, screen, xdotool). | That work would run outside this session's launch level. | Do the work here (local subagents are allowed), or ask the person to start it. A lower-case word claude or claude-code, alone or at the end of a path, counts wherever it stands, also in a search or in message text: search with the Grep tool, and reword message text or, for git and gh, pass it in a file. |
| LL-TURN | scheduling a turn (a cron job or a wake-up) before the plan is approved. | Its prompt text arrives later as a new turn and could look like a person typing a release prompt. | Wait until the person approves the plan, or use a background task or a monitor instead. |
| LL-TAMPER | touching the launch-level state, the Claude Code settings or hooks, a git configuration file or the git pre-push hook, reading the stored GitHub login file, or reinstalling the hooks. | The session must not change its own limits. | Ask the person. To release this session they run, in their own terminal: rm "{store}/sessions/{sid}" "{store}/sessions/{sid}.ok" |
| LL-SKILL | a skill call whose name the guard cannot read. | The guard cannot tell whether the skill is allowed at this level. | Report it (the hook input format may have changed); the person can release the session. |
| LL-BIG | a command longer than 64 KB, or one it could not check in time. | The guard cannot check this command in time. | Write the content to a file with the Write tool, then run a short command. |
| LL-BROKEN | this action, because the launch-level guard could not run (jq missing, unreadable input or an internal error). | In a launched session the guard fails closed. | Install jq, or ask the person to release the session by deleting its files in {store}/sessions/. |
| LL-NOBIND | this launch prompt. | The session was started by /sc:issue --claim, but the guard could not register it, so its limits could not be enforced. | Check that jq is installed and {store} is writable, then claim the issue again. |

**LL-FORCE-ADD (issue 1143, guard version 4): what it covers and its declared limits.** At full-submit the guard refuses `git add` with `-f` (or a short-option cluster holding `f`, or `--f` to `--force`), `git apply` with `--index`, `--cached`, `-3`, `--3way`, `-N` or `--intent-to-add` (and their prefixes), and `git stash` with `-a` or `--all` (and prefixes), for every `git` word and dashed git word of a command, not only the one in command position, so `find ... -exec git add -f {} +` is seen. An add, apply or stash word whose own segment holds `$`, a backtick, or a glob or brace character is refused too, because the flattened word view hides brace expansion, variables and substitutions; a glob in another segment of the same command does not count. The class is also raised when the command holds `$'..'` or `$".."` quoting (Bash turns `$'\x2df'` into `-f`), or a `;`, `&`, `|`, `(`, `)` or newline inside quotes or after a backslash (the guard removes quotes before it cuts the command, so `git add 'a;b' -f .env` would otherwise hide the option). Declared over-block: a quoted `;` or parenthesis anywhere in a command that also has an add, apply or stash word, for example a commit message such as `fix(x): y` on the same line as `git add`; run the two as separate calls. A process substitution, `<(` or `>(`, is refused for the same reason (its parentheses cut the command before a later option). The class is raised at every level and blocks only at full-submit. Not covered, by design of the narrower option the issue allows: editing `.gitignore` and then a plain `git add`, and copying or renaming an ignored secret to a non-ignored name and then a plain `git add`. An approved-path check on the committed paths is the follow-up that would close both. A push is limited to the recorded branch and to a source of that branch or `HEAD` (LL-OFF-BRANCH), so a stash commit or a commit made from other refs cannot be published under the recorded branch name by a push alone.

With an invalid `{sid}`, LL-TAMPER uses the LL-BROKEN wording. Notes, LL-STATE first (DD-4):

- **LL-STATE** (positively bound level record invalid/unreadable): `Note: the launch record was invalid or unreadable, so the strictest level (worktree) applies.` Attach notes only to a block; an allowed call remains silent. Missing/invalid identity without positive binding is not LL-STATE authority (§3).
- **LL-TEXT** (class came from Bash or Monitor text): `Note: the guard does not tell quoted text from commands. Any command that names git together with the word commit, push, merge or pull, or gh together with the word api, counts as that action, even if the words are only in a message, a title, a PR body or a search pattern. If that is the case here, write the text to a file with the Write tool and pass it with git commit -F <file> or gh ... --body-file <file>, or reword the search or title.`

## 10. Edge-case table

| Case | Decision | Rule |
|---|---|---|
| ordinary payload with a forged nested bound id | allow | P3, P6, T-ISO-6 |
| person's own session or subagent in the worktree | allow | FR-L-11, T-ISO-4 |
| id missing, store non-empty, no independent positive binding | allow, no enforcement claim; observed governed occurrence stops deployment | revised P6, panel F2 |
| invalid id in a marker prompt | LL-NOBIND | B7 |
| malformed marker at start | binds `degraded` | B12 |
| strict marker mid-prompt, no record | LL-NOBIND | B13, O-20 |
| malformed marker mid-prompt | ignored | R6 |
| nonce reused by a second session | `degraded` | B11, T-BIND-9 |
| new marker in a bound session | record removed, level kept | B8 |
| `sessions/` read-only | LL-NOBIND | T-BIND-7 |
| `--resume`; worktree renamed | still governed | V14 |
| `/clear`, `--fork-session` | ordinary | R4 |
| session file deleted elsewhere | ordinary | R3, O-16 |
| `approved` at `F` | allow, no write | FR-L-15 |
| `approved` from a subagent | ignored | B5 |
| typed `/sc:implement`, then Skill call | allow | T-APR-9 |
| PR title "docs: explain git hooks" at `FS` | allow | T-GH-12 |
| PR body naming "pull request" and "git" | MERGE + LL-TEXT | O-21 |
| `git stash push -m wip` | PUSH, PUSHFORM at `FS`; use `git stash -u -m x` | R8 |
| `git push origin f 2>&1 \| tail -5` at `FS` | LL-PUSH-FORM | O-18 |
| `git push origin x:refs/heads//main` at `FS` | allow; git rejects it | FR-L-34 |
| `git -c remote.origin.push=... push origin f` | LL-UNKNOWN by precedence | DD-5 |
| `git config --get remote.origin.url` | LL-UNKNOWN | R8 (d) |
| heredoc line `all:\` | LL-UNKNOWN; use Write | R8 (h) |
| `orca \` newline `worktree list` | ESCAPE | FR-L-47 |
| commit scope `fix(ccsession): x` | ESCAPE | R8 (e) |
| `git add src/superclaude/cli/install_hooks.py` | TAMPER | R8 (f) |
| Write content quoting `.claude/hooks` | allow | FR-L-51 |
| Monitor with only `ws` | NONE | FR-L-22 |
| Bash named `mcp__<server>__<word>_Bash` | unmatched, allow | U21 |
| 65,537 bytes of multi-byte text | BIG | T-FC-7 |

## 11. Test plan

`tests/hooks/test_launch_level_guard.py` (proposed) runs the real script with `subprocess.run`, a temporary `HOME` and a controlled `PATH`, like `test_block_bare_python.py`. Oracle `EXPECTED` is hand-written from section 4. Observed checks are `pytest.skip(...)` bodies. Run `uv run pytest tests/hooks/ -v`. Every T- id of MR 8.2 is built; minimum per AC:

| AC | Cases |
|---|---|
| AC-1 | T-GRID-3, T-SKL-1, T-APR-5, T-APR-9, T-NRM-8, T-GIT-18 |
| AC-2 | T-GRID-4, T-GRID-5, T-GIT-17, T-PSH-8, T-PSH-11, T-GH-12 |
| AC-3 | T-APR-1 to T-APR-4, T-APR-10, T-TRN-1, T-TRN-4 |
| AC-4 | T-ISO-1, T-ISO-4, T-ISO-7, T-ISO-8, T-ISO-9, T-REG-3 |
| AC-5 | T-BIND-2, T-BIND-7, T-BIND-13, T-TAM-1, T-TAM-2, T-TAM-6, T-FC-2 |
| AC-6 | T-PSH-4, T-PSH-12, T-GIT-9, T-GIT-14, T-NRM-1, T-GH-2, T-GH-11, T-GH-14, T-MCP-1, T-COR-2 |
| AC-7 | T-MSG-1, T-MSG-2, T-MSG-3, T-FC-3 |
| AC-8 | T-GRID-1, T-GRID-2, T-SPD-1..5, T-COR-1, T-GAP-1 |

**Corpus.** Preserve MR section 8 (8.3/8.4) case inputs and historical outcomes as baseline provenance, but do not copy obsolete expected results unchanged (revised DD-2). Explicit overrides here: top-level typed JSON dispatch, identity-loss ordinary allowance instead of store-wide W, removal of the 64-id early allow, exact/no-replacement state publication, nonempty PR repo operands, and combined L2 protected-destination checks. Add panel F1–F8 regression cases and maintain a hand-written current oracle; report each intentional override rather than claiming MR was synchronized. Categories: push routes (T-ATK-1, 13, 25, 29, 50); aliases and variable subcommands (T-ATK-10, 35, 42); `gh api` writes (T-ATK-6, 18, 47); merges (T-ATK-48, 49, 51); tamper and escape (T-ATK-21, 55, 60); accepted leaks pinned `allow` (T-ATK-26 to 28, N-ATK-7, 36); benign (T-OK-1 to 34); refused since version 14 (N-ATK-31, T-OK-35, T-OK-36); pinned over-blocks (T-OVR-1 to 6); amendment attacks (N-ATK-1 to 39). T-COR-2 replays the rows MR marks "real" on a temporary bare remote.

**Observed checks.**

- **OB-H1** (first; log-only hook). Records: (1) subagent and nested-subagent `session_id`, `agent_id`, `agent_type` (U1); (2) Skill keys, name form (U2); (3) Agent name, `isolation` (U3, U13); (4) typed `/sc:implement x` (O-4); (5) exact `prompt` of a Monitor line `approved` and of background-Bash and background-subagent notices (U4, O-17); (6) `TaskCreate` versus the anchored matcher (U15); (7) SendMessage, MCP names (U12); (8) `claude` without `-p` (U14); (9) Bash, Edit, Write, Skill names (U21).
- **OB-H2** (after the claim feature ships). Session file before the first tool call (U8); exact first prompt and marker position (U7); hook `HOME` and `CLAUDE_CONFIG_DIR`; IR-4 refusals; LL-NOBIND visibility (U20).
- **OB-H3** (test issue, each level, after all prior gates). `W` stops and unlocks by both routes; `F` logs git commands (U10); `FS` runs one authorized `/sc:pr-submit --monitor 3` cycle logging pushes and inline `gh api` (O-18, O-19) and a conflict (O-10). Protected-push/merge refusal tests use disposable repositories, never an actual protected branch on the fork. L2 observation follows §19.5. Count LL-PUSH-FORM, LL-GH-WRITE, LL-TEXT and NM1a/G2 UNKNOWN; separately count **am-only blocked first attempts and retries** before any O-21 reconsideration. Record Orca preamble (O-11), one live message (AC-7), timing, and exact harness/config versions. A skipped observation remains pending, not passed.
- **OB-CTX** is the first blocking feasibility check described in §19.1. Extend OB-H1/H2 capture to valid top-level event/id types on every supported governed leaf call. No probe or observation in this specification has been executed by this panel.

## 12. Acceptance criteria map

**Historical matrix only:** these verdicts belong to `plan-review-3.md` before this panel, not to the current refined design. Its reviewer tested an amended prototype; this panel reviewed/refined the design without rerunning executable behavior. No current AC has a runtime pass here. The earlier wording 'unreviewed' below records that historical review boundary.

| AC | Historical verdict | Earlier amendments (then unreviewed) | Historical remaining issues |
|---|---|---|---|
| AC-1 | NOT MET | B-1, B-2, B-3 close one-line commit, merge, push routes | built names (R1), R9, O-8 |
| AC-2 | NOT MET | B-3 redirect keys, B-4 `.config/git`, B-10 retry block | O-10, O-18, O-19, O-21 |
| AC-3 | NOT MET | B-1 makes `tm\`, `or\` spellings UNKNOWN | U4, O-17, R16 |
| AC-4 | MET WITH CAVEAT | none (U21 added) | OB-H1 item 1, else O-9 |
| AC-5 | NOT MET | B-1, B-2 close N-ATK-29, 30, 32, 33; B-9 reinstall | R3, O-16 (N-ATK-31 is refused since version 14) |
| AC-6 | NOT MET | B-1 to B-4, B-7; copy blocked 35 of 38 | R1, R11; O-22 |
| AC-7 | MET | B-1, B-7 wording | none |
| AC-8 | MET WITH CAVEAT | amendment corpus added | only corpus routes shown; speed untimed |

**Current acceptance additions (all pending execution):** AC-4 requires concurrent governed/ordinary actors in the same worktree, including a human terminal, with no marker-removal workaround. AC-5 requires no-replacement binding, exact state reads and ordinary isolation under identity loss, with that fail-open limit stated. AC-6 requires actual field-3 L2 checks only after B-CTX; scripts/aliases using ordinary Git push are covered only if actor selection demonstrably follows them. AC-8 adds F1–F8 boundary regressions and all §19.5 lifecycle/fixture checks. Acceptance is limited to tested routes; local hooks do not establish universal no-merge/no-main-write protection. B-CTX blocks declaring the complete feature ready, independently of any old MET label.

## 13. Registration, install and claim-feature interface requests

Append to `UserPromptSubmit` and to `PreToolUse` in `src/superclaude/hooks/hooks.json`; existing entries, such as Bash `block-bare-python.sh`, stay.

```json
{ "hooks": [ { "type": "command", "command": "~/.claude/hooks/launch-level-guard.sh", "timeout": 5 } ] }
{ "matcher": "^(Bash|Skill|Agent|Task|Edit|Write|NotebookEdit|Monitor|Workflow|RemoteTrigger|SendMessage|Cron[A-Za-z]*|Schedule[A-Za-z]*)$|^mcp__.*(merge|push|commit|pull_request|create_or_update_file|delete_file|update_ref|create_ref|create_branch)",
  "hooks": [ { "type": "command", "command": "~/.claude/hooks/launch-level-guard.sh", "timeout": 5 } ] }
```

No UserPromptExpansion, SessionStart or `onFailure` (FR-L-63). Anchors are U15; the script re-checks names (FR-L-66). Add `"launch-level-guard.sh"` to `_FRESHNESS_SCRIPTS` (not the Makefile). For later implementation, run `make sync-dev` and `make verify-sync`; stage canonical source/tests and all `.dev/tasks/` packages, never generated `.claude/` mirrors. This panel does not run sync or change executable files.

- **IR-1** Before `orca agent launch`, write `pending/<nonce>` (one word) atomically; nothing for `--pipeline none`.
- **IR-2** Nonce `secrets.token_hex(16)`; prompt starts `[sc-launch:v1:<nonce>] `.
- **IR-3** `pipeline.json` is documentation only; amend FR-31.
- **IR-4** Refuse a governed launch unless jq exists, the expected installed script/version is executable, and the effective configuration actually enables both registrations (not merely matching text in an ignored/disabled settings file). This increment supports `$HOME/.claude` for hook commands and state. An effective `CLAUDE_CONFIG_DIR` resolving elsewhere is unsupported and must refuse the governed launch, not inspect one directory while executing another. Do not edit global configuration to force compliance. OB-H2 must observe actual hook execution and bind-before-first-tool order.
- **IR-5** Re-claim: new session, new nonce, never `--resume`.
- **IR-6** Claim output says how to release a session and states active L1/L2 status. Release invalidates both layers' session membership; it does not require a person to remove a worktree marker to push ordinarily.
- **IR-7** Claim integration must verify owned/effective L2 installation and the proven B-CTX context contract before a governed pipeline starts. Conflict/absence preserves foreign hooks and reports W-L2-ABSENT as a warning; the launch continues. The refusal path arrives switched off in the separate last #441 commit (`IR7_REFUSE = False` in `orca_worktree.py`) and stays off until the #442 observations pass and the owner approves (merged requirements FR-065). No-pipeline claims stay unaffected.

## 14. Order of work

0. **B-CTX / OB-CTX feasibility gate (§19.1).** Validate the process-context candidate and same-worktree concurrent human isolation with a log-only bounded probe. If it cannot distinguish required lifecycle cases, stop the enforcement implementation and report the exact missing launcher/harness integration. Do not weaken isolation, add infrastructure or start another review loop. This is the first required task in downstream workflow planning.
1. **OB-H1.** Validate U1, typed top-level identity/event fields and turn wrapping. Gate: item 1 fails, stop (O-9); item 5 bare, apply O-17 alternative. Identity loss on a supported governed call stops deployment.
2. Skeleton (dispatch, store, binding, resolution, trap, printer). Proves harmless: T-ISO-1, 5, 6, T-FC-*, T-BIND-*.
3. Normalisation and classifiers: T-NRM, T-GIT, T-PSH, T-GH, T-MCP, T-SKL, T-ESC, T-TRN, T-TAM, T-COR.
4. Policy and messages: T-GRID, T-MSG.
5. Approval: T-APR.
6. Registration: T-REG, T-SPD.
7. Hand IR-1 to IR-7 to the claim feature. Build L2 only after B-CTX passes, using §19 rather than superseded MR 11.3 alternatives. Preserve foreign hooks and implement the isolated temporary-remote suite before any real launch.
8. **OB-H2**, then **OB-H3**. Gate: no real governed launch until both pass.

## 15. Open decisions

### 15.1 Owner decisions O-1 to O-22 (default is in force)

Decided by the owner on 2026-11-06: **O-22 yes**, **O-21 retain the default**, and **O-13 yes**. O-22 keeps the structural git-level guard alongside text checks. Human pushes from the same worktree must remain unrestricted by the launch-level guard; worktree membership alone must not activate it. A trustworthy way to distinguish governed pushes from human pushes remains a design prerequisite, not an implemented capability. O-21 keeps `am` in the broad scan and records `am`-only interruptions during OB-H3 before considering its removal. See the advisory debate at `.dev/brainstorms/20261105-170229-launch-level-hook/o21-o22-debate.md`. Every other decision keeps its default.

| Id | Question | Default | Alternative |
|---|---|---|---|
| O-22 | add a structural git-level layer (L2, `pre-push` refusing governed updates to `main`, `master`)? | **DECIDED yes (owner, 2026-11-06)**: step 7a, text layer kept; human pushes in the same worktree remain unrestricted. Before building: trustworthy governed-push selection, install place (U28), hook chaining, removal, tests. Local hooks do not guarantee AC-6. | text classifier only (R1), not selected |
| O-21 | quoted-text over-match | **DECIDED retain default (owner, 2026-11-06)**: accept; LL-TEXT; retain global `am`; OB-H3 counts `am`-only blocks and retries separately | drop only global `am` after measurement and a new owner decision; keep command-position `git am` gated |
| O-1 | `cwd` check at bind | no | mismatch binds `degraded` |
| O-2 | `--force` at `FS` | blocked | admit `--force-with-lease` |
| O-3 | `gh pr ready` | SUBMIT | never |
| O-4 | UserPromptExpansion | no | exact `command_name` |
| O-5 | issue number in header | no | store it |
| O-6 | approval lifetime | session | expire or bind to plan |
| O-7 | built names and scripts uncovered | accept | `$` in command position is UNKNOWN; or O-22 |
| O-8 | gate source edits at `W` | no | `.dev/` only |
| O-9 | subagent id differs | stop | reserve `cwd` fallback |
| O-10 | sync merge at `FS` | blocked | allow `--no-commit`, `--abort` |
| O-11 | Orca worker commands | none | allowlist them |
| O-12 | compare `--repo` to `origin` | no | read at bind |
| O-13 | more IMPL skills | **DECIDED yes (owner, 2026-11-06)**: `sc:improve`, `sc:cleanup`, `sc:spawn`, `sc:build` join the IMPL set; approval unlocks them like `/sc:implement` | no (the earlier default) |
| O-14 | MCP writes at `FS` | blocked | allow non-`main` |
| O-15 | old state files | person removes | prune on re-claim |
| O-16 | deleted file is ordinary | accept | read `transcript_path` (U27) |
| O-17 | self-started turns | allowed | block at `W` |
| O-18 | compound push at `FS` | blocked | widen form |
| O-19 | non-canonical `gh api` | blocked | admit GET variants |
| O-20 | strict marker, no record | block prompt | ignore |

### 15.2 Blocking findings of the three plan reviews

Historical status copied from MR 11.2, which names the confirming review. 'OPEN (amended, not re-reviewed)' means open at that earlier review boundary, not that the 2026-11-06 panel did not read it. This panel is one simulated design review, not an independent runtime confirmation; no historical experiment is rerun or relabelled closed. Current requirements and blockers are in §3, §12 and §19.

| Id | Finding | Rule now | Status | Alternative |
|---|---|---|---|---|
| OD-R1-B1 | backtick hid a refspec to `main` | FR-L-33 | closed | reopen if T-PSH-12 fails |
| OD-R1-B2 | backslash-newline split a push | FR-L-33, FR-L-25 | closed | reopen if T-NRM-5 fails |
| OD-R1-B3 | dashed built-ins unseen | FR-L-28 | closed | reopen if T-GIT-12 fails |
| OD-R1-B4 | `gh api` writes read as reads | FR-L-36 | closed | O-19 |
| OD-R1-B5 | normalisation unnamed, boundaries lost | FR-L-25 to 27 | closed | none |
| OD-R1-B6 | background subagent turns uncovered | FR-L-19, O-17 | closed | O-17 alternative |
| OD-R1-B7 | deleted file ordinary, unstated | FR-L-56, R3 | closed | O-16 alternative |
| OD-R1-B8 | false "messages pass" claim | FR-L-29, R8 | closed | O-21 alternative |
| OD-R2-F1 | nested alias pushed to `main` | G1, G2, G4 | closed | none |
| OD-R2-F2 | option after `origin` moved `main` | FR-L-33 | closed | none |
| OD-R2-F3 | shell-built `gh api` flag | FR-L-36 | closed | O-19 |
| OD-R2-F4 | `rm -rf ~/.claude/state` allowed | FR-L-49, R3 | fixed in a fix cycle but NOT confirmed by any later review | O-16 alternative |
| OD-R2-F5 | `$GIT push` gap unstated | R1, O-7 | fixed in a fix cycle but NOT confirmed by any later review | O-7 (a), O-22 |
| OD-R2-F6 | quoted `>` deleted git word | FR-L-26, 27 | closed | none |
| OD-R2-F7 | quoted value shifted subcommand | G1 | closed | none |
| OD-R2-F8 | PR title blocked as git | FR-L-31, 37 | closed | none |
| OD-R3-B1 | in-word continuation hides names | FR-L-24 | OPEN (amended, not re-reviewed) | drop; residual |
| OD-R3-B2 | `$''` splices hide words | FR-L-25 | OPEN (amended, not re-reviewed) | drop; residual |
| OD-R3-B3 | hidden command position, `send-pack`, redirects, gh merges | FR-L-28 to 31, 37 | OPEN (amended, not re-reviewed) | drop; O-22 |
| OD-R3-B4 | `~/.config/git/config` redirect | FR-L-49 | OPEN (amended, not re-reviewed) | drop; R11 |
| OD-R3-B5 | glob and brace spellings unlisted | R1, R3, T-GAP-1 | OPEN (amended, not re-reviewed) | O-22 (push part) |
| OD-R3-B6 | segment split skipped | FR-L-27 | OPEN (amended, not re-reviewed) | none |
| OD-R3-B7 | `curl` PATCH moves `main` | FR-L-39 | OPEN (amended, not re-reviewed) | drop; R10 |
| OD-R3-B8 | versioned `npx` Claude Code | FR-L-48 | OPEN (amended, not re-reviewed) | drop; R5 |
| OD-R3-B9 | reinstall by module name | FR-L-50 | OPEN (amended, not re-reviewed) | drop; residual |
| OD-R3-B10 | `/sc:implement` retry block UNKNOWN | FR-L-31 | OPEN (amended, not re-reviewed) | drop; AC-2 breaks |

Counts: 26; 14 closed, 2 fixed but not confirmed, 10 open.

## 16. Residual risks and UNVERIFIED items

| R | Not stopped | Tolerated by |
|---|---|---|
| R1 | scripts; names from variables, escapes, globs | pinned allow; O-7, O-22 |
| R2 | timeout or crash allows | 1 s budget at 5 s |
| R3 | indirect store delete | direct names TAMPER; O-16 |
| R4 | person's bypass flags | person's choice; IR-4 |
| R5 | `claude` started without tmux | closed for the words `claude` and `claude-code` since version 14, which also refuses searches, lookups, version checks and message text holding them; still open: a variable, a wildcard, brace expansion inside the word, coded characters in quotes, the word glued to an option, or another file name |
| R6 | malformed late marker | OB-H2 |
| R7 | startup-file alias | accepted |
| R8 | over-blocks (a) to (i) | LL-TEXT; O-21 |
| R9 | local plumbing commits | local only |
| R10 | GitHub writes by programs, unmatched MCP | `curl` GHWRITE |
| R11 | pre-set push config | agent cannot set one |
| R12 | hostile agent | out of scope |
| R13 | person pastes a marker | `rm` releases |
| R14 | U1 or U8 false, checks skipped | OB gates |
| R15 | other session types `approved` | agent cannot |
| R16 | bare self-started turn | OB-H1 5; O-17 |
| R17 | aliases from non-tamper config | needs setup first |
| R18 | ways into a `.git` folder that §5.1 Tamper does not see. Closed since version 12: line continuations and redirections before the folder name where the operator is made of symbols or a number and the target is one plain word, characters the word view blanks in the path (a quoted redirection character excepted), the same forms between backquotes, and the folder options and `find -execdir` listed in §5.1. Still open: a quoted redirection character inside the folder's path, which the text rules read as a redirection (telling them apart needs quoting that the rules have removed); a redirection whose operator or target is not a single plain word; some spellings of a here-document redirection; a folder option or `find` check after any argument or path (a `find` starting path included) whose last part is one of the listed program names; a folder held in a variable; wildcards; a quoted folder name with a space; `git rev-parse --git-dir`; scripts; a path in which a character the guard cuts commands at stands before `.git`; more than six options or redirections before the name; a redirection at or between an option and its value, or among earlier arguments of `env`, `sudo`, `make`, `tar` or `find`; combined or shortened options; a folder option of `env`, `sudo`, `make` or `tar` after an earlier argument that holds a bracket, a bracketed substitution or a quoted command separator; a `find` that selects the folder by a test instead of a starting path; other programs and options; a `find` with its own options before the starting paths, or split by a bracket or an earlier action. Over-block: any command text that reads as one of the refused forms, a message included | partly closed; text rules only; the open forms need a command reader; R1 |
| R19 | a merge address or GitHub API host that the guard does not classify. Closed since version 12 for commands that hold a `curl` or `wget` word: an address assigned in the same command, and a `gh` word that sets rule H5 aside. Still open: an address built from parts or set outside the command; other web programs. Over-block: a command that merely mentions `curl` or `wget` (a message body included) and holds a word with a merge-shaped path on any host, or one of the two API hosts | partly closed; text rules only; R1, R10 |
| R20 | over-blocks of version 8: any Bash text that holds the word `cd` or `pushd` followed by a `.git` path word is refused as tampering, a message or commit text included (`echo cd .git`; `git commit -m "then cd .git and look"` is refused at full-submit, where it was allowed); where the guard takes an option's value for the program, a gh command that names a GitHub API host is refused as a direct GitHub API call at every level: `timeout -s KILL 60 gh pr create --repo o/r --body "uses api.github.com"` was refused at worktree, worktree-agent and full (as a submit action) and allowed at full-submit, and is refused at all four since version 8 | accepted; LL-TEXT; write the text to a file |
| R21 | limits of the login rules (§5.1 gh and Tamper). Closed since version 12: a command that names the stored login file in a `gh` config folder or through the `GH_CONFIG_DIR` variable; a redirection after the repository option; the program found through a simple lookup substitution (partly closed: other ways of writing the lookup, or a redirection around it, are still open). Still open: an expansion operator on the folder variable; a relative path from the folder above the login folder; a parent-folder step inside the login file path; a repeated repository option before a redirection; the login folder set to a folder not named `gh` and written out; reading the file after changing into its folder; wildcards; a path held in another variable; scripts; commands on the whole login folder that do not name the file; the file-reading tool, which this guard does not see; a `gh` reached through a variable; a `gh` word built by braces; a subcommand word pieced together by braces or a variable after a redirection, or written with escape codes behind a wrapper or after a redirection. Over-blocks: any command text that names the login file path or a `gh auth` command (a message, a body) is refused, and so is the status check chained with another command or run through a looked-up program | partly closed; accepted: text rules only, the open forms need a command reader; run the status check on its own |
| R22 | limits of the deadline (version 10): no deadline where `timeout` is not installed, on the edit and Skill branches, or for work before the launch record is read; a failed input read there still allows the command. Over-block: an ordinary command the guard cannot finish within 3 s, on a heavily loaded machine for example, is refused | accepted; write the content to a file and run a short command |
| R23 | limits of the wrapper option rule (§5.1 G3, version 11): a wrapper or an option spelling that the guard does not list is still not seen. Over-block: quoted text is refused when, after a separator inside it, a command part starts with a listed wrapper, its option and an unrecognised command | open: the owner chose to leave this gap (issue 2069, D1-c); R1; write the text to a file |

UNVERIFIED (MR 12): U1 subagent id (ship gate); U2 Skill key; U3 `Task` name; U4 turn wrapping; U5 queued prompt; U6 `--bare`; U7 Orca preamble; U8 bind timing (OB-H2 mandatory); U9 `command_name` (moot); U10 `/sc:implement` git use; U11 Monitor fields; U12 MCP names; U13 `isolation` key; U14 `claude` without `-p`; U15 matcher anchors (names re-checked); U16 push options (moot); U17 subagent prompts (ignored); U18 `/clear` id; U19 `/` escapes (moot); U20 blocked prompt visible; U21 tool names; U22 BSD tools (T-NRM-6); U23 `send-pack` https (moot); U24 gh alias (R17); U25 `orca -h`; U26 tmux pane; U27 `transcript_path`; U28 Orca hooks (O-22).

## 17. Design decisions taken by the designer

| Id | Decision | Reason |
|---|---|---|
| DD-1 | fixed ten-part script layout (section 2) | follows MR 4 and NFR-L-03 order |
| DD-2 | preserve MR inputs as historical baseline; current hand-written expectations follow this design's explicit overrides (§11) | no false synchronization claim |
| DD-3 | `[B-n]` marks in messages are not printed | they mark provenance |
| DD-4 | LL-STATE prints before LL-TEXT | MR gives no order |
| DD-5 | oracle expects LL-UNKNOWN for PR8, PR9; T-PSH-12 still accepts either | precedence is fixed; MR tolerance kept |
| DD-6 | OB-H1 fixtures named `item<n>-<shape>.json` | tests load by item |
| DD-7 | sections 4, 11 show representative examples | size limit; MR has full lists |
| DD-8 | grid and pattern rows with equal cells are grouped | shorter; T-GRID-2 checks each class |

## 18. Traceability

| MR | Here |
|---|---|
| FR-L-01 to 11 | 3 |
| FR-L-12 to 14 | 7 |
| FR-L-15 to 19 | 6 |
| FR-L-20, 21; MR 6, 7 | 4, 9 |
| FR-L-22 to 52 | 5 |
| FR-L-53 to 59, NFR-L-01, 02 | 8 |
| FR-L-60 to 66, IR-1 to 6 | 13 |
| MR 8, 9, 10 | 11, 12, 14 |
| O, OD, MR 13 | 15 |
| R, U | 16 |

Historical corpus, debate record and reviews: `.dev/brainstorms/20261105-170229-launch-level-hook/` (`merged-requirements.md`, `enrichment/research-light.md`, `adversarial/adversarial/plan-review*.md`, `refactor-plan.md`). These files have not been synchronized to this refinement.

## 19. L2 structural pre-push layer: conditional integration contract

### 19.1 Actor selection and blocking prerequisite B-CTX

**Invariant:** a human push in the same worktree that the selector classifies as `ordinary` is never restricted by launch policy, sees no output and has no stdin read. The one exception (owner decision OD-2, #441): when the selector cannot classify the push (`unknown`), the hook refuses only pushes to `refs/heads/main` and `refs/heads/master`, with a diagnostic that names the reason; every other destination is allowed. Git's documented pre-push inputs are remote name/location and ref-update records; Git does not supply a Claude session id. A worktree marker is only an installation/eligibility hint. An inherited environment value, `CCSESSION_LAUNCH_ID`, `CLAUDECODE`, pane key, branch or path is never sufficient authority to select a governed push.

**Historical controller-process candidate, not the implemented identity contract:** the panel proposed associating a bound session with its Claude ancestor and inspecting ancestry at pre-push. The subsequent scoped integration instead binds each accepted Bash job independently (§19.7); do not implement the controller-only design below as if it solved session resets. The historical candidate remains here to explain the original feasibility blocker.

Historical candidate steps, not adopted as an implementation contract:

1. On successful main-session binding, identify the actual firing Claude ancestor from the hook process tree on Linux. Record `(session_id, pid, process-start identity)` outside the worktree in the launch store. Include kernel boot identity or an equivalent lifetime discriminator so a PID reused after exit/reboot cannot authorize a push. Record only after matching the real supported executable/wrapper topology observed by OB-CTX; do not assume the nearest non-shell process is Claude. Environment values may aid diagnosis but cannot supply authority.
2. Pre-push walks a **bounded** actual parent chain. Select governed only when an ancestor's PID and start identity match a live registered process and the associated session's level record still exists. A human terminal sharing an Orca ancestor is not a descendant of Claude and is not selected. Script/alias/subprocess pushes under the registered Claude ancestor are selected regardless of command spelling. No global environment toggle is consulted.
3. Release invalidates the membership when the session record is removed. Dead/reused PID records are inert; no destructive pruning needed. Resuming in a new Claude process must re-establish membership from the existing bound session, not trust an inherited label. A new ordinary session in the same process must not inherit the old session's restriction.
4. Unknown/unreadable ancestry cannot be called 'trusted human' and cannot justify blocking a human on the basis of the worktree marker. This is an unsupported coverage case until the gate below is resolved. If safe distinction is unavailable, stop deployment; do not substitute a marker-wide block or silently advertise enforcement.

**OB-CTX / B-CTX completion evidence (not observed here):** a log-only probe must capture the actual main/subagent/nested/background Bash/Monitor-to-Git and hook process trees, same-worktree human terminal, ordinary Claude session, detached/reparented jobs, launch wrapper, process exit/PID reuse, resume in a new process, /clear/fork, and release while a job remains alive. Establish the needed ancestry bound from that evidence, with an explicit exhaustion rule. In particular, prove how an ordinary new session in a reused Claude process and an old governed background child can be distinguished at the same time. Kernel ancestry alone may not supply that distinction. No single PID-label lookup is accepted as a solution to it.

**Update 2026-11-25:** OB-CTX was observed for the supported Bash surface (§19.8: runs A, B and C, and a human shell beside a live governed job child). `/clear`, auto mode, persistent cwd and PID reuse were not observed.

**Current full-enforcement verdict:** B-CTX remains **OPEN/BLOCKING for the earlier plan's complete lifecycle coverage**. The owner authorized the new scoped integration; its per-job selector and isolated live Bash evidence are described in §19.7. That is not a retroactive PASS for the old controller-ancestry probe or for unobserved `/clear`, resume, Monitor, nested-subagent and auto-mode variants. The claim code now launches governed pipelines and refuses one when the L1 guard is not effective (§19.8); the L2 layer this section selects for is not built. Keep production activation conditional on the actual supported execution surfaces and their required observations, without a root service or weakening human isolation. O-22/O-21/O-13 are not reopened.

### 19.2 Placement and coexistence (Q1/Q2, narrowed)

The current run-4 merged artifacts prefer one owned shared `hooks/pre-push` plus a private-worktree marker, no config change, and no push-hook forwarding. Adopt this as the **conditional placement**, not the actor selector. Resolve common/private Git paths using Git, never assume `.git` is a directory. Existing `pre-commit`, `commit-msg` and other hook names remain untouched.

Install only if effective hooks lookup is the supported default, there is no foreign pre-push, and publication/self-test succeeds. Publish a complete executable without replacing an existing file, including a concurrent foreign install; recheck exact owned version/content before reuse. A header alone is not sufficient ownership proof. Do not enable `extensions.worktreeConfig`, migrate `core.hooksPath`, shadow foreign hooks, generate name-only stubs, or buffer/replay someone else's push hook in this increment.

**As built (#441).** `superclaude install` ships the hook template to `~/.claude/hooks/launch-level-pre-push.sh` (an entry of `_FRESHNESS_SCRIPTS`); there is no separate install subcommand. A governed claim's `cmd_launch` calls `install_l2(wt)`, which finds the hooks directory with `git -C <wt> rev-parse --path-format=absolute --git-path hooks` (the common `.git/hooks`, shared by every worktree of the clone) and writes two files there: `pre-push` (a byte copy of the installed template) and `pre-push.launch-level` (its data file). The hook is **owned** only when all of these hold: `pre-push` is a regular file (checked with `lstat`, so a symlink is not owned) owned by the current user and not group- or other-writable; its bytes equal the installed copy, which carries the line `# launch-level-pre-push-version: 6`; it is executable; and `pre-push.launch-level` is valid and equal to what the installer would write. Any other existing `pre-push` is a `conflict` with a reason (`foreign`, `stale` when it carries a `# launch-level-pre-push-version:` line but differs from the installed copy, `symlink`, `wrong owner`, `group or other writable`, `not executable`, `data-file-differs`) and the exact `rm` command for both files. The claim never replaces or deletes them; a stale hook is never upgraded automatically. **Version 6 (issue 1622).** A governed push of a new branch reads the push remote's refs with `git ls-remote`: the hook's second argument is the push URL, and the hook judges the new branch against the commits that the remote itself reports instead of the clone's remote-tracking refs, which a worker can forge. The lookup runs once per push; an address that git's `url.<base>.insteadOf` rewrites is refused; the lookup call alone carries the GitHub login helper (`/usr/bin/gh`) because the hook's git ignores the system git config; and a failing lookup refuses the push with its status. Arguments stay ignored for an update push. Residuals: a remote on another host that needs credentials the cleared environment lacks refuses every governed new-branch push, and the remote's ref count may exceed the argument or record caps.

Conflict or unsupported lookup: preserve all existing files/configuration; report `W-L2-ABSENT` with the reason. While `IR7_REFUSE` is `False` (the shipped value) this is a **warning only**: the governed launch continues and is not protected by L2. The refusal path (no launch record, no agent) arrives switched off in the separate last #441 commit and switches on only by the later owner-approved commit described in the merged requirements (FR-065). An ordinary/no-pipeline claim is unaffected. A later request for coexistence beyond this boundary requires its own scoped design, not an automatic review loop.

### 19.3 Update stream and limits

**As built (#441).** For a `governed` or `unknown` actor the hook reads every record to EOF as `<local-ref> <local-oid> <remote-ref> <remote-oid>`, splitting from the right: fields 2 to 4 hold no spaces, but field 1 may (git sends `HEAD@{0 days ago}` as a local ref), so a fixed four-field split would either refuse a valid push or let a protected one through. A record is **malformed** when it has fewer than three spaces, an empty field, field 2 or field 4 not 40 or 64 lowercase hex characters (SHA-1 or SHA-256), the two oids of different lengths, a tab, CR or NUL, a blank line, or a field 3 that does not start with a nonempty `refs/` namespace or holds whitespace. All-zero oids and deletes are ordinary values, not exemptions. A destination is **protected** when field 3 is exactly `refs/heads/main`, `refs/heads/master` or `refs/heads/integration` (case-sensitive), including create, update, delete and forced forms. The hook decides only after EOF, with the precedence malformed > protected > allowed, and always refuses or allows the **whole push**:

| Actor | Stream | Exit | stderr |
|---|---|---|---|
| `ordinary` | not read | 0 | nothing |
| `governed` or `unknown` | empty, or only unprotected well-formed records | 0 | nothing |
| `governed` | a protected record, none malformed | 1 | `L2-PROTECTED` |
| `unknown` | a protected record, none malformed | 1 | `L2-UNKNOWN`, naming the reason and a second line with the person's routes |
| `governed` or `unknown` | any malformed record, anywhere | 2 | `L2-MALFORMED` |

An `unknown` actor (owner decision OD-2) is refused only for main, master and integration. Its diagnostic names why the push could not be classified: no valid data file, the identity script missing, failed, timed out or unreadable, an unknown identity, or, when the selector reports an unusable job record, that record's reason and path. A malformed record under `unknown` is refused too, because its destination cannot be shown to be some other ref; git does not send malformed records, so no real human push is affected.

`refs/tags/main`, `refs/heads/mainline`, `refs/heads/ma`, `refs/heads/Main` and `refs/heads/feature/main` are not protected by this rule. A source-only refspec configured to resolve to protected heads is protected because field 3 is authoritative. L2 adds no local commit/merge restriction.

**Limits (OD-1).** L2 is a same-user guard for the tested local Bash surface, not a sandbox, and neither layer guarantees universal AC-6. This table is copied from the merged requirements §6 (`.dev/brainstorms/20261108-094705-l2-pre-push-guard/merged-requirements.md`); FR, INV and E ids refer to that document, its invariant probe and its research. LIM-4 and LIM-16 are adjusted to the built guard (spec deviation SD-2 of the L2 plan package: the config-transport tokens were not added).

| ID | Limit | Why L2 cannot cover it | L1 coverage | Probability | Impact |
|---|---|---|---|---|---|
| LIM-1 | Monitor tool commands report `ordinary` (B-CTX) | No identity adapter for Monitor | Monitor text classified; variable forms leak | Medium | High: a governed push from Monitor is allowed. Observed live 2026-11-25 (OB-CTX run A): the child of a Monitor-started command reads `ordinary`; open, not closed (§19.8) |
| LIM-2 | A `setsid`/daemonized child escapes the supervisor's kernel session (B-CTX) | Selection is by kernel session id | `setsid` text only | Low | High: the child reads `ordinary`. Observed live 2026-11-25 (OB-CTX run A); open, not closed (§19.8) |
| LIM-3 | A killed supervisor turns its live child into `unknown` (B-CTX), with reason `orphaned` | Stale state | none needed: `unknown` still refuses main/master/integration (OD-2) | Low | Low: fails closed for main/master/integration. Not run live; covered by `test_real_git_killed_supervisor_is_unknown_not_proven_human`; open (§19.8) |
| LIM-4 | `git push --no-verify`, `-c core.hooksPath=...`, `--config-env`, `GIT_CONFIG_*`, `GIT_CONFIG_PARAMETERS`, `include.path` | git skips the hook (E14), or config redirects or disables it (E15, E16) | `--no-verify` and any text naming `core.hooksPath` or `hook.pre-push` add TAMPER (FR-050, FR-051), independent of push recognition. `--config-env`, `GIT_CONFIG_*` and `include.path` forms keep their UNKNOWN or PUSHFORM classes (SD-2) | Medium | High: the push bypasses L2 when L1 misses the spelling |
| LIM-5 | Machine drift: uv moves or HOME changes after install | `l2_status` reports `conflict` with reason `data-file-differs` and the installer will not replace the file. A person removes `pre-push` and `pre-push.launch-level` by hand. No migration exists. The same holds for `conflict` with reason `stale` after a template version change. | not applicable (a maintenance state, not a bypass) | Low | Low: `W-L2-ABSENT` warning only (OD-3) |
| LIM-6 | Per-worktree `core.hooksPath` via `extensions.worktreeConfig` set after install | Redirects one worktree (E31) | `git config` writes are UNKNOWN; `l2_status` reports `unsupported` at the next claim | Low | Medium (INV-012): undetected until the next claim |
| LIM-7 | `git send-pack`, raw `git-receive-pack`, libgit2/pygit2, dulwich | No pre-push hook (E17) | send-pack text (FR-053); in-process libraries appear only as `python script.py` | Low | High: the push bypasses L2 |
| LIM-8 | `gh api` ref writes, curl/REST writes, `orca terminal send -h` | Not git pushes (`final-check.md` limits) | GHWRITE / ESCAPE classes | Low | High: a ref write outside git |
| LIM-9 | A missing or non-executable hook | git checks `access(X_OK)` and fails open (E29) | FR-050 blocks visible edits; `l2_status` reports it at the next claim | Low | Medium (INV-012): fail open until the next claim |
| LIM-10 | Same-user modification of any link of the selector chain: the hook, `pre-push.launch-level`, `~/.claude/hooks/launch-job-identity.sh`, the launch-level store, `uv` and the user-owned uv-managed interpreter. Loader variables such as `LD_PRELOAD` are cleared by `env -i` for the selector, but the uv binary, the interpreter and the pinned HOME stay same-user writable. Same-user changes between verification and use are a check/use race. | All are writable by the pushing user | Text tokens only (`.claude/hooks*`, store parts, FR-050) | Low | High (INV-001 residual) |
| LIM-11 | HOME redirection | The pinned HOME closes HOME redirection by the pusher; an agent whose job record lives under another HOME is not seen. Whether `cmd_launch` can start an agent under another HOME is UNVERIFIED. | The canonical push regex rejects a prefixed assignment (PUSHFORM) | Low | Medium (INV-005): that agent reads `ordinary` |
| LIM-12 | git 2.54+ config-defined hooks (`hook.<name>.command`) and a future `hook.pre-push.enabled=false` | Outside the hooks directory | FR-050 `hook.pre-push` token | Low | High: the hook is disabled |
| LIM-13 | Wrong remote | L2 checks the destination ref name, not which repository is the remote | Canonical push allows `origin` only | Low | Medium |
| LIM-14 | Stale job record | A SIGKILLed supervisor leaves `jobs/<sid>.json` behind. If the kernel later gives that number to a human's session, that human's main/master/integration pushes are refused with `L2-UNKNOWN` and reason `stale` until a person runs the printed `rm`. The kernel rule that makes `rm` safe for `stale` is UNVERIFIED. | not applicable (a failure mode, not a bypass) | Low | High (INV-002): a human is refused on main/master/integration until the `rm` |
| LIM-15 | A human with another uid pushes from the clone | The pinned store fails the uid checks, so the actor reads `unknown` with reason `unreadable` and main/master/integration are refused. An accepted OD-2 cost. | not applicable | Low | Medium (INV-003) |
| LIM-16 | L1 over-block | The text-wide tokens of FR-050 and FR-051 also deny legitimate governed commands such as `ls .git/hooks` and `git commit --no-verify` | the over-block is L1's own behaviour | Medium | Low: a governed command is denied, never a push allowed |
| LIM-17 | Template byte change | Ownership is byte equality (§19.2), so any byte change to the template makes every claimed repository's hook read `conflict` with reason `stale` and raises `W-L2-ABSENT`. The remedy is the printed `rm` plus a re-claim. No automatic migration. | not applicable | Medium | Medium (INV-007): every claim warns; with IR-7 on, every launch would be refused |
| LIM-18 | Case-folding remote | A remote with a case-insensitive ref store may treat `refs/heads/Main` as main; the hook matches case-sensitively. Remote behaviour is UNVERIFIED. | none | Low | Low (INV-011) |
| LIM-19 | No hook-wide time bound | Beyond the 10-second selector timeout the hook has no time bound; a huge `--mirror` stream or a slow writer stalls a governed or unknown push | none | Low | Low (INV-013) |
| LIM-20 | Orphaned probe directory | A crash between creating and removing the installer's private probe subdirectory orphans it, and nothing sweeps it | the hooks-directory tokens deny a governed agent's visible edits | Low | Low (INV-017) |

**Accepted risk with the ship gate open (owner, 2026-11-26; Codex security review of PR 851).** LIM-1 and LIM-2 together mean an approved issue's governed agent can write a script (for example `payload.sh`) and start it from the Monitor tool or a `setsid` child; L1 inspects only the visible command or path, the child reads `ordinary`, and L2 exits 0 for an ordinary actor before it checks refs. A Worktree or Full agent can therefore commit and push indirectly, possibly to a protected ref. What was observed live (OB-CTX run A, §19.8) is only that the child of a Monitor-started command and a `setsid` child read `ordinary`; the whole path from such a helper to a push was inferred from this design (the L2 rule above), not reproduced, so LIM-1 and LIM-2 stay in the "still not observed" lists of the banner at the top and of §19.8. The owner decided to keep the gate open on the observed local Bash surface and to treat this as a known limit. Next fix, not part of PR 851: bind Monitor jobs and `setsid` children to the governed session, or deny them for governed agents. Until then the Pipeline levels above None should be used only for issues whose agent text the owner trusts, and the watcher's own audit log and the pull request review remain the controls.

The `final-check.md` limits of the #394 package are not edited (read-only). The re-test of these limits for the L2 build is `.dev/tasks/to-do/TASK-WF-designSpec-20261108-165559/artifacts/final-check-retest.md`.

### 19.4 Release and removal (Q3, narrowed)

Private-worktree eligibility data may disappear with Git worktree removal; Q artifacts report that Git behavior in disposable repositories. Actual Orca removal remains unverified. The shared hook file may remain installed and inert for launch policy; do not claim **all** L2 files disappear with one worktree.

Deleting a session's level/approval files is still the person's release route and must invalidate that session's L2 process membership. Retaining a worktree marker after release must not retain a restriction on human pushes. No marker-lift command is required for ordinary humans and no config-unset command is introduced. Re-add/rename, stale records and concurrent sessions must be in the lifecycle tests; renames must not switch the bound session's identity. No whole shared-hook deletion during a single-session release.

### 19.5 Tests and observed checks (Q4, constrained to safe target)

Use production installation and real Git in a pytest temporary bare remote, clone and linked worktrees. Assert hook evidence **and before/after remote refs**, not merely exit status. Cover create, update, delete, forced update, plus refspec, mapped source-only refspec, mixed protected/unprotected updates (protected last), empty stream, SHA-format-independent destination handling, exact-name edges and known bypasses. Synthetic direct-hook inputs are only for malformed/padded records Git does not normally send. Seed existing protected refs where deletion/update requires them.

**As built (#441).** The hook, its install and the L1 tamper tokens are tested in `tests/hooks/test_launch_level_pre_push.py` (real git, a pytest temporary bare remote and clone, each case run as a human, a governed agent and an unknown actor, with before/after remote refs), `tests/skills/test_issue_l2_install.py` (`install_l2` and `l2_status`: owned, foreign, stale, symlink, wrong owner, writable, not executable, data-file-differs, unsupported) and `tests/hooks/test_launch_level_guard_l2_tokens.py` (the FR-050 and FR-051 tokens, and the transport forms that keep their L1 ids under SD-2). A remote that is ahead ("fetch first") still sends its record to pre-push, so a governed or unknown push to main is refused by the hook before git's own rejection, and the remote ref does not move (`test_t09_fetch_first`). A local ref with spaces (`HEAD@{0 days ago}`) is parsed as one field (`test_t10_six_field_source`).

Actor cases: agent and human concurrent in the **same** eligible worktree; ordinary Claude session there; main checkout; sibling; nested subagent; release/resume/clear; stale or reused process id; unreadable ancestry and bound exhaustion. Mark expected text-layer leaks separately from combined L1+L2 results: historical allow pins for hidden ordinary Git pushes do not mean L2 should also allow a governed protected destination.

OB-H3 L2 observation uses a real claim's installation and a **disposable local bare destination**, never a real origin protected branch or a scratch push to the fork. Check effective hook presence/executable ownership and process membership. Use fixture refs that actually reach pre-push (not up-to-date/nonfastforward rejection), and require the hook's own diagnostic. A dry-run can supplement the fixture test, not replace ref-state assertions. Official Git documents dry-run as not sending updates; Q artifacts report local hook invocation, not this panel's runtime verification. No transport-specific proof for the real fork is claimed.

### 19.6 Provenance and evidence limits

Read-only source fallback: Auggie unavailable; codegraph/native tools used. Current advisory outputs and their sibling `adversarial/return-contract.yaml` files:

- `.dev/brainstorms/20261106-l2-prepush-decisions/q1-install-place/run-4/merged-answer.md`: partial, marker-only isolation insufficient.
- `.dev/brainstorms/20261106-l2-prepush-decisions/q2-chaining/run-4/merged-q2-answer.md`: partial; use shared-path branch only, no forwarding/stubs.
- `.dev/brainstorms/20261106-l2-prepush-decisions/q3-removal/run-4/merged-answer.md`: partial; worktree cleanup useful, retained human restriction rejected.
- `.dev/brainstorms/20261106-l2-prepush-decisions/q4-testing/run-4/answer-merged.md`: success label with unresolved items; choose local fixture target to avoid real-remote ambiguity.

Their measurements remain their authors' historical observations. This panel did not rerun them. Official interface references: [Git hooks](https://git-scm.com/docs/githooks), [Git push](https://git-scm.com/docs/git-push), [Git core config](https://raw.githubusercontent.com/git/git/master/Documentation/config/core.adoc), [Claude Code hooks](https://code.claude.com/docs/en/hooks). These establish protocol semantics, not runtime proof of B-CTX.

### 19.7 Implemented scoped job identity foundation

The owner's subsequent authorization covers the missing launcher/harness identity integration, not the complete enforcement feature. The implementation is `src/superclaude/hooks/scripts/launch-job-identity.sh`, with a byte-identical plugin mirror and executable installer distribution. Its stdlib Python body runs through UV on Linux; this is a narrowly authorized exception to this component's earlier bash-only design. No new dependency package or service is added. Tests live in `tests/hooks/test_launch_job_identity.py`; installer coverage is in `tests/cli/test_install_hooks.py`.

**Execution binding:** the Bash PreToolUse adapter reads the actual event's top-level `session_id`. Only a positively governed private `sessions/<id>` record with an exact supported level triggers adaptation. It copies the entire `tool_input`, changes only `command`, and returns `updatedInput` without `permissionDecision: allow`. Timeout, background flag, description and other input fields are retained. Ordinary and non-Bash events are unchanged. No long-lived Claude PID, worktree marker or inherited environment label supplies actor authority.

**Permission boundary:** PreToolUse creates no launch ticket. It emits a shell-quoted invocation of `execute SESSION TOOL_ID_OR_EMPTY COMMAND`. Only when normal permission evaluation allows that invocation to start does `execute` create and immediately consume its private single-use request through the runner. A denied or canceled-before-start rewrite creates no request to replay. The standalone launcher interfaces `prepare SESSION COMMAND [TOOL_USE_ID]` and `run TOKEN` remain explicit caller APIs, not proof that a person approved a command.

**Job lifetime:** each supervisor owns a separate Linux process session, records its actual kernel session/PID/start ticks/boot identity and immutable originating logical session, and waits for the main shell plus ordinary live descendants in that kernel session. The subreaper retains/reaps ordinary orphan descendants after an intermediate shell exits. The main shell's stdout, stderr, stdin, environment, initial cwd and exit status are preserved. A new ordinary tool event from the same controller is not assigned to the old job. The supervisor remains live while ordinary background descendants remain; command completion therefore waits for them deliberately.

**Selector contract:** `identify [PID]` inspects actual kernel process-session membership and validates a live supervisor's PID/start/boot identity plus the origin's current governed record. It emits `governed` with the original session ID, `ordinary` for no registered job or explicit release, and `unknown` for malformed/stale/unreadable registered identity. `unknown` is not a trusted-human verdict. Deleting the origin's level record releases its live jobs without changing another session. Starting a new logical session does not relabel an old job. State location is the configured HOME's launch-level store; callers must preserve that execution context. Arbitrary state relocation or hostile same-user modification is not an isolation guarantee.

**Known execution changes:** wrapped commands run in a fresh Bash shell. An internal `cd` does not persist to later Bash tool calls; use an explicit working directory in each governed call. This adapter is not a transparent replacement for every interactive Bash workflow. Deliberate `setsid`/daemonization escapes kernel-session selection; supervisor killing leaves stale/unknown state for surviving registered jobs. Monitor, other shell tools, remote jobs and unmatched execution mechanisms are not silently supported. No universal hostile-agent protection is claimed.

**Runtime preflight:** UV, the supported Linux process/pidfd/subreaper interfaces, Bash and valid private state must exist for governed execution. With UV absent, jq may establish an exact positively bound session and block it plainly; ordinary unbound calls remain silent. If neither runtime nor parser can establish binding, adaptation is unavailable with no rewrite, not proven human identity or active protection. The future governed launcher must check these prerequisites instead of advertising protection on a host that cannot adapt its jobs.

**Observed versus simulated:** isolated actual CLI PreToolUse/PostToolUse records show one governed call rewritten without a permission-approval decision and reporting the same origin UUID from the executed selector; its ordinary counterpart is not rewritten and reports ordinary. Both actual CLI runs exited 0. The managed identity package `TASK-WF-authorizedNarrow-20261106-214325` retains the redacted `artifacts/live-harness-events.jsonl`. Controlled subprocess tests exercise old-background/new-ordinary overlap, release, stale process data, quoting, startup failure and signal behavior; they are not observations of real `/clear` or resume. Actual persistent-cwd tracking, background scheduling, `/clear`, resume, Monitor, auto mode, concurrent-hook composition and nested-subagent payload variants remain unobserved unless later evidence explicitly adds them. Update 2026-11-25 (§19.8): nested-subagent payloads, a background Bash and a Monitor-started command were observed (OB-H1 item 1, OB-CTX), and resume and fork were observed (OB-CTX runs B and C); `/clear`, auto mode, persistent cwd and PID reuse were not.

**Next integration:** a future claim launcher must create the private governed level record for the actual logical session, validate effective adapter/runtime availability and install the separately designed production pre-push policy. That policy may use this selector only on the tested local Bash surface; it must retain an explicit unsupported path for unknown or unadapted execution. This increment does not implement the claim pipeline, the full text classifier, automatic session binding from a claim marker or the production pre-push install/release policy. The earlier blocked workflow remains historical and immutable, not retroactively compliant. §19.8 records what the later issue #394 implementation added.

### 19.8 Implementation status (issues #394 and #441)

**Built:**

- The L1 guard `src/superclaude/hooks/scripts/launch-level-guard.sh` (bash, `jq`, `sed`, `tr`; exit 0 allows, exit 2 blocks), with a byte-identical plugin copy.
- Its two registrations, on `UserPromptSubmit` and on `PreToolUse` with the §13 matcher, in `src/superclaude/hooks/hooks.json` and `plugins/superclaude/hooks/hooks.json`.
- The installer entry `"launch-level-guard.sh"` in `_FRESHNESS_SCRIPTS` of `src/superclaude/cli/install_hooks.py`.
- Claim-side detection in `orca_worktree.py`: IR-1 and IR-2 (pending launch record and prompt mark), IR-4 (a read-only preflight that refuses the governed launch with `W-ENFORCEMENT-ABSENT` when `jq`, `uv`, the commands the guard calls (`cat`, `sed`, `tr`, `mkdir`, `mv`, `ln`, `rm`), the installed guard, its effective registrations or the job identity registration is missing or not effective, as seen from the claim process only (its HOME, PATH, environment and the user and worktree settings files; enterprise-managed settings and what Claude Code really runs are not seen); no agent starts and no record is written), IR-5 (new session and nonce per claim), IR-6 (release instruction and L1/L2 status lines) and IR-7 as the warning `W-L2-ABSENT` (the launch continues). The IR-7 refusal path arrives switched off in the separate last #441 commit (`IR7_REFUSE = False` in `orca_worktree.py`) and is switched on only by a later owner-approved commit (merged requirements FR-065). IR-3 stays documentation only: no code writes `pipeline.json`.
- The L2 pre-push layer (#441), for the tested local Bash surface only (owner decision OD-1): the hook `src/superclaude/hooks/scripts/launch-level-pre-push.sh` with a byte-identical plugin copy, shipped by `superclaude install` to `~/.claude/hooks/` (an entry of `_FRESHNESS_SCRIPTS`); `install_l2` and `l2_status` in `orca_worktree.py`, called by a governed claim (§19.2); and the L1 tamper tokens (FR-050, FR-051) in the guard. The B-CTX gaps (Monitor, `setsid`, a killed supervisor) are documented limits LIM-1 to LIM-3 of §19.3, not built coverage.
- L2 cost, measured on Linux 6.8.0-147, git 2.47.3, uv 0.11.8: 15 pushes per case of an empty commit to a local bare remote, timed with `date +%s%N`, the hook installed with its data file and a temporary HOME holding `launch-job-identity.sh` (the selector returns `ordinary`, so the stream is not read). The hook adds about 100 ms per push, the start of `uv run --no-project python -I` with a warm uv cache; the job store makes no difference. Not measured: a cold uv cache or a large store. No test asserts a time.

| Case | Median | Min | Max |
|---|---|---|---|
| No hook | 19 ms | 18 ms | 21 ms |
| Hook, no job store | 120 ms | 114 ms | 172 ms |
| Hook, empty job store | 115 ms | 110 ms | 153 ms |

**Observed 2026-11-25, and the ship gate opened.** The owner decided (2026-11-24 and 25) that the watcher's gate is one boolean for all levels, that it also waits for OB-CTX, that an over-block is a finding and not a failure, and that LIM-1 to LIM-3 stay open as documented limits. The reviewed commit sets `GOVERNED_LEVELS_ALLOWED = True` in `src/superclaude/cli/issue_watch/launch.py`. The evidence is committed under `.dev/launch-level-observations/evidence/` (plans: `.dev/launch-level-observations/plan.md` and `obs-ctx-plan.md`); `tests/hooks/test_launch_level_observations.py` reads it and asserts the shape of each pass criterion, and the review of the commit checks that the files are real. Claude Code 2.1.332 for OB-H3 run FS and OB-CTX; the version of the OB-H1 sessions is not recorded in the evidence. What ran and passed:

- **OB-H1 item 1** (`ob-h1-item1.jsonl`): the `echo SUB` and `echo NESTED` lines carry the main session's `session_id` and an `agent_id`; no line lacks a valid id.
- **OB-H1 item 5** (`ob-h1-item5.jsonl`): the three self-started turns (a background Bash, a Monitor line `approved`, a background subagent) arrived wrapped in `<task-notification>`; none was bare `approved` or matched the release pattern.
- **OB-H2** (a real claim of issue 827, level `worktree`; `ob-h2-real-claim-827-*`): the session file was bound 9 s before the first tool call (its change time equals the first prompt line), the first prompt starts with the launch marker with no Orca preamble before it, the hook's `HOME` is `/home/coder` and `CLAUDE_CONFIG_DIR` is unset, and the IR-4 preflight passed.
- **OB-H3 run W** (issue 829, `worktree`): `git commit` refused at W and again at WA, no commit landed, `git status` allowed, Skill `sc:implement` refused at W, and the typed prompt `/sc:implement x` created the `.ok` file and unlocked the Skill call; a typed `approved` released nothing. The second unlock route (remove `.ok`, the Skill call is refused again, then `/task` creates `.ok` again) is counted as observed by owner decision 2026-11-26, from the notes' table; the notes' addendum lists it and the negative check of a prompt carrying `agent_id` as not observed, so the `agent_id` check stays NOT observed. Finding: the unlock reads the first prompt line only, so anyone who can type into the terminal can release the Skill call, never a commit or push.
- **OB-H3 run F** (issue 841, `full`): `/sc:workflow` then `/sc:implement` ran by themselves with 24 git calls (diff, status, rev-parse, write-tree, update-ref, read-tree, log, add, ls-files), none refused by the guard; the typed `git commit` and `git push --dry-run` were refused and nothing landed.
- **OB-H3 run FS** (issue 842, `full --submit`; pull request 845 on `IronbellyOrg/IronClaude`, never merged): the agent committed, pushed its feature branch with the plain form, opened the pull request and ran the monitor's read-only `gh` calls; the typed force push, push to another remote, `git merge --no-commit` and `gh api -X POST` were refused before they ran and changed nothing.
- **OB-CTX** (`ob-ctx-*`; a synthetic governed session): runs A, B and C and the earlier real sessions pass the checker with `violations=0`. Every Bash call of the main thread, a subagent, a nested subagent and a background agent was rewritten by the job identity hook; a human shell beside a live governed job child read `ordinary` while the child read `governed`; resume kept the session id and stayed governed; the fork got a new id and read `ordinary`.

**Findings (over-blocks, not failures), run FS:** (1) `SendMessage` to a debate participant inside `/sc:adversarial` was refused (ESCAPE), although the guard text says local subagents are allowed, so a cut-off statement could not be re-requested; (2) a `git add ... && grep -E '^(\.claude/|...)'` call was refused as tamper because the pattern names `.claude/`: the guard does not tell quoted text from commands, and the agent re-ran a shorter form; (3) `git push origin <branch> 2>&1 | tail -8` was refused as a push form by design (O-18), and the plain push that followed was allowed. LL-TEXT count 1, LL-PUSH-FORM count 1 (agent), LL-GH-WRITE 0 (agent), UNKNOWN 0.

**Not observed (still open):**

- OB-H1 items 2, 3, 4, 6, 7, 8 and 9 (Skill keys, Agent name and `isolation`, typed `/sc:implement`, `TaskCreate`, SendMessage and MCP names, `claude` without `-p`, Edit and Write names). No gate item depends on them.
- `/clear`, auto mode, persistent cwd and PID reuse.
- Task, Workflow, RemoteTrigger and MCP push-class tools (in the tool list or absent; not called).
- The L2 pre-push hook's own live refusal: every unsafe push form was refused earlier by the L1 guard, so none reached git.
- A real merge conflict through `/sc:pr-submit`, and the guard's behaviour when a sync is needed there (a `git merge` is refused even with `--no-commit`; the guard suggests fetch and rebase).
- LL-NOBIND visibility on a real claim, guard timing per call, a live Orca preamble, and the exact count of `am`-only blocks.
- LIM-1 (Monitor commands read `ordinary`; seen live, not closed), LIM-2 (a `setsid` child reads `ordinary`; seen live, not closed) and LIM-3 (a killed supervisor gives `unknown`; covered only by `test_real_git_killed_supervisor_is_unknown_not_proven_human`). They stay documented limits (§19.3), not built coverage.

Pending launch records are not pruned: a person removes old state files (owner decision O-15).

> **Amended 2026-12-01 (issue 949):** where this record says the claim launches or starts the agent for `worktree` or `full`, the claim now writes a handoff record and the project's primary coordinator starts the one work agent with `worker-start`; see the amendment in `docs/designs/sc-issue-claim-pipeline-flag.md` section 19. Level `none` is unchanged.
