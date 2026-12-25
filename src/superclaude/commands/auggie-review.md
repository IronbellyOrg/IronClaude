---
name: auggie-review
description: "Code review for PRs, local diffs, or file snapshots by the session's own model, grounded with code search — narrow bugs + architectural risks + anti-patterns, with auto-posted PR review and optional remediation handoff"
category: quality
complexity: advanced
mcp-servers: [litellm, codegraph]
personas: [analyzer, architect, security, qa, refactorer]
argument-hint: "[<PR-num|PR-URL>|--diff <base>...HEAD|--snapshot <path>] [--focus security,architecture,quality,performance,all] [--depth quick|standard|deep] [--force] [--post-pr|--no-post-pr] [--remediation-offer|--no-remediation-offer] [--revagent opus|sonnet|haiku|fable]"
---

# /sc:auggie-review - Grounded Code Review

## Triggers

**Explicit only** — this command does NOT auto-activate from conversational keywords like "review", "audit", or "check". It activates only via:

1. **Direct invocation**: User types `/sc:auggie-review ...`
2. **Programmatic call**: Another `/sc:*` command invokes the `sc:auggie-review-protocol` skill directly

The trigger discipline exists because deep reviews are expensive (the session's model reads the whole change, and a deep review adds a second reviewer) and false-positive activation in mid-conversation wastes user time. See "Boundaries → Will Not" below.

## Required Input

**MANDATORY**: One of the following review targets:

- **Remote PR**: `<PR-number>` or `<PR-URL>` (resolved via `gh pr view`)
- **Local diff**: `--diff <base-ref>...HEAD` (or implicit `--diff origin/<default-branch>...HEAD` if no target given and a dirty working tree is detected)
- **File snapshot**: `--snapshot <path>` (single file or directory; no diff, full-content review)

**STOP** if none of the above are resolvable. Do not invent a target.

## Usage

```bash
/sc:auggie-review 62                                    # Review PR #62 (auto-detect repo)
/sc:auggie-review https://github.com/org/repo/pull/62   # Review PR by URL
/sc:auggie-review --diff origin/<development-branch>...HEAD      # Review local branch changes; <development-branch> is the development role in .github/branch-roles.conf
/sc:auggie-review --snapshot src/superclaude/cli/coord_standing/       # Review a subtree (no diff)
/sc:auggie-review 62 --focus security,architecture      # Focus areas only
/sc:auggie-review 62 --depth deep --no-post-pr          # Deep review, do not post to PR
/sc:auggie-review 62 --depth deep --revagent sonnet     # Deep review; internal reviewer agent runs on sonnet
/sc:auggie-review 62 --depth deep --revagent opus       # Deep review; internal reviewer agent pinned to opus
```

## Options

| Flag | Default | Description |
|------|---------|-------------|
| `--focus` | `all` | Comma-separated subset of `security,architecture,quality,performance,anti-patterns,tests,docs,all` |
| `--depth` | `standard` | `quick` (find users of the changed names; 3 search calls per chunk pass), `standard` (find users of the changed names outside the diff and read them; 8 search calls per chunk pass), `deep` (as standard with 12 search calls, plus an independent pass by the `auggie-reviewer` agent and a cross-check) |
| `--force` | off | Review a change of over 5000 counted lines in chunks and leave nothing out; without it such a change is narrowed or the review stops |
| `--post-pr` | `true` when target is a PR | Auto-post the markdown report as a `gh pr review --comment`. Inline comments for `Critical` and `High` findings via `gh api`. **No confirmation prompt — the user opted in by invoking the command on a PR.** |
| `--no-post-pr` | — | Generate the report only; do not touch GitHub |
| `--remediation-offer` | `true` | After the review completes, offer to chain `/sc:design` → `sc:workflow` → `/sc:reflect --mode pre` → user-run `/sc:implement` → `/sc:reflect --mode post` |
| `--no-remediation-offer` | — | Suppress the remediation chain offer |
| `--output-dir` | `.dev/reviews/<target-slug>-<timestamp>/` | Where to write the markdown report, the findings files and the audit log; the raw diff, the numbered copies of the reviewed files and the search results go to the ignored `.dev/evidence/` |
| `--revagent` | unset: reviewer agents use their frontmatter model | Model for the INTERNAL review-agent spawns only (the `--depth deep` `auggie-reviewer` pass and any re-spawn of it); it does not change the lead session model. Accepted: `opus`, `sonnet`, `haiku`, `fable`. These are the native Agent tool `model` aliases; a missing value or any other value (e.g. `connect`, a full model ID, a gateway alias) STOPs with an error before any work, and never falls back to the default. `--revagent` picks the request alias; which concrete model an alias resolves to is Claude Code / gateway configuration (e.g. `ANTHROPIC_DEFAULT_SONNET_MODEL`, a LiteLLM alias), and `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` overrides per-invocation models. At `--depth quick` or `standard` no internal reviewer runs, so the flag only prints a WARN |
| `--unattended` | off | Worker mode for a coordinator; applies only as a standalone argument token. It implies `--no-post-pr` and `--no-remediation-offer`. Behaviour is in `## Unattended mode`; without it nothing changes |
| `--report-dir` | — | With `--unattended`: the directory that holds the worker contract and the report, instead of `--output-dir`, never both |

## Behavioral Flow

The full multi-wave protocol lives in the skill. The command file performs only:

1. **Parse arguments** → resolve target type (PR / diff / snapshot) and validate `--revagent`: a missing or unsupported value STOPs here, before step 2 environment checks
2. **Validate environment** → repo is a git working tree, `gh` authed (if PR target)
3. **Hand off to the skill** via the Activation section below
4. **On skill return**, surface the report path, PR URL (if posted), and remediation-chain prompt (if enabled)

## Activation

**MANDATORY**: Before executing any protocol steps, invoke:
> Skill sc:auggie-review-protocol

Do NOT proceed with protocol execution using only this command file. The full behavioral specification — input collection, the review pass, finding validation, severity rubric, PR posting, remediation handoff — is in the protocol skill.

## MCP Integration

- **litellm (Augment code search)**: `mcp__litellm__augment_code-augment_code_search` gives background about pushed code of one branch; a result is a lead, never proof about the change under review, and a missing or failing search does not stop the review
- **codegraph**: caller and definition cross-check when validating `file:line` citations (then Read); only when the index is fresh and the checkout holds the reviewed version, guide `~/.claude/CODEGRAPH.md`
- **Native Read / Grep floor**: Cross-reference when validating file:line citations against actual code (Grep for the definition, then Read the range; Grep with a word-boundary pattern for references, then Read the call sites)

## Tool Coordination

- **Bash**: Run only the commands that the `allowed-tools` line of the `sc:auggie-review-protocol` skill lists
- **Read / Grep / Glob**: Read the change and validate file:line citations against actual files
- **mcp__codegraph__codegraph_status / _search / _node / _callers**: one readiness check, then definition and caller cross-checks of cited lines
- **`mcp__litellm__augment_code-augment_code_search`**: Codebase queries about pushed code while reviewing and while validating findings
- **Write**: Emit the findings files, the markdown report and the audit log under `--output-dir`
- **Task**: Spawn the `auggie-reviewer` agent for the `--depth deep` cross-check pass (protocol Wave 2 step 5), passing the `model` parameter when `--revagent` is set

## Examples

### Review a PR by number (most common)

```text
/sc:auggie-review 62
# - Review pass: the session's model reads the diff and the reviewed files, with code search as background → findings files
# - Each file:line is validated against the reviewed commit, then deduped and severity-tagged
# - Markdown report written to .dev/reviews/pr-62-<ts>/REVIEW.md
# - Auto-posted to PR #62 as a review comment (default)
# - Inline comments attached for Critical / High findings
# - Prompts user: "Run /sc:design → sc:workflow → /sc:reflect → /sc:implement chain on these findings?"
```

### Review uncommitted local changes

```text
/sc:auggie-review --diff origin/<development-branch>...HEAD --no-post-pr   # <development-branch> is the development role in .github/branch-roles.conf
# - Same protocol, but target is git diff, no PR posting
# - Useful pre-commit / pre-push self-review
```

### Snapshot review of a module (no diff)

```text
/sc:auggie-review --snapshot src/superclaude/cli/coord_standing/ --focus architecture,anti-patterns
# - Full-content review of the subtree, no diff baseline
# - The session's model reads the files in the working tree and grounds every finding in them
```

### Remediation chain

```text
/sc:auggie-review 62
# After report posts, user accepts the remediation offer:
#   1. /sc:design <report-path> --type architecture --format spec  → remediation spec
#   2. /sc:workflow on the spec                 → tasklist package .dev/tasks/to-do/<id>/<id>.md
#   3. (built in) workflow's own /sc:reflect --mode pre → plan sanity check, result surfaced
#   4. User sign-off OR refactor plan          → user runs /sc:implement <tasklist>
#   5. /sc:reflect --mode post                 → pre-commit validation
```

## Unattended mode

The shared rules are in `~/.claude/WORKER-CONTRACT.md`; read it first. This section lists only what `/sc:auggie-review` resolves itself.

- **Switch.** It applies only when `--unattended` is a standalone argument token outside any quoted argument; otherwise nothing here applies and no worker contract is written.
- **Report directory.** Exactly one of `--output-dir <dir>` or `--report-dir <dir>`; both, or neither, is refused before any work and the refusal is printed in chat only. `--report-dir` follows the path rules of `--output-dir` and is the skill's `<output-dir>`. A directory inside `.git/` or `.codegraph/`, one under the distributable skill, agent or command folders of a `.claude/` folder, or one that cannot be created or written, counts as no report directory known (refusal printed in chat only).
- **Contract.** `<report-dir>/return-contract.yaml` is written on every outcome and holds the skill's Output Contract fields beside the worker fields, with `pr_review_url` empty. `report_path` is `<report-dir>/REVIEW.md`, the skill's `<output-dir>/REVIEW.md`. `artifacts` lists `audit.log` and the other files of the output directory the run wrote, and the nested contract; paths git ignores are left out (WC-4). The skill's own `status` values `success`, `partial` and `failed` map to the worker values `succeeded`, `partial` and `failed`; the skill's `status` field itself keeps its value.
- **Person-mode flags.** `--post-pr` and `--remediation-offer` are refused before any work (contract `worker_status: failed`, the flag in `reason`).
- **Gates.** `--unattended` implies `--no-post-pr` and `--no-remediation-offer`: nothing is posted to the PR, and the coordinator posts the summary from `REVIEW.md`; the remediation chain and its sign-off prompts never run. There is no other gate.
- **Nested invocations.** The diff- and PR-mode `sc:impact-protocol` call receives `--unattended --output-dir <report-dir>/nested/impact-<n>/` in place of `<output-dir>/inputs/impact`, `<n>` counting from 1 and never reused, and its contract is listed in `artifacts`, also when the call failed. A nested contract is read by the nested-result rule of `~/.claude/WORKER-CONTRACT.md`.
- **Outward actions.** It pushes, commits and stages nothing.
- **Posting later.** Whoever posts the summary later compares the head of the pull request with the reviewed commit first and follows the moved-head rule of the skill's Wave 4, also for a closed or merged pull request.

## Boundaries

**Will:**

- Run a deep, evidence-based code review by the session's own model, with code search as background about the rest of the code base
- Catch both narrow bugs (off-by-one, null-deref, race conditions, leaked resources) and architectural risks (layering violations, coupling smells, missing abstractions, anti-patterns)
- Auto-post the report to the PR when the target is a PR (no confirmation; the user opted in by invoking the command)
- Attach inline `gh` review comments for Critical and High findings, anchored to real file:line in the diff
- Validate every file:line citation against the reviewed content before including it (no hallucinated locations in the report)
- Offer the `/sc:design` → `sc:workflow` → `/sc:reflect` → `/sc:implement` remediation chain after the report posts, gated on user confirmation
- Write the full markdown report, the findings files and an audit log to `--output-dir` for later reference, and keep the raw diff and the copies of the reviewed files in the ignored `.dev/evidence/`

**Will Not:**

- Activate on conversational keywords ("review", "audit", "check") — explicit `/sc:auggie-review` invocation or a programmatic call from another `/sc:*` command only
- Modify any code under review (advisory only — code changes happen later via the remediation chain)
- Approve, request-changes, or merge the PR (the report posts as a `--comment` review, never `--approve` or `--request-changes`)
- Run outside a git working tree or, for PR targets, without an authed `gh` CLI — STOP with a clear error
- Bypass the file:line validation step (a finding that cannot be grounded in a real file is dropped, not promoted to "low confidence")
- Auto-trigger the remediation chain — that step always requires explicit user confirmation
- Post to a PR when `--no-post-pr` is specified, regardless of target type

## Related Commands

- **`/sc:design`** — Used in the remediation chain to convert review findings into an architecture/component remediation spec
- **`/sc:reflect`** — Pre + post gates in the remediation chain. The pre gate is `sc:workflow`'s built-in `--mode pre` (not re-run), the post gate is `--mode post`
- **`/sc:workflow`** → **`/sc:implement`** — Remediation chain: workflow turns the design spec into a tasklist package (and runs its own `/sc:reflect --mode pre`), the user runs implement
- **`/sc:adversarial`** — Complementary; use `/sc:adversarial` when you need multi-model debate on a single artifact, vs this command's whole-diff review
- **`/sc:cleanup-audit`** — Complementary; whole-repo audit vs this command's diff/PR-scoped review
